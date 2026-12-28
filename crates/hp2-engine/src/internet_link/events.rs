//! Deliver one owned payload outside the socket borrow. A callback may
//! synchronously read, close or destroy the socket that triggered it.
use super::*;
use hp2_abi::engine::generated::{AActor, TArrayRaw, UFunction, UProperty};
use hp2_core::name_owner::FindName;

pub(super) enum Payload {
    Text(Vec<u8>),
    Line(Vec<u8>),
    Binary(Vec<u8>),
}

fn check(
    a: CoreAccess<'_>,
    f: *mut UFunction,
    name: &str,
    kind: &str,
    offset: usize,
    size: i32,
    dim: i32,
) -> RuntimeResult<()> {
    // SAFETY: dispatch has just resolved this function on the live actor.
    unsafe {
        let field = a
            .find_field(
                f.cast::<UStruct>(),
                a.intern_str(name, FindName::Find)?,
                a.native_class(kind)?,
            )
            .cast::<UProperty>();
        if field.is_null()
            || (*field).offset != offset as i32
            || (*field).element_size != size
            || (*field).array_dim != dim
            || (*field).property_flags & 0x580 != 0x80
        {
            return Err(RuntimeError::new("Invalid IpDrv receive field").with_context(name));
        }
        if kind == "Core.StructProperty" {
            let address = (*field.cast::<hp2_abi::engine::generated::UStructProperty>()).r#struct;
            if address.is_null()
                || !a
                    .object_path_text(address.cast())?
                    .iter()
                    .copied()
                    .eq("IpDrv.InternetLink.IpAddr".chars().map(u32::from))
            {
                return Err(RuntimeError::new("Invalid IpDrv receive address type"));
            }
        }
    }
    Ok(())
}

pub(super) unsafe fn dispatch(
    a: CoreAccess<'_>,
    actor: *mut AActor,
    src: Option<SocketAddrV4>,
    data: Payload,
) -> RuntimeResult<()> {
    let (name, params, len) = match &data {
        Payload::Line(_) => ("ReceivedLine", 1, size_of::<TArrayRaw>()),
        Payload::Text(_) => ("ReceivedText", 1, size_of::<TArrayRaw>()),
        Payload::Binary(_) => ("ReceivedBinary", 2, 4 + 255),
    };
    let mut frame = [0u64; 34];
    let base = frame.as_mut_ptr().cast::<u8>();
    let offset = if src.is_some() { 8 } else { 0 };
    // SAFETY: still in the actor's synchronous tick. The largest layout
    // (address, count, 255 bytes) fits in this zeroed and aligned frame.
    unsafe {
        let f = a.find_object_function_by_name(
            actor.cast(),
            a.intern_str(name, FindName::Find)?,
            false,
        )?;
        if f.is_null()
            || (*f).num_parms != params + u8::from(src.is_some())
            || usize::from((*f).parms_size) < offset + len
            || usize::from((*f).parms_size) > size_of_val(&frame)
        {
            return Err(RuntimeError::new("Invalid IpDrv receive event").with_context(name));
        }
        if let Some(from) = src {
            check(a, f, "Addr", "Core.StructProperty", 0, 8, 1)?;
            base.cast::<[i32; 2]>()
                .write([u32::from(*from.ip()) as i32, i32::from(from.port())]);
        }
        let dst = base.add(offset);
        match data {
            Payload::Binary(bytes) => {
                check(a, f, "Count", "Core.IntProperty", offset, 4, 1)?;
                check(a, f, "B", "Core.ByteProperty", offset + 4, 1, 255)?;
                if bytes.len() > 255 {
                    return Err(RuntimeError::new("Oversized IpDrv binary event"));
                }
                dst.cast::<i32>().write(bytes.len() as i32);
                ptr::copy_nonoverlapping(bytes.as_ptr(), dst.add(4), bytes.len());
                crate::actor_owner::process_event(a, actor, f, base.cast(), ptr::null_mut())
            }
            Payload::Text(bytes) | Payload::Line(bytes) => {
                let arg = if name == "ReceivedLine" {
                    "Line"
                } else {
                    "Text"
                };
                check(
                    a,
                    f,
                    arg,
                    "Core.StrProperty",
                    offset,
                    size_of::<TArrayRaw>() as i32,
                    1,
                )?;
                let units: Vec<_> = hp2_core::ansi::ansi_scalars(bytes.into_iter())
                    .chain(std::iter::once(0))
                    .collect();
                let string = dst.cast::<TArrayRaw>();
                a.assign_fstring(string, &units)?;
                let result =
                    crate::actor_owner::process_event(a, actor, f, base.cast(), ptr::null_mut());
                let cleanup = a.destroy_owned_fstring(string);
                result.and(cleanup)
            }
        }
    }
}

fn datagram(a: CoreAccess<'_>, o: *mut UObject) -> RuntimeResult<Option<(SocketAddrV4, Payload)>> {
    with_socket(a, o, |socket| {
        let Some(socket) = socket else {
            return Ok(None);
        };
        let pending = int_slot(a, o, "DataPending")?;
        // SAFETY: checked live receiver. No actor callbacks while borrowed.
        let (receive, mode) = unsafe {
            (
                link_slot::<u8>(a, o, "ReceiveMode", "ByteProperty")?.read(),
                link_slot::<u8>(a, o, "LinkMode", "ByteProperty")?.read(),
            )
        };
        if receive == 0 {
            unsafe {
                pending.write_unaligned(i32::from(available(socket)?));
            }
            return Ok(None);
        }
        if receive != 1 || mode > 2 {
            return Err(RuntimeError::new("Invalid UDP receive mode"));
        }
        let mut buf = [0u8; 1023];
        let size = if mode == 2 { 255 } else { buf.len() };
        let (n, from) = match socket.recv_from(&mut buf[..size]) {
            Ok((n, SocketAddr::V4(from))) => (n, from),
            Ok(_) => return Err(RuntimeError::new("Unexpected IPv6 datagram")),
            Err(e) if e.kind() == io::ErrorKind::WouldBlock => {
                unsafe {
                    pending.write_unaligned(0);
                }
                return Ok(None);
            }
            Err(e) => return Err(io_error(e)),
        };
        unsafe {
            pending.write_unaligned(i32::from(available(socket)?));
        }
        let mut bytes = buf[..n].to_vec();
        let message = match mode {
            0 => Payload::Text(bytes),
            1 => {
                if bytes.last() == Some(&b'\n') {
                    bytes.pop();
                }
                if bytes.last() == Some(&b'\r') {
                    bytes.pop();
                }
                Payload::Line(bytes)
            }
            _ => Payload::Binary(bytes),
        };
        Ok(Some((from, message)))
    })
}

pub(crate) unsafe fn tick(a: CoreAccess<'_>, actor: *mut AActor) -> RuntimeResult<()> {
    let Some(owner) = a.owner_context::<EngineState>() else {
        return Ok(());
    };
    let udp = owner.hp1_udp.borrow().contains_key(&(actor as usize));
    #[cfg(target_os = "linux")]
    let tcp = owner.hp1_tcp.borrow().contains_key(&(actor as usize));
    #[cfg(not(target_os = "linux"))]
    let tcp = false;
    if !udp && !tcp {
        return Ok(());
    }
    let o = actor.cast::<UObject>();
    // SAFETY: a normal tick can run script before polling. Recheck the
    // receiver before accessing any of its properties.
    if !a.contains_object(o) || unsafe { crate::actor::is_pending_kill(actor) } {
        return Ok(());
    }
    if unsafe { (*actor).level.is_null() } {
        return Err(RuntimeError::new("IpDrv event without a level"));
    }
    if udp {
        if let Some((from, data)) = datagram(a, o)? {
            unsafe {
                dispatch(a, actor, Some(from), data)?;
            }
        }
        return Ok(());
    }
    #[cfg(target_os = "linux")]
    unsafe {
        super::tcp::tick(a, actor)?;
    }
    Ok(())
}
