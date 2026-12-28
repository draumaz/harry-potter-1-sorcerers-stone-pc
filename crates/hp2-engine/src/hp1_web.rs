//! HP1's UWeb request and response objects. The reflected map fields are
//! legacy placeholders. Keep Rust-owned strings out of script and save bytes.
use crate::core_owner::EngineState;
use hp2_abi::engine::generated::UObject;
use hp2_core::{
    canonical_vm_native::{FrameFreeNative, FrameFreeNativeSpec},
    core_access::{CoreAccess, RuntimeError, RuntimeResult},
    core_class_specs::{NativeClassSpec, NativeRecordKind},
    object_owner::ClassOps,
    script_call::{
        CallValue::{Argument, Return},
        NativeCall,
    },
};
use std::{cell::RefCell, collections::HashMap};

mod include;

const BASE: ClassOps = NativeRecordKind::Object.operations();
pub(crate) const REQUEST: NativeClassSpec = NativeClassSpec {
    short_name: "WebRequest",
    package: "UWeb",
    super_name: Some("Object"),
    within: "Object",
    flags: 0,
    object_flags: 4 | 0x0008_0000 | 0x0000_4000 | 0x0400_0000,
    config: "System",
    guid: [0; 4],
    kind: NativeRecordKind::Object,
    layout: None,
    operations: Some(ClassOps { destroy, ..BASE }),
    properties: &[],
    defaults: &[],
};
pub(crate) const RESPONSE: NativeClassSpec = NativeClassSpec {
    short_name: "WebResponse",
    ..REQUEST
};

type Text = Vec<u32>;
type Variables = HashMap<Text, Vec<Text>>;
type Substitutions = HashMap<Text, Text>;

#[derive(Default)]
pub(crate) struct WebObjects {
    requests: HashMap<usize, Variables>,
    responses: HashMap<usize, Substitutions>,
}

fn storage(a: CoreAccess<'_>) -> RuntimeResult<&RefCell<WebObjects>> {
    a.owner_context::<EngineState>()
        .map(|owner| &owner.hp1_web)
        .ok_or_else(|| RuntimeError::new("UWeb object has no Engine owner"))
}

unsafe fn destroy(a: CoreAccess<'_>, object: *mut UObject) -> RuntimeResult<()> {
    if let Some(owner) = a.owner_context::<EngineState>() {
        let mut state = owner.hp1_web.borrow_mut();
        state.requests.remove(&(object as usize));
        state.responses.remove(&(object as usize));
    }
    // SAFETY: the owner is destroying a live Object-derived instance. The
    // side table borrow ends before the base operation permits reentry.
    unsafe { (BASE.destroy)(a, object) }
}

const fn spec(
    class_name: &'static str,
    function_name: &'static str,
    handler: FrameFreeNative,
) -> FrameFreeNativeSpec {
    FrameFreeNativeSpec {
        class_name,
        function_name,
        native_index: None,
        handler,
        default_for: None,
    }
}

pub static NATIVES: &[FrameFreeNativeSpec] = &[
    spec("UWeb.WebRequest", "AddVariable", add),
    spec("UWeb.WebRequest", "GetVariable", get),
    spec("UWeb.WebRequest", "GetVariableNumber", numbered),
    spec("UWeb.WebRequest", "GetVariableCount", count),
    spec("UWeb.WebRequest", "DecodeBase64", decode),
    spec("UWeb.WebResponse", "Subst", substitute),
    spec("UWeb.WebResponse", "ClearSubst", clear),
    spec("UWeb.WebResponse", "IncludeUHTM", include::text),
    spec("UWeb.WebResponse", "IncludeBinaryFile", include::binary),
];

fn key(mut name: Text) -> Text {
    for unit in &mut name {
        if let Ok(ch) = u8::try_from(*unit) {
            *unit = u32::from(ch.to_ascii_uppercase());
        }
    }
    name
}

unsafe fn add(a: CoreAccess<'_>, o: *mut UObject, c: &mut NativeCall<'_>) -> RuntimeResult<()> {
    let name = key(c.string(Argument(0), 0)?);
    let value = c.string(Argument(1), 0)?;
    storage(a)?
        .borrow_mut()
        .requests
        .entry(o as usize)
        .or_default()
        .entry(name)
        .or_default()
        .push(value);
    Ok(())
}

fn lookup(
    a: CoreAccess<'_>,
    o: *mut UObject,
    c: &mut NativeCall<'_>,
    index: Option<i32>,
) -> RuntimeResult<()> {
    let name = key(c.string(Argument(0), 0)?);
    let value = storage(a)?
        .borrow()
        .requests
        .get(&(o as usize))
        .and_then(|vars| vars.get(&name))
        .and_then(|values| match index {
            None => values.last(),
            Some(n) => values.iter().rev().nth(usize::try_from(n).ok()?),
        })
        .cloned();
    let value = match value {
        Some(entry) => entry,
        None => c.string(Argument(if index.is_some() { 2 } else { 1 }), 0)?,
    };
    c.set_string(Return, 0, &value)
}

unsafe fn get(a: CoreAccess<'_>, o: *mut UObject, c: &mut NativeCall<'_>) -> RuntimeResult<()> {
    lookup(a, o, c, None)
}

unsafe fn numbered(
    a: CoreAccess<'_>,
    o: *mut UObject,
    c: &mut NativeCall<'_>,
) -> RuntimeResult<()> {
    let n = c.int(Argument(1), 0)?;
    lookup(a, o, c, Some(n))
}

unsafe fn count(a: CoreAccess<'_>, o: *mut UObject, c: &mut NativeCall<'_>) -> RuntimeResult<()> {
    let name = key(c.string(Argument(0), 0)?);
    let n = storage(a)?
        .borrow()
        .requests
        .get(&(o as usize))
        .and_then(|vars| vars.get(&name))
        .map_or(0, Vec::len);
    c.set_int(
        Return,
        0,
        i32::try_from(n).map_err(|_| RuntimeError::new("Too many form values"))?,
    )
}

unsafe fn substitute(
    a: CoreAccess<'_>,
    o: *mut UObject,
    c: &mut NativeCall<'_>,
) -> RuntimeResult<()> {
    let variable = key(c.string(Argument(0), 0)?);
    let value = c.string(Argument(1), 0)?;
    let reset = c.boolean(Argument(2), 0)?;
    let mut state = storage(a)?.borrow_mut();
    let map = state.responses.entry(o as usize).or_default();
    if reset {
        map.clear();
    }
    map.insert(variable, value);
    Ok(())
}

unsafe fn clear(a: CoreAccess<'_>, o: *mut UObject, _: &mut NativeCall<'_>) -> RuntimeResult<()> {
    storage(a)?.borrow_mut().responses.remove(&(o as usize));
    Ok(())
}

// WebRequest.DecodeBase64 returns a text string. Never pass a partial
// credential or an embedded NUL into the script when the input is invalid.
fn decode_text(input: &[u32]) -> Option<Text> {
    let mut out = Vec::with_capacity(input.len() / 4 * 3);
    let mut bits = 0u8;
    let mut pending = 0u16;
    let mut padding = 0;
    for &ch in input {
        let ch = u8::try_from(ch).ok()?;
        let digit = match ch {
            b'A'..=b'Z' => ch - b'A',
            b'a'..=b'z' => ch - b'a' + 26,
            b'0'..=b'9' => ch - b'0' + 52,
            b'+' => 62,
            b'/' => 63,
            b'=' => {
                padding += 1;
                if padding > 2 {
                    return None;
                }
                continue;
            }
            _ => return None,
        };
        if padding != 0 {
            return None;
        }
        pending = pending << 6 | u16::from(digit);
        bits += 6;
        if bits >= 8 {
            bits -= 8;
            let byte = pending >> bits;
            if byte == 0 {
                return None;
            }
            out.push(u32::from(byte));
            pending &= (1 << bits) - 1;
        }
    }
    (input.len().is_multiple_of(4) && pending == 0 && bits == padding * 2).then_some(out)
}

unsafe fn decode(_: CoreAccess<'_>, _: *mut UObject, c: &mut NativeCall<'_>) -> RuntimeResult<()> {
    let value = decode_text(&c.string(Argument(0), 0)?).unwrap_or_default();
    c.set_string(Return, 0, &value)
}
