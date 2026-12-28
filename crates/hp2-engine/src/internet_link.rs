//! HP1 IpDrv.InternetLink address, DNS, FURL and socket operations.
pub(crate) mod events;
pub(crate) mod resolve;
#[cfg(target_os = "linux")]
pub(crate) mod tcp;
use crate::core_owner::EngineState;
use crate::url_owner::{UrlOwner, read_fstring};
use hp2_abi::engine::generated::{FURL, UObject, UStruct};
use hp2_core::{
    canonical_vm_native::{FrameFreeNative, FrameFreeNativeSpec},
    core_access::{CoreAccess, RuntimeError, RuntimeResult},
    script_call::{
        CallValue::{Argument, Return},
        NativeCall,
    },
};
use std::{
    io,
    mem::MaybeUninit,
    net::{Ipv4Addr, SocketAddr, SocketAddrV4, UdpSocket},
    ptr,
};

pub static NATIVES: &[FrameFreeNativeSpec] = &[
    spec("Resolve", resolve::resolve),
    spec("GetLocalIP", local),
    spec("StringToIpAddr", parse),
    spec("IpAddrToString", format_address),
    spec("GetLastError", last_error),
    spec("ParseURL", parse_url),
    spec("IsDataPending", pending),
    udp("BindPort", bind_port),
    udp("ReadBinary", read_binary),
    udp("SendBinary", send_binary),
    udp("ReadText", read_text),
    udp("SendText", send_text),
    #[cfg(target_os = "linux")]
    tcp("BindPort", tcp::bind_port),
    #[cfg(target_os = "linux")]
    tcp("Listen", tcp::listen),
    #[cfg(target_os = "linux")]
    tcp("Open", tcp::open),
    #[cfg(target_os = "linux")]
    tcp("Close", tcp::close),
    #[cfg(target_os = "linux")]
    tcp("IsConnected", tcp::is_connected),
    #[cfg(target_os = "linux")]
    tcp("SendText", tcp::send_text),
    #[cfg(target_os = "linux")]
    tcp("SendBinary", tcp::send_binary),
    #[cfg(target_os = "linux")]
    tcp("ReadText", tcp::read_text),
    #[cfg(target_os = "linux")]
    tcp("ReadBinary", tcp::read_binary),
];

const fn spec(name: &'static str, handler: FrameFreeNative) -> FrameFreeNativeSpec {
    FrameFreeNativeSpec {
        class_name: "IpDrv.InternetLink",
        function_name: name,
        native_index: None,
        handler,
        default_for: None,
    }
}

// IpDrv.InternetLink.IpAddr contains two script ints, Addr then Port.
// Treat the signed address as a bit pattern. The port stays a script int.
fn address_slot(call: &NativeCall<'_>, index: usize, output: bool) -> RuntimeResult<*mut [i32; 2]> {
    let slot = call.value_address(Argument(index), 0)?;
    if slot.field.kind != "Core.StructProperty"
        || slot.field.type_identity != Some("IpDrv.InternetLink.IpAddr")
        || slot.field.array_dim != 1
        || slot.extent != 8
        || (slot.field.property_flags & 0x100 != 0) != output
    {
        return Err(RuntimeError::new("Invalid IpDrv IpAddr parameter"));
    }
    Ok(slot.address.cast())
}

unsafe fn local(
    _: CoreAccess<'_>,
    _: *mut UObject,
    call: &mut NativeCall<'_>,
) -> RuntimeResult<()> {
    let dst = address_slot(call, 0, true)?;
    // SAFETY: synchronous owner thread. Core returns network bytes in native memory order.
    let raw = unsafe { hp2_core::unix_identity::get_local_ip() };
    // SAFETY: validated output struct. Host lookup supplies no port.
    unsafe { dst.write_unaligned([u32::from_be(raw) as i32, 0]) };
    Ok(())
}

unsafe fn parse(
    _: CoreAccess<'_>,
    _: *mut UObject,
    call: &mut NativeCall<'_>,
) -> RuntimeResult<()> {
    let dst = address_slot(call, 1, true)?;
    let text: String = call
        .string(Argument(0), 0)?
        .into_iter()
        .map(|unit| char::from_u32(unit).unwrap_or(char::REPLACEMENT_CHARACTER))
        .collect();
    let parsed = text.parse::<SocketAddrV4>().ok().or_else(|| {
        text.parse::<Ipv4Addr>()
            .ok()
            .map(|ip| SocketAddrV4::new(ip, 0))
    });
    if let Some(addr) = parsed {
        // SAFETY: validated output struct, updated only after parsing both fields.
        unsafe { dst.write_unaligned([u32::from(*addr.ip()) as i32, i32::from(addr.port())]) };
    }
    call.set_boolean(Return, 0, parsed.is_some())
}

unsafe fn format_address(
    _: CoreAccess<'_>,
    _: *mut UObject,
    call: &mut NativeCall<'_>,
) -> RuntimeResult<()> {
    // SAFETY: the two script ints are initialized in this input argument.
    let [addr, port] = unsafe { address_slot(call, 0, false)?.read_unaligned() };
    let text = format!("{}:{port}", Ipv4Addr::from(addr as u32));
    call.set_string(Return, 0, &text.chars().map(u32::from).collect::<Vec<_>>())
}

unsafe fn last_error(
    _: CoreAccess<'_>,
    _: *mut UObject,
    call: &mut NativeCall<'_>,
) -> RuntimeResult<()> {
    let code = std::io::Error::last_os_error()
        .raw_os_error()
        .ok_or_else(|| RuntimeError::new("OS error code unavailable"))?;
    call.set_int(Return, 0, code)
}

unsafe fn parse_url(
    access: CoreAccess<'_>,
    _: *mut UObject,
    call: &mut NativeCall<'_>,
) -> RuntimeResult<()> {
    let mut text = call.string(Argument(0), 0)?;
    text.push(0);
    let defaults = UrlOwner::current_defaults(access)?;
    let mut url = MaybeUninit::<FURL>::uninit();
    // SAFETY: fresh storage is initialized once and destroyed on either result.
    unsafe {
        UrlOwner::construct_default(access, &defaults, url.as_mut_ptr())?;
    }
    let mut url = unsafe { url.assume_init() };
    let result = (|| {
        // SAFETY: initialized destination, absolute travel and terminated TCHAR input.
        let valid = unsafe {
            UrlOwner::parse_update(
                access,
                &defaults,
                &mut url,
                ptr::null_mut(),
                text.as_ptr(),
                0,
            )?
        } != 0;
        if valid {
            // SAFETY: the parsed FURL owns the three strings throughout the copies.
            let (host, map, portal) = unsafe {
                (
                    read_fstring(&raw mut url.host),
                    read_fstring(&raw mut url.map),
                    read_fstring(&raw mut url.portal),
                )
            };
            call.set_string(Argument(1), 0, &host)?;
            call.set_int(Argument(2), 0, url.port)?;
            call.set_string(Argument(3), 0, &map)?;
            call.set_string(Argument(4), 0, &portal)?;
        }
        call.set_boolean(Return, 0, valid)
    })();
    let cleanup = unsafe { UrlOwner::destroy(access, &mut url) };
    result.and(cleanup)
}

const fn udp(name: &'static str, handler: FrameFreeNative) -> FrameFreeNativeSpec {
    FrameFreeNativeSpec {
        class_name: "IpDrv.UdpLink",
        ..spec(name, handler)
    }
}

#[cfg(target_os = "linux")]
const fn tcp(name: &'static str, handler: FrameFreeNative) -> FrameFreeNativeSpec {
    FrameFreeNativeSpec {
        class_name: "IpDrv.TcpLink",
        ..spec(name, handler)
    }
}

pub(crate) fn release(a: CoreAccess<'_>, o: *mut UObject) {
    if let Some(owner) = a.owner_context::<EngineState>() {
        owner.hp1_resolver.borrow_mut().cancel(o as usize);
        owner.hp1_udp.borrow_mut().remove(&(o as usize));
        #[cfg(target_os = "linux")]
        owner.hp1_tcp.borrow_mut().remove(&(o as usize));
    }
}

// Serialized script integers are never trusted as OS descriptors. Socket
// ownership ends with the actor, even if Core subsequently reuses its slot.
fn with_socket<T>(
    a: CoreAccess<'_>,
    o: *mut UObject,
    f: impl FnOnce(Option<&UdpSocket>) -> RuntimeResult<T>,
) -> RuntimeResult<T> {
    let owner = a
        .owner_context::<EngineState>()
        .ok_or_else(|| RuntimeError::new("Missing UDP engine owner"))?;
    let sockets = owner.hp1_udp.borrow();
    f(sockets.get(&(o as usize)))
}

fn int_slot(a: CoreAccess<'_>, o: *mut UObject, field: &str) -> RuntimeResult<*mut i32> {
    link_slot(a, o, field, "IntProperty")
}

fn link_slot<T>(
    a: CoreAccess<'_>,
    o: *mut UObject,
    field: &str,
    kind: &str,
) -> RuntimeResult<*mut T> {
    if o.is_null() || !a.contains_object(o) {
        return Err(RuntimeError::new("Invalid link receiver"));
    }
    // SAFETY: canonical receiver and reflected scalar in the live instance.
    unsafe {
        let class = (*o).class.cast();
        let slot = a
            .property_slot(class, field, kind)?
            .ok_or_else(|| RuntimeError::new("Missing link property").with_context(field))?;
        let size = (*class.cast::<UStruct>()).properties_size;
        if slot.offset < size_of::<UObject>() as i32
            || slot
                .offset
                .checked_add(size_of::<T>() as i32)
                .is_none_or(|end| end > size)
        {
            return Err(RuntimeError::new("Link property outside object").with_context(field));
        }
        Ok(o.cast::<u8>().add(slot.offset as usize).cast())
    }
}

fn available(socket: &UdpSocket) -> RuntimeResult<bool> {
    match socket.peek_from(&mut [0; 1]) {
        Ok(_) => Ok(true),
        Err(e) if e.kind() == io::ErrorKind::WouldBlock => Ok(false),
        Err(e) => Err(io_error(e)),
    }
}

fn io_error(e: io::Error) -> RuntimeError {
    RuntimeError::new("HP1 UDP operation failed").with_context(&e.to_string())
}

unsafe fn pending(a: CoreAccess<'_>, o: *mut UObject, c: &mut NativeCall<'_>) -> RuntimeResult<()> {
    #[cfg(target_os = "linux")]
    if let Some(waiting) = tcp::pending(a, o)? {
        return c.set_boolean(Return, 0, waiting);
    }
    let field = int_slot(a, o, "DataPending")?;
    let value = with_socket(a, o, |socket| match socket {
        Some(socket) => {
            let waiting = available(socket)?;
            // SAFETY: int_slot checked the field in the live receiver.
            unsafe {
                field.write_unaligned(i32::from(waiting));
            }
            Ok(waiting)
        }
        // SAFETY: non-UDP link owners supply the reflected pending flag.
        None => Ok(unsafe { field.read_unaligned() } != 0),
    })?;
    c.set_boolean(Return, 0, value)
}

unsafe fn bind_port(
    a: CoreAccess<'_>,
    o: *mut UObject,
    c: &mut NativeCall<'_>,
) -> RuntimeResult<()> {
    let port_slot = int_slot(a, o, "Port")?;
    let pending_slot = int_slot(a, o, "DataPending")?;
    let owner = a
        .owner_context::<EngineState>()
        .ok_or_else(|| RuntimeError::new("Missing UDP engine owner"))?;
    let port = c.int(Argument(0), 0)?;
    let next = c.boolean(Argument(1), 0)?;
    let Ok(mut port) = u16::try_from(port) else {
        return c.set_int(Return, 0, 0);
    };
    if owner.hp1_udp.borrow().contains_key(&(o as usize)) {
        return c.set_int(Return, 0, 0);
    }
    let interface = bind_interface(a)?;
    let socket = loop {
        match UdpSocket::bind((interface, port)) {
            Ok(s) => break s,
            Err(e)
                if next && port != 0 && port < u16::MAX && e.kind() == io::ErrorKind::AddrInUse =>
            {
                port += 1
            }
            Err(_) => return c.set_int(Return, 0, 0),
        }
    };
    socket.set_nonblocking(true).map_err(io_error)?;
    socket.set_broadcast(true).map_err(io_error)?;
    let actual = i32::from(socket.local_addr().map_err(io_error)?.port());
    owner.hp1_udp.borrow_mut().insert(o as usize, socket);
    // SAFETY: both reflected fields were checked before binding.
    unsafe {
        port_slot.write_unaligned(actual);
        pending_slot.write_unaligned(0);
    }
    c.set_int(Return, 0, actual)
}

// A multihomed host may restrict the interface. Never silently widen an
// explicitly requested binding if the argument is malformed.
fn bind_interface(a: CoreAccess<'_>) -> RuntimeResult<Ipv4Addr> {
    let line: String = a
        .command_line()
        .iter()
        .take_while(|&&u| u != 0)
        .filter_map(|&u| char::from_u32(u))
        .collect();
    Ok(line
        .split_ascii_whitespace()
        .filter_map(|w| w.trim_start_matches('-').split_once('='))
        .find(|(k, _)| k.eq_ignore_ascii_case("multihome"))
        .map(|(_, v)| v.parse::<Ipv4Addr>())
        .transpose()
        .map_err(|_| RuntimeError::new("Invalid MULTIHOME IPv4 address"))?
        .unwrap_or(Ipv4Addr::UNSPECIFIED))
}

fn send(
    a: CoreAccess<'_>,
    o: *mut UObject,
    c: &mut NativeCall<'_>,
    bytes: &[u8],
) -> RuntimeResult<()> {
    // SAFETY: the validated input holds two initialized integers.
    let [addr, port] = unsafe { address_slot(c, 0, false)?.read_unaligned() };
    let Ok(port) = u16::try_from(port) else {
        return c.set_boolean(Return, 0, false);
    };
    let to = SocketAddrV4::new(Ipv4Addr::from(addr as u32), port);
    let sent = with_socket(a, o, |socket| {
        Ok(socket.is_some_and(|s| s.send_to(bytes, to).is_ok_and(|n| n == bytes.len())))
    })?;
    c.set_boolean(Return, 0, sent)
}

fn count(c: &NativeCall<'_>, index: usize, output: bool) -> RuntimeResult<usize> {
    let field = c.value_address(Argument(index + 1), 0)?.field;
    let n = c.int(Argument(index), 0)?;
    if field.kind != "Core.ByteProperty"
        || field.array_dim != 255
        || field.element_size != 1
        || (field.property_flags & 0x100 != 0) != output
        || !(0..=255).contains(&n)
    {
        return Err(RuntimeError::new("Invalid IpDrv binary buffer or count"));
    }
    Ok(n as usize)
}

unsafe fn send_binary(
    a: CoreAccess<'_>,
    o: *mut UObject,
    c: &mut NativeCall<'_>,
) -> RuntimeResult<()> {
    let mut bytes = [0; 255];
    let n = count(c, 1, false)?;
    for (i, b) in bytes[..n].iter_mut().enumerate() {
        *b = c.byte(Argument(2), i)?;
    }
    send(a, o, c, &bytes[..n])
}

unsafe fn send_text(
    a: CoreAccess<'_>,
    o: *mut UObject,
    c: &mut NativeCall<'_>,
) -> RuntimeResult<()> {
    let text = c.string(Argument(1), 0)?;
    let bytes: Vec<_> = text
        .into_iter()
        .take(1023)
        .map(|u| u8::try_from(u).unwrap_or(b'?'))
        .collect();
    send(a, o, c, &bytes)
}

fn receive(
    a: CoreAccess<'_>,
    o: *mut UObject,
    c: &NativeCall<'_>,
    buf: &mut [u8],
) -> RuntimeResult<usize> {
    let from = address_slot(c, 0, true)?;
    let flag = int_slot(a, o, "DataPending")?;
    if buf.is_empty() {
        return Ok(0);
    }
    with_socket(a, o, |socket| {
        let Some(socket) = socket else { return Ok(0) };
        let packet = match socket.recv_from(buf) {
            Ok((len, SocketAddr::V4(src))) => Some((len, src)),
            Ok(_) => return Err(RuntimeError::new("Unexpected IPv6 datagram")),
            Err(e) if e.kind() == io::ErrorKind::WouldBlock => None,
            Err(e) => return Err(io_error(e)),
        };
        // SAFETY: validated reflected flag and out parameter.
        unsafe {
            flag.write_unaligned(i32::from(available(socket)?));
        }
        if let Some((len, src)) = packet {
            unsafe {
                from.write_unaligned([u32::from(*src.ip()) as i32, i32::from(src.port())]);
            }
            Ok(len)
        } else {
            Ok(0)
        }
    })
}
unsafe fn read_binary(
    a: CoreAccess<'_>,
    o: *mut UObject,
    c: &mut NativeCall<'_>,
) -> RuntimeResult<()> {
    let mut data = [0; 255];
    let max = count(c, 1, true)?;
    let n = receive(a, o, c, &mut data[..max])?;
    for (i, b) in data[..n].iter().enumerate() {
        c.set_byte(Argument(2), i, *b)?;
    }
    c.set_int(Return, 0, n as i32)
}
unsafe fn read_text(
    a: CoreAccess<'_>,
    o: *mut UObject,
    c: &mut NativeCall<'_>,
) -> RuntimeResult<()> {
    let mut data = [0; 1023];
    let n = receive(a, o, c, &mut data)?;
    if n > 0 {
        let text: Vec<_> = hp2_core::ansi::ansi_scalars(data[..n].iter().copied()).collect();
        c.set_string(Argument(1), 0, &text)?;
    }
    c.set_int(Return, 0, n as i32)
}
