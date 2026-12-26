//! Data-backed harness. Never use fixture authority to load retail scripts.
use hp2_core::package_archive::{OwnedPackage, PackageObjectRef};
use std::env;
use std::fs::{self, File};
use std::io::{BufWriter, Write};
use std::path::PathBuf;
use std::process::Command;

fn object(pkg: &OwnedPackage, outer: i32, name: i32) -> String {
    pkg.object_path(outer, name)
        .unwrap()
        .iter()
        .map(|part| {
            part.iter()
                .map(|&c| char::from_u32(c).unwrap())
                .collect::<String>()
        })
        .collect::<Vec<_>>()
        .join(".")
}

fn reference(pkg: &OwnedPackage, stem: &str, index: i32) -> String {
    match pkg.resolve_object_index(index).unwrap() {
        PackageObjectRef::Null => String::new(),
        PackageObjectRef::Export(i) => {
            let e = pkg.exports()[i];
            format!("{stem}.{}", object(pkg, e.package_index, e.object_name))
        }
        PackageObjectRef::Import(i) => {
            let e = pkg.imports()[i];
            object(pkg, e.package_index, e.object_name)
        }
    }
}

// UFunction ends with iNative, precedence, flags and an optional net offset.
fn native_index(bytes: &[u8]) -> Option<u16> {
    let mut candidates = [7, 9].into_iter().filter_map(|size| {
        let tail = &bytes[bytes.len().checked_sub(size)?..];
        let index = u16::from_le_bytes([tail[0], tail[1]]);
        let flags = u32::from_le_bytes(tail[3..7].try_into().unwrap());
        let net = flags & 0x40 != 0;
        let native = flags & 0x400 != 0;
        if index >= 4096
            || flags & !0x1ffff != 0
            || net != (size == 9)
            || (!net && flags & 0x80 != 0)
            || (!native && index != 0)
        {
            return None;
        }
        Some(native.then_some(index))
    });
    let result = candidates.next().expect("invalid UFunction trailer");
    assert!(candidates.next().is_none(), "ambiguous UFunction trailer");
    result
}

#[test]
#[ignore = "requires the local HP1 retail root and independent package audit"]
fn hp1_rust_package_audit() {
    let path = |key| PathBuf::from(env::var_os(key).unwrap());
    let root = path("HP1_TEST_DATA_ROOT");
    let report = path("HP2_ARTIFACT_DIR").join("packages.tsv");
    let mut out = BufWriter::new(File::create(&report).unwrap());
    let mut streams = BufWriter::new(File::create(report.with_file_name("layer2.tsv")).unwrap());
    let mut files = Vec::new();
    for (directory, ext) in [
        ("System", "u"),
        ("Maps", "unr"),
        ("Textures", "utx"),
        ("Sounds", "uax"),
        ("Music", "umx"),
    ] {
        for entry in fs::read_dir(root.join(directory)).unwrap() {
            let file = entry.unwrap().path();
            if file
                .extension()
                .is_some_and(|actual| actual.eq_ignore_ascii_case(ext))
            {
                files.push(file);
            }
        }
    }
    files.sort();
    assert_eq!(files.len(), 242);
    let mut audio = [0; 4];
    let mut headers = [0; 3];
    for file in files {
        let relative = file.strip_prefix(&root).unwrap().to_str().unwrap();
        let stem = file.file_stem().unwrap().to_str().unwrap();
        let pkg = OwnedPackage::open(&file).unwrap_or_else(|e| panic!("{relative}: {e:?}"));
        let s = pkg.summary();
        assert!((61..=76).contains(&s.version) && s.licensee_version == 0);
        writeln!(
            out,
            "P\t{relative}\t{}\t{}\t{}\t{}\t{}\t{}",
            s.version,
            s.licensee_version,
            s.package_flags,
            pkg.names().len(),
            pkg.imports().len(),
            pkg.exports().len()
        )
        .unwrap();
        for i in pkg.imports() {
            pkg.name_text(i.class_name).unwrap();
            pkg.name_text(i.class_package).unwrap();
            writeln!(out, "I\t{}", object(&pkg, i.package_index, i.object_name)).unwrap();
        }
        for (row, e) in pkg.exports().iter().enumerate() {
            let name = reference(&pkg, stem, i32::try_from(row + 1).unwrap());
            let class = if e.class_index == 0 {
                "Core.Class".to_owned()
            } else {
                reference(&pkg, stem, e.class_index)
            };
            let parent = reference(&pkg, stem, e.super_index);
            let mut payload = pkg.export_archive(row).unwrap();
            let len = payload.len();
            if matches!(class.as_str(), "Engine.Sound" | "Engine.Music") {
                let terminator = payload.read_compact_index().unwrap();
                assert!(
                    pkg.name_text(terminator)
                        .unwrap()
                        .iter()
                        .copied()
                        .eq("None".chars().map(u32::from))
                );
                let file_type = payload.read_compact_index().unwrap();
                pkg.name_text(file_type).unwrap();
                let end = payload.read_i32().unwrap();
                let count = usize::try_from(payload.read_compact_index().unwrap()).unwrap();
                // Container evidence only. The HP1 disc includes MPEG layer II
                // headers as well as RIFF, unlike the HP2 EA-XA path.
                let start = usize::try_from(e.serial_offset).unwrap() + payload.tell();
                let encoded = payload.read(count).unwrap();
                if encoded.starts_with(&[0xff]) {
                    writeln!(streams, "{relative}\t{class}\t{start}\t{count}").unwrap();
                }
                match (class.as_str(), encoded) {
                    ("Engine.Sound", [b'R', b'I', b'F', b'F', ..]) => headers[0] += 1,
                    ("Engine.Sound", [0xff, 0xf5 | 0xfd, ..]) => headers[1] += 1,
                    ("Engine.Music", [0xff, 0xf5 | 0xfd, ..]) => headers[2] += 1,
                    _ => panic!("unexpected encoded audio header in {name}"),
                }
                assert_eq!(
                    end,
                    e.serial_offset + i32::try_from(payload.tell()).unwrap(),
                    "{name}"
                );
                let (slot, trailer) = match (class.as_str(), s.version) {
                    ("Engine.Sound", 69) => (0, 0),
                    ("Engine.Sound", 76) => (1, 28),
                    ("Engine.Music", 75) => (2, 16),
                    ("Engine.Music", 76) => (3, 16),
                    other => panic!("unexpected HP1 audio export {other:?}"),
                };
                assert_eq!(payload.tell() + trailer, len, "{name}");
                audio[slot] += 1;
            }
            let native = if class.ends_with(".Function") {
                native_index(payload.read(len).unwrap())
                    .map(|n| n.to_string())
                    .unwrap_or_default()
            } else {
                String::new()
            };
            writeln!(
                out,
                "E\t{name}\t{class}\t{}\t{len}\t{native}\t{parent}\t{}",
                e.serial_offset, e.object_flags
            )
            .unwrap();
        }
    }
    assert_eq!(audio, [26, 3461, 12, 82]);
    assert_eq!(headers, [174, 3313, 94]);
    streams.flush().unwrap();
    out.flush().unwrap();
    assert!(
        Command::new(path("HP1_PYTHON"))
            .arg(path("HP1_AUDIT_CHECK"))
            .arg(path("HP1_AUDIT_JSON"))
            .arg(report)
            .status()
            .unwrap()
            .success()
    );
}
