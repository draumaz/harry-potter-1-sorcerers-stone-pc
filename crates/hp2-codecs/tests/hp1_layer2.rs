//! Decode each authenticated HP1 MPEG payload in memory. No sample files.
#![cfg(feature = "layer2")]

use hp2_codecs::layer2::{Decoder, decode_export, export_duration};
use std::{env, fs, path::PathBuf};

#[test]
#[ignore = "requires HP1 package rows"]
fn hp1_layer2() {
    check_frame_boundaries();
    let path = |name| PathBuf::from(env::var_os(name).unwrap());
    let root = path("HP1_TEST_DATA_ROOT");
    let index = path("HP1_PACKAGE_ROWS").with_file_name("layer2.tsv");
    let mut package = String::new();
    let mut bytes = Vec::new();
    let mut count = [0; 2];
    let mut frames = [0u64; 2];
    let mut active = [0u64; 2];
    for line in fs::read_to_string(index).unwrap().lines() {
        let fields: Vec<_> = line.split('\t').collect();
        if fields[0] != package {
            package = fields[0].to_string();
            bytes = fs::read(root.join(&package)).unwrap();
        }
        let slot = match fields[1] {
            "Engine.Sound" => 0,
            "Engine.Music" => 1,
            _ => panic!("unexpected export {line}"),
        };
        let start = fields[2].parse::<usize>().unwrap();
        let len = fields[3].parse::<usize>().unwrap();
        let data = bytes[start..start + len].strip_suffix(&[0]).unwrap();
        let mut decoder = Decoder::new(data).unwrap();
        let mut samples = vec![0; 1152 * decoder.format().channels];
        let mut decoded = 0;
        while decoder
            .frame(&mut samples)
            .unwrap_or_else(|e| panic!("{line} frame {decoded}: {e}"))
        {
            decoded += 1;
            active[slot] += u64::from(samples.iter().any(|&s| s != 0));
        }
        assert!(decoded > 0);
        assert_eq!(
            export_duration(&bytes[start..start + len]).unwrap(),
            (decoded * 1152) as f32 / decoder.format().rate as f32,
            "{line}"
        );
        frames[slot] += decoded;
        count[slot] += 1;
    }
    assert_eq!(count, [3313, 94]);
    assert!(active.iter().all(|&n| n > 0));
    fs::write(
        path("HP2_ARTIFACT_DIR").join("layer2-counts.txt"),
        format!("sounds,music: clips={count:?} frames={frames:?} nonzero={active:?}\n"),
    )
    .unwrap();
}

// Synthetic MPEG-2 mono frame, 64 kb/s at 22050 Hz, plus UE terminator.
fn check_frame_boundaries() {
    let mut silent = vec![0; 144000 * 64 / 22050 + 1];
    silent[..4].copy_from_slice(&[0xff, 0xf5, 0x80, 0xc0]);
    let (format, samples) = decode_export(&silent).unwrap();
    assert_eq!((format.channels, format.rate), (1, 22050));
    assert_eq!(samples, vec![0; 1152 * 2]);
    assert!(decode_export(&silent[..silent.len() - 1]).is_err());
    assert!(export_duration(&silent[..silent.len() - 1]).is_err());
    let mut pair = silent[..silent.len() - 1].to_vec();
    pair.extend_from_slice(&silent);
    assert_eq!(export_duration(&pair).unwrap(), 2304.0 / 22050.0);
    pair[silent.len() + 1] = 0x88;
    assert_eq!(
        export_duration(&pair).unwrap_err(),
        "Layer II stream format changed"
    );
    *silent.last_mut().unwrap() = 1;
    assert!(export_duration(&silent).is_err());
    assert!(decode_export(&silent).is_err());
    *silent.last_mut().unwrap() = 0;
    silent[3] = 0x40;
    assert!(decode_export(&silent).is_err());
    silent[3] = 0xc0;
    // One ternary band, 75 allocation bits, scfsi=2 and one scale.
    silent[4] = 0x10;
    silent[4 + 9] = 0x10;
    silent[4 + 10] = 31;
    assert_eq!(
        decode_export(&silent).unwrap_err(),
        "invalid Layer II grouped samples"
    );
}
