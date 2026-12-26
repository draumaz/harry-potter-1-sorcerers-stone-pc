//! US retail metadata authority. The local manifest cannot authorize new bytes.
use super::{FrozenPackage, RuntimeError, RuntimeResult, hash_package_bytes};
use std::{fs, path::Path, sync::OnceLock};

const NAMES: [&str; 29] = [
    "Core",
    "DProps",
    "Editor",
    "Engine",
    "Fire",
    "HPBase",
    "HPDialog",
    "HPMenu",
    "HPModels",
    "HPParticle",
    "HPPuzzle",
    "HPSounds",
    "HProps",
    "HarryPotter",
    "Hog1",
    "Hog2",
    "Hub2",
    "Hub3",
    "Hub4",
    "Hub5",
    "IpDrv",
    "IpServer",
    "Tut1",
    "Tut2",
    "Tut3",
    "UBrowser",
    "UWeb",
    "UWindow",
    "UnrealShare",
];

// SHA-256 of ordered (ASCII stem, NUL, raw file SHA-256) records on HARRY_POTTER_US_3010.
const US_ID: [u8; 32] = [
    0xbb, 0xc3, 0x65, 0x45, 0xf9, 0xce, 0xcd, 0x6b, 0xfb, 0xef, 0x35, 0x4c, 0x1f, 0x21, 0x0e, 0xf1,
    0x18, 0x6c, 0xfa, 0x85, 0x4b, 0x78, 0x65, 0x44, 0xe6, 0x99, 0xdf, 0x32, 0xf9, 0x8c, 0xbb, 0x91,
];

pub(super) const COUNT: usize = NAMES.len();
static VERIFIED: OnceLock<[FrozenPackage; COUNT]> = OnceLock::new();

pub(super) fn verify(root: &Path) -> RuntimeResult<()> {
    let mut identity = Vec::new();
    let mut packages = NAMES.map(|name| FrozenPackage {
        name,
        sha256: [0; 32],
    });
    for package in &mut packages {
        let path = root.join("System").join(format!("{}.u", package.name));
        let bytes = fs::read(&path).map_err(|e| {
            RuntimeError::new("Missing HP1 US package. Prepare the data-hp1 root")
                .with_context(&format!("{}: {e}", path.display()))
        })?;
        package.sha256 = hash_package_bytes(&bytes);
        identity.extend_from_slice(package.name.as_bytes());
        identity.push(0);
        identity.extend_from_slice(&package.sha256);
    }
    if hash_package_bytes(&identity) != US_ID {
        return Err(RuntimeError::new(
            "HP1 executable packages differ from US retail. Verify the data-hp1 root",
        ));
    }
    // Every owner verifies its own input, even when a previous owner has published the catalog.
    VERIFIED.get_or_init(|| packages);
    Ok(())
}

pub(super) fn catalog() -> &'static [FrozenPackage] {
    VERIFIED
        .get()
        .expect("HP1 owner must verify the catalog before bootstrap")
}
