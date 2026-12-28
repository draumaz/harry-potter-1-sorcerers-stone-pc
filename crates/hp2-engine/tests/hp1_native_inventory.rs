//! Independent HP1 metadata preflight and class loading gates.
#![cfg(feature = "hp1-metadata")]
use hp2_core::core_access::{CoreAccess, CoreOptions, RuntimeResult};
use hp2_core::core_native_catalog;
use hp2_engine::EngineOwner;
use hp2_engine::engine_vm_native::ENGINE_FRAME_FREE_CATALOGS;
use std::env;
use std::fs::{self, File};
use std::io::{BufRead, BufReader, BufWriter, Write};
use std::path::PathBuf;

fn output(access: CoreAccess<'_>, category: i32, text: &[u32]) -> RuntimeResult<()> {
    access.write_log_record(&access.name_text(category)?, text)
}

fn has_native(name: &str, ordinal: u16) -> bool {
    let (class, function) = name.rsplit_once('.').unwrap();
    let index = (ordinal != 0).then_some(ordinal);
    if let Some(owner) = class.strip_prefix("Core.") {
        let token = format!("intU{owner}exec{function}");
        core_native_catalog::iter().any(|spec| {
            spec.token_name.eq_ignore_ascii_case(&token) && spec.opcode == index.map(i32::from)
        })
    } else {
        ENGINE_FRAME_FREE_CATALOGS
            .iter()
            .flat_map(|catalog| catalog.iter())
            .chain(hp2_engine::brush_builder::NATIVES.iter())
            .chain(hp2_engine::internet_link::NATIVES.iter())
            .chain(hp2_engine::hp1_web::NATIVES.iter())
            .any(|spec| {
                spec.class_name.eq_ignore_ascii_case(class)
                    && spec.function_name.eq_ignore_ascii_case(function)
                    && spec.native_index == index
            })
    }
}

#[test]
#[ignore = "requires HP1 package audit artifacts"]
fn hp1_native_inventory() {
    let path = |key| PathBuf::from(env::var_os(key).unwrap());
    let root = path("HP1_TEST_DATA_ROOT");
    let artifacts = path("HP2_ARTIFACT_DIR");
    for name in ["Default.ini", "DefUser.ini"] {
        fs::copy(root.join("System").join(name), artifacts.join(name)).unwrap();
    }
    let owner = EngineOwner::new_hp1_metadata(CoreOptions {
        content_profile: None,
        data_root: root,
        system_ini: artifacts.join("Default.ini"),
        user_ini: artifacts.join("DefUser.ini"),
        command_line: Vec::new(),
        output,
        log_file: Some(File::create(artifacts.join("inventory.log")).unwrap()),
    })
    .unwrap();
    let input = BufReader::new(File::open(path("HP1_PACKAGE_ROWS")).unwrap());
    let mut report = BufWriter::new(File::create(artifacts.join("inventory.tsv")).unwrap());
    writeln!(report, "package\tidentity\tparent_or_ordinal\tstatus").unwrap();
    let mut package = String::new();
    let mut classes = 0;
    let mut functions = 0;
    for row in input.lines() {
        let row = row.unwrap();
        let f: Vec<_> = row.split('\t').collect();
        match f[0] {
            "P" => package = f[1].to_owned(),
            "E" if f[2] == "Core.Class" => {
                classes += 1;
                let status = if f[7].parse::<u32>().unwrap()
                    & hp2_core::class_metadata::METADATA_RF_NATIVE
                    == 0
                {
                    "SCRIPT_BIND_PENDING"
                } else if owner.access().native_class(f[1]).is_ok() {
                    "LAYOUT_UNVERIFIED"
                } else {
                    "NATIVE_CLASS_UNRESOLVED"
                };
                writeln!(report, "{package}\t{}\t{}\t{status}", f[1], f[6]).unwrap();
            }
            "E" if !f[5].is_empty() => {
                functions += 1;
                let status = if has_native(f[1], f[5].parse().unwrap()) {
                    "SIGNATURE_UNVERIFIED"
                } else {
                    "NO_DIRECT_NATIVE_MATCH"
                };
                writeln!(report, "{package}\t{}\t{}\t{status}", f[1], f[5]).unwrap();
            }
            _ => {}
        }
    }
    report.flush().unwrap();
    owner.shutdown().unwrap();
    assert_eq!((classes, functions), (1259, 371));
}

#[test]
#[ignore = "requires HP1 US retail base packages"]
fn hp1_class_bind() {
    let root = PathBuf::from(env::var_os("HP1_TEST_DATA_ROOT").unwrap());
    let artifacts = PathBuf::from(env::var_os("HP2_ARTIFACT_DIR").unwrap());
    let output = (0..)
        .map(|i| artifacts.join(format!("layout-{i}.json")))
        .find(|path| !path.exists() && !path.with_extension("config").exists())
        .unwrap();
    if let Err(error) = hp2_engine::script_layout::hp1_base_layout(&root, &output) {
        fs::write(output.with_extension("log"), error.to_string()).unwrap();
        panic!("HP1 class loading failed: {error}");
    }
    let status = std::process::Command::new(env::var_os("HP1_PYTHON").unwrap())
        .arg(env::var_os("HP1_LAYOUT_CHECK").unwrap())
        .arg(output)
        .status()
        .unwrap();
    assert!(status.success(), "HP1 native class layout mismatch");
}

#[test]
#[ignore = "requires HP1 US retail script packages"]
fn hp1_full_layout() {
    let root = PathBuf::from(env::var_os("HP1_TEST_DATA_ROOT").unwrap());
    let artifacts = PathBuf::from(env::var_os("HP2_ARTIFACT_DIR").unwrap());
    let output = (0..)
        .map(|i| artifacts.join(format!("all-{i}.json")))
        .find(|path| !path.exists() && !path.with_extension("config").exists())
        .unwrap();
    if let Err(error) = hp2_engine::script_layout::hp1_full_layout(&root, &output) {
        fs::write(output.with_extension("log"), error.to_string()).unwrap();
        panic!("HP1 full layout failed: {error}");
    }
}

#[test]
#[ignore = "requires HP1 US retail maps and script packages"]
fn hp1_map_class_bind() {
    use std::collections::{BTreeMap, BTreeSet};

    // Follow class imports transitively, including every class in each reached
    // package. Texture imports alone do not imply an editor script dependency.
    let rows = fs::read_to_string(env::var_os("HP1_PACKAGE_ROWS").unwrap()).unwrap();
    let mut imports = BTreeMap::new();
    let mut classes = BTreeMap::new();
    let mut reached = BTreeSet::new();
    let mut package = "";
    for line in rows.lines() {
        let fields: Vec<_> = line.split('\t').collect();
        match fields[0] {
            "P" => {
                package = fields[1];
                if package.ends_with(".unr") {
                    reached.insert(package);
                }
            }
            "I" => imports
                .entry(package)
                .or_insert_with(Vec::new)
                .push(fields[1].to_ascii_lowercase()),
            "E" if fields[2] == "Core.Class" => {
                // Editor.u and Editor.utx export some identical class paths.
                // Preserve both sources and reject ambiguity on actual use.
                classes
                    .entry(fields[1].to_ascii_lowercase())
                    .or_insert_with(Vec::new)
                    .push(package);
            }
            _ => {}
        }
    }
    assert_eq!(reached.len(), 41);
    loop {
        let before = reached.len();
        for (&source, names) in &imports {
            if reached.contains(source) {
                for name in names {
                    if let Some(sources) = classes.get(name) {
                        assert_eq!(sources.len(), 1, "ambiguous class {name} in {sources:?}");
                        reached.insert(sources[0]);
                    }
                }
            }
        }
        if before == reached.len() {
            break;
        }
    }
    let packages: Vec<_> = reached
        .into_iter()
        .filter(|p| classes.values().flatten().any(|v| v == p))
        .collect();
    assert_eq!(packages.len(), 21);
    assert_eq!(
        classes
            .values()
            .flatten()
            .filter(|p| packages.contains(p))
            .count(),
        1157
    );
    bind_packages("maps", &packages);
}

#[test]
#[ignore = "requires the HP1 US retail auxiliary packages"]
fn hp1_auxiliary_class_bind() {
    // These gameplay and resource packages are outside the static map
    // class closure. Force their classes through the same linker visitor.
    let report = bind_packages(
        "auxiliary",
        &[
            "System/HPPuzzle.u",
            "System/HPSounds.u",
            "System/UnrealShare.u",
        ],
    );
    let status = std::process::Command::new(env::var_os("HP1_PYTHON").unwrap())
        .arg(env::var_os("HP1_LAYOUT_CHECK").unwrap())
        .arg(report)
        .arg("--auxiliary")
        .status()
        .unwrap();
    assert!(status.success(), "HP1 auxiliary class layout mismatch");
}

fn bind_packages(label: &str, packages: &[&str]) -> PathBuf {
    let root = PathBuf::from(env::var_os("HP1_TEST_DATA_ROOT").unwrap());
    let artifacts = PathBuf::from(env::var_os("HP2_ARTIFACT_DIR").unwrap());
    fs::write(artifacts.join("packages.txt"), packages.join("\n")).unwrap();
    let output = (0..)
        .map(|i| artifacts.join(format!("{label}-{i}.json")))
        .find(|path| !path.exists() && !path.with_extension("config").exists())
        .unwrap();
    if let Err(error) = hp2_engine::script_layout::hp1_package_layout(&root, &output, packages) {
        fs::write(output.with_extension("log"), error.to_string()).unwrap();
        panic!("HP1 {label} class loading failed: {error}");
    }
    fs::write(
        artifacts.join("layout.txt"),
        output.file_name().unwrap().as_encoded_bytes(),
    )
    .unwrap();
    output
}

#[test]
#[ignore = "isolated linker worker for hp1_binding_reconciliation"]
fn hp1_package_probe() {
    let package = env::var("HP1_PROBE_PACKAGE").unwrap();
    let root = PathBuf::from(env::var_os("HP1_TEST_DATA_ROOT").unwrap());
    let output = PathBuf::from(env::var_os("HP1_PROBE_OUTPUT").unwrap());
    if let Err(error) = hp2_engine::script_layout::hp1_package_layout(&root, &output, &[&package]) {
        fs::write(output.with_extension("log"), error.to_string()).unwrap();
    }
}

#[test]
#[ignore = "requires HP1 inventory and successful map and auxiliary layouts"]
fn hp1_binding_reconciliation() {
    let checker = PathBuf::from(env::var_os("HP1_LAYOUT_CHECK").unwrap())
        .with_file_name("Hp1BindingReconciliation.py");
    let status = std::process::Command::new(env::var_os("HP1_PYTHON").unwrap())
        .arg(checker)
        .arg(env::current_exe().unwrap())
        .status()
        .unwrap();
    assert!(status.success(), "HP1 binding inventory mismatch");
}

#[test]
#[ignore = "requires the HP1 US retail texture exports"]
fn hp1_texture_contract() {
    use hp2_core::package_archive::OwnedPackage;
    let root = PathBuf::from(env::var_os("HP1_TEST_DATA_ROOT").unwrap());
    let rows =
        PathBuf::from(env::var_os("HP1_PACKAGE_ROWS").unwrap()).with_file_name("textures.tsv");
    let mut current = None;
    let mut counts = [0; 2];
    let mut blocks = 0;
    let mut opaque = 0;
    let rows = fs::read_to_string(rows).unwrap();
    for row in rows.lines() {
        let fields: Vec<_> = row.split('\t').collect();
        let path = fields[0];
        if current.as_ref().is_none_or(|(name, _)| *name != path) {
            current = Some((path, OwnedPackage::open(&root.join(path)).unwrap()));
        }
        let package = &current.as_ref().unwrap().1;
        let index = fields[1].parse::<usize>().unwrap();
        let offset = package.exports()[index].serial_offset;
        let mut payload = package.export_archive(index).unwrap();
        payload.seek(fields[2].parse().unwrap()).unwrap();
        for compressed in [false, true] {
            if compressed && fields[3] == "0" {
                break;
            }
            counts[usize::from(compressed)] += 1;
            let levels = payload.read_compact_index().unwrap();
            assert!(levels > 0, "{row}");
            for _ in 0..levels {
                let end = (package.summary().version > 61).then(|| payload.read_i32().unwrap());
                let size = usize::try_from(payload.read_compact_index().unwrap()).unwrap();
                let data = payload.read(size).unwrap().to_vec();
                if let Some(end) = end {
                    assert_eq!(
                        end,
                        offset + i32::try_from(payload.tell()).unwrap(),
                        "{row}"
                    );
                }
                let w = payload.read_u32().unwrap() as usize;
                let h = payload.read_u32().unwrap() as usize;
                payload.read(2).unwrap();
                assert!(w > 0 && h > 0, "{row}");
                if compressed {
                    assert_eq!(size, w.div_ceil(4) * h.div_ceil(4) * 8, "{row}");
                    for block in data.chunks_exact(8) {
                        let rgba = hp2_codecs::dxt1::decode_block(block.try_into().unwrap());
                        blocks += 1;
                        for pixel in rgba.chunks_exact(4) {
                            assert!(matches!(pixel[3], 0 | 255));
                            opaque += usize::from(pixel[3] == 255);
                        }
                    }
                } else {
                    assert_eq!(size, w * h, "{row}");
                }
            }
        }
        assert_eq!(payload.tell(), payload.len(), "{row}");
    }
    assert_eq!(counts, [3516, 30]);
    assert!(opaque > 0);
    let artifacts = PathBuf::from(env::var_os("HP2_ARTIFACT_DIR").unwrap());
    fs::write(
        artifacts.join("texture-counts.txt"),
        format!(
            "P8={} DXT1={} blocks={blocks} opaque={opaque}\n",
            counts[0], counts[1]
        ),
    )
    .unwrap();
}

#[cfg(feature = "hp1-reference")]
fn reference_owner() -> (EngineOwner, PathBuf) {
    reference_owner_with_args("")
}

#[cfg(feature = "hp1-reference")]
fn reference_owner_with_args(args: &str) -> (EngineOwner, PathBuf) {
    let path = |key| PathBuf::from(env::var_os(key).unwrap());
    let root = path("HP1_TEST_DATA_ROOT");
    let artifacts = path("HP2_ARTIFACT_DIR");
    for name in ["Default.ini", "DefUser.ini"] {
        fs::copy(root.join("System").join(name), artifacts.join(name)).unwrap();
    }
    let owner = EngineOwner::new_hp1_reference(CoreOptions {
        content_profile: None,
        data_root: root,
        system_ini: artifacts.join("Default.ini"),
        user_ini: artifacts.join("DefUser.ini"),
        command_line: args.chars().map(u32::from).collect(),
        output,
        log_file: Some(File::create(artifacts.join("engine.log")).unwrap()),
    })
    .unwrap();
    (owner, artifacts)
}

#[cfg(feature = "hp1-reference")]
#[path = "hp1_native_inventory/calls.rs"]
mod calls;
#[cfg(feature = "hp1-reference")]
#[path = "hp1_native_inventory/web.rs"]
mod web;

#[cfg(feature = "hp1-reference")]
#[test]
#[ignore = "requires HP1 retail UWeb.u"]
fn hp1_web_requests() {
    web::verify();
}

#[cfg(feature = "hp1-reference")]
#[path = "hp1_native_inventory/internet_link.rs"]
mod internet_link;
#[cfg(feature = "hp1-reference")]
#[test]
#[ignore = "requires HP1 retail IpDrv.u"]
fn hp1_internet_link() {
    internet_link::verify();
}

#[cfg(feature = "hp1-reference")]
#[test]
#[ignore = "requires HP1 retail Editor.u"]
fn hp1_editor_brush() {
    let (owner, artifacts) = reference_owner();
    let access = owner.access();
    access.set_process_mode(hp2_core::core_access::CoreProcessMode {
        is_client: true,
        is_server: true,
        is_editor: true,
        is_scriptable: true,
        lazy_load: false,
    });
    let mut report = File::create(artifacts.join("geometry.tsv")).unwrap();
    writeln!(report, "builder\tvertices\tfaces\tarea").unwrap();
    for name in [
        "CubeBuilder",
        "ConeBuilder",
        "CylinderBuilder",
        "LinearStairBuilder",
        "CurvedStairBuilder",
        "SheetBuilder",
        "SpiralStairBuilder",
        "TerrainBuilder",
        "TetrahedronBuilder",
        "VolumetricBuilder",
    ] {
        let brush = hp2_engine::brush_builder::build(access, name)
            .unwrap_or_else(|e| panic!("{name}: {e}"));
        let counts = (brush.vertices.len(), brush.polygons.len());
        let mut area = 0.;
        for p in &brush.polygons {
            let a = hp2_engine::fpoly::area(p);
            assert!(a.is_finite() && a > 0.);
            // FPoly sums triangle cross product magnitudes.
            area += 0.5 * a;
            let n = p.normal;
            assert!((n.x * n.x + n.y * n.y + n.z * n.z - 1.).abs() < 0.001);
            assert!(
                p.vertex[..p.num_vertices as usize]
                    .iter()
                    .all(|v| brush.vertices.contains(v))
            );
            if name == "CubeBuilder" {
                assert!(p.num_vertices == 4);
                assert!(
                    n.x * p.base.x + n.y * p.base.y + n.z * p.base.z > 0.,
                    "inward cube face"
                );
            }
        }
        writeln!(report, "{name}\t{}\t{}\t{area}", counts.0, counts.1).unwrap();
        assert!(area > 0.);
        if name == "CubeBuilder" {
            assert_eq!(counts, (8, 6));
            for v in &brush.vertices {
                assert_eq!(
                    brush
                        .polygons
                        .iter()
                        .filter(|p| p.vertex[..4].contains(v))
                        .count(),
                    3
                );
            }
        }
    }
    owner.shutdown().unwrap();
}

#[cfg(feature = "hp1-reference")]
#[test]
#[ignore = "requires HP1 retail IpDrv.u and loopback sockets"]
fn hp1_udp_link() {
    internet_link::verify_udp();
}

#[cfg(all(feature = "hp1-reference", target_os = "linux"))]
#[test]
#[ignore = "requires HP1 retail IpDrv.u and local TCP loopback"]
fn hp1_tcp_link() {
    internet_link::tcp::verify();
}
