//! Explicit US retail admission for the experimental desktop reference build.
use super::{RuntimeConfigurationPaths, active, argument, bytes, home, install, join};
use std::{collections::BTreeMap, fs, path::Path};

// SHA-256 over sorted relative path, NUL, lowercase hex digest records.
// Covers all packages, US English configuration and localization files.
const US_ID: &str = "6139222e69328643ed3096215390a7aacd2c62fb88af51f8b62ac1beac40ec5c";
const GUIDANCE: &str = "Prepare the US retail data-hp1 root and pass -datadir=<root>";

fn verify(root: &Path) -> Result<(), String> {
    let mut files = BTreeMap::new();
    for folder in ["System", "Maps", "Textures", "Sounds", "Music", "Help"] {
        let dir = root.join(folder);
        if !dir.symlink_metadata().is_ok_and(|m| m.is_dir()) {
            return Err(format!("Missing HP1 directory {folder}. {GUIDANCE}"));
        }
        for entry in fs::read_dir(dir).map_err(|e| e.to_string())? {
            let entry = entry.map_err(|e| e.to_string())?;
            let file = entry.path();
            let ext = file
                .extension()
                .and_then(|e| e.to_str())
                .unwrap_or_default()
                .to_ascii_lowercase();
            if !matches!(
                ext.as_str(),
                "u" | "unr" | "utx" | "uax" | "umx" | "ini" | "int"
            ) {
                continue;
            }
            if !entry.file_type().is_ok_and(|t| t.is_file()) {
                return Err(GUIDANCE.into());
            }
            let name = entry.file_name().into_string().map_err(|_| GUIDANCE)?;
            let (_, hash) = hp2_file_hash::hash(&file)?;
            files.insert(format!("{folder}/{name}"), hash);
        }
    }
    let mut census = Vec::new();
    for (name, hash) in files {
        census.extend_from_slice(name.as_bytes());
        census.push(0);
        census.extend_from_slice(hash.as_bytes());
    }
    if hp2_file_hash::hash_bytes(&census) != US_ID {
        return Err(format!(
            "HP1 package or configuration identity mismatch. {GUIDANCE}"
        ));
    }
    Ok(())
}

/// Validate before publishing paths. The HP2 retail overlay and save tree are never selected.
pub fn bootstrap(
    args: &[String],
    mut installer: impl FnMut(&[u8], &[u8]) -> i32,
) -> Result<(), String> {
    let mut roots = args
        .iter()
        .skip(1)
        .filter_map(|a| argument(a.as_bytes()).map(|n| &a[n..]));
    let selected = roots.next().filter(|s| !s.is_empty()).ok_or(GUIDANCE)?;
    if roots.next().is_some() {
        return Err(GUIDANCE.into());
    }
    let root = fs::canonicalize(selected).map_err(|_| GUIDANCE)?;
    verify(&root)?;
    let suffix = if cfg!(target_os = "macos") {
        "Library/Application Support/Harry Potter 1/User"
    } else {
        "harry-potter-1/User"
    };
    let user = active(&join(
        &home().ok_or("HP1 user directory unavailable")?,
        suffix.as_bytes(),
    ))
    .ok_or("Cannot create HP1 user directory")?;
    if !install(&bytes(&root), &user, &mut installer)
        .map_err(|e| String::from_utf8_lossy(&e).into_owned())?
    {
        return Err("Cannot publish HP1 application paths".into());
    }
    Ok(())
}

/// Stage the HP1 templates in the independently selected user directory.
pub fn configuration(
    root: &Path,
    user: &Path,
    command: &[u8],
) -> Result<RuntimeConfigurationPaths, String> {
    let system_ini = super::active_ini(command, b"INI=", user.join("HP.ini"))?;
    let user_ini = user.join("User.ini");
    if system_ini.starts_with(root) {
        return Err("HP1 configuration cannot overwrite retail data".into());
    }
    let changed =
        super::initialize_active_ini(&root.join("System/Default.ini"), &system_ini, false)?;
    super::initialize_active_ini(&root.join("System/DefUser.ini"), &user_ini, changed)?;
    Ok(RuntimeConfigurationPaths {
        user_root: user.to_path_buf(),
        system_ini,
        user_ini,
    })
}
