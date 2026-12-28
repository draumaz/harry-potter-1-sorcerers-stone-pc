//! Local UWeb includes. The script owns the HTTP response and connection.
//! Nothing in these handlers starts a server or opens a network connection.
use super::{Substitutions, key, storage};
use crate::ui_vm::{self, V};
use hp2_abi::engine::generated::{TArrayRaw, UObject, UProperty};
use hp2_core::{
    core_access::{CoreAccess, RuntimeError, RuntimeResult},
    name_owner::FindName,
    script_call::{CallValue::Argument, NativeCall},
};
use std::{
    fs::{self, File},
    io::Read,
    path::{Component, Path, PathBuf},
    ptr,
};

const MAX_INCLUDE: usize = 8 * 1024 * 1024;

fn invalid_path() -> RuntimeError {
    RuntimeError::new("Invalid UWeb include path")
}

fn local_path(root: &Path, directory: &str, filename: &str) -> RuntimeResult<PathBuf> {
    let directory = directory.replace('\\', "/");
    let filename = filename.replace('\\', "/");
    let directory = match directory.as_str() {
        "Web" | "../Web" => "",
        d => d
            .strip_prefix("../Web/")
            .or_else(|| d.strip_prefix("Web/"))
            .unwrap_or(d),
    };
    if filename.is_empty() || filename.contains(':') || directory.contains(':') {
        return Err(invalid_path());
    }
    // A script-supplied include must stay in the local Web tree. Do not
    // resolve symlinks, absolute names or parent components supplied by a request.
    let mut path = root.to_path_buf();
    for subpath in ["Web", directory, &filename] {
        for component in Path::new(subpath).components() {
            let Component::Normal(name) = component else {
                return Err(invalid_path());
            };
            path.push(name);
            if fs::symlink_metadata(&path)
                .map_err(|_| invalid_path())?
                .is_symlink()
            {
                return Err(invalid_path());
            }
        }
    }
    if !path.is_file() {
        return Err(invalid_path());
    }
    Ok(path)
}

fn wide_string(units: &[u32]) -> RuntimeResult<String> {
    units
        .iter()
        .copied()
        .map(|unit| char::from_u32(unit).ok_or_else(invalid_path))
        .collect()
}

fn read_file(a: CoreAccess<'_>, o: *mut UObject, c: &NativeCall<'_>) -> RuntimeResult<Vec<u8>> {
    if !a.contains_object(o) || a.has_completed_destroy(o) {
        return Err(invalid_path());
    }
    // SAFETY: the receiver is live. The reflected property is a scalar
    // FString within the receiver. Only its copied contents leave this scope.
    let directory = unsafe {
        let field = crate::stock_graphics_menu::prop(
            a,
            o,
            "IncludePath",
            "Core.StrProperty",
            size_of::<TArrayRaw>(),
        )?;
        crate::url_owner::read_fstring(field.cast())
    };
    let path = local_path(
        a.data_root(),
        &wide_string(&directory)?,
        &wide_string(&c.string(Argument(0), 0)?)?,
    )?;
    read_bounded(path)
}

fn read_bounded(path: PathBuf) -> RuntimeResult<Vec<u8>> {
    let mut data = Vec::new();
    File::open(path)
        .and_then(|f| f.take(MAX_INCLUDE as u64 + 1).read_to_end(&mut data))
        .map_err(|_| RuntimeError::new("Could not read UWeb include"))?;
    if data.len() > MAX_INCLUDE {
        return Err(RuntimeError::new("UWeb include too large"));
    }
    Ok(data)
}

// Substitutions are single-pass. Form values must never introduce new
// template directives or turn a string into a second file read.
fn render(input: &[u8], map: &Substitutions) -> RuntimeResult<String> {
    let mut output = String::new();
    let mut remaining = input;
    while let Some((&ch, tail)) = remaining.split_first() {
        remaining = tail;
        if ch == b'~'
            && let Some(end) = tail.iter().position(|&b| b == b'~')
        {
            if end == 0 {
                output.push('~');
            } else {
                let name = key(tail[..end].iter().copied().map(u32::from).collect());
                if let Some(value) = map.get(&name) {
                    for &unit in value {
                        output.push(char::from_u32(unit).unwrap_or(char::REPLACEMENT_CHARACTER));
                        if output.len() > MAX_INCLUDE {
                            break;
                        }
                    }
                }
            }
            remaining = &tail[end + 1..];
        } else {
            output.push(char::from(ch));
        }
        if output.len() > MAX_INCLUDE {
            return Err(RuntimeError::new("UWeb template expansion too large"));
        }
    }
    Ok(output)
}

pub(super) unsafe fn text(
    a: CoreAccess<'_>,
    o: *mut UObject,
    c: &mut NativeCall<'_>,
) -> RuntimeResult<()> {
    let file = read_file(a, o, c)?;
    let body = {
        let state = storage(a)?.borrow();
        let empty = Substitutions::new();
        render(&file, state.responses.get(&(o as usize)).unwrap_or(&empty))?
    };
    // SAFETY: the request receiver is live, all argument slots are
    // checked by the reflected call and no map borrow spans reentry.
    unsafe {
        ui_vm::invoke_virtual(
            a,
            o,
            "SendText",
            &[("Text", V::S(&body)), ("bNoCRLF", V::Bool(true))],
            &[],
            ptr::null_mut(),
        )?;
    }
    Ok(())
}

pub(super) unsafe fn binary(
    a: CoreAccess<'_>,
    o: *mut UObject,
    c: &mut NativeCall<'_>,
) -> RuntimeResult<()> {
    let file = read_file(a, o, c)?;
    for chunk in file.chunks(255) {
        if !a.contains_object(o) || a.has_completed_destroy(o) {
            return Err(RuntimeError::new("UWeb response destroyed during include"));
        }
        let mut frame = [0u64; 33];
        let base = frame.as_mut_ptr().cast::<u8>();
        // SAFETY: resolve on each reentry. Validate both reflected
        // parameters and the complete frame before writing either slot.
        unsafe {
            let f = a.find_object_function_by_name(
                o,
                a.intern_str("SendBinary", FindName::Find)?,
                false,
            )?;
            if f.is_null() || (*f).num_parms != 2 || !(259..=264).contains(&(*f).parms_size) {
                return Err(RuntimeError::new("Invalid WebResponse.SendBinary frame"));
            }
            for (name, kind, offset, width, dim) in [
                ("Count", "Core.IntProperty", 0, 4, 1),
                ("B", "Core.ByteProperty", 4, 1, 255),
            ] {
                let field = a
                    .find_field(
                        f.cast(),
                        a.intern_str(name, FindName::Find)?,
                        a.native_class(kind)?,
                    )
                    .cast::<UProperty>();
                if field.is_null()
                    || (*field).offset != offset
                    || (*field).element_size != width
                    || (*field).array_dim != dim
                    || (*field).property_flags & 0x80 == 0
                {
                    return Err(RuntimeError::new("Invalid WebResponse.SendBinary argument")
                        .with_context(name));
                }
            }
            base.cast::<i32>().write_unaligned(chunk.len() as i32);
            ptr::copy_nonoverlapping(chunk.as_ptr(), base.add(4), chunk.len());
            a.execute_event(o, f, base.cast(), ptr::null_mut())?;
        }
    }
    Ok(())
}

#[cfg(test)]
mod tests {
    use super::*;

    fn units(s: &str) -> Vec<u32> {
        s.chars().map(u32::from).collect()
    }

    #[test]
    fn single_pass_substitutions() {
        let mut map = Substitutions::new();
        map.insert(units("NAME"), units("θ~other~"));
        map.insert(units("OTHER"), units("value"));
        assert_eq!(
            render(b"\xe9~NaMe~:~~ ~missing~~other~ ~", &map).unwrap(),
            "éθ~other~:~ value ~"
        );
        assert_eq!(render(b"", &map).unwrap(), "");
        assert_eq!(render(b"~missing~", &map).unwrap(), "");
        map.insert(units("A"), vec![u32::from('λ'); 4096]);
        assert!(render(&b"~a~".repeat(MAX_INCLUDE / 8192 + 1), &map).is_err());
    }

    #[test]
    fn bounded_local_files() {
        let root = PathBuf::from(std::env::var_os("HP2_ARTIFACT_DIR").expect("isolated artifacts"))
            .join(format!("web-includes-{}", std::process::id()));
        fs::create_dir(&root).unwrap();
        let subdir = root.join("Web/System");
        fs::create_dir_all(&subdir).unwrap();
        let file = subdir.join("sample");
        fs::write(&file, [0, 255, 9, 1]).unwrap();
        for (directory, name) in [
            ("../Web", "System/sample"),
            ("..\\Web\\System", "sample"),
            ("Web/System/", "sample"),
            ("", "System\\sample"),
            ("System", "sample"),
        ] {
            let path = local_path(&root, directory, name).unwrap();
            assert_eq!(path, file);
            assert_eq!(read_bounded(path).unwrap(), [0, 255, 9, 1]);
        }
        for (directory, name) in [
            ("../System", "sample"),
            ("../Web/../Web", "System/sample"),
            ("", "../Web/System/sample"),
            ("Web", "System/../System/sample"),
            ("", "/System/sample"),
            ("C:\\Web", "System/sample"),
            ("", "C:\\Web\\System\\sample"),
            ("", ""),
            ("", "System"),
            ("", "missing"),
        ] {
            assert!(
                local_path(&root, directory, name).is_err(),
                "{directory}/{name}"
            );
        }
        #[cfg(unix)]
        {
            std::os::unix::fs::symlink(&file, subdir.join("alias")).unwrap();
            std::os::unix::fs::symlink(&subdir, root.join("Web/link")).unwrap();
            assert!(local_path(&root, "System", "alias").is_err());
            assert!(local_path(&root, "link", "sample").is_err());
        }
        File::create(&file)
            .unwrap()
            .set_len(MAX_INCLUDE as u64 + 1)
            .unwrap();
        assert!(read_bounded(file).is_err());
        fs::remove_dir_all(root).unwrap();
    }
}
