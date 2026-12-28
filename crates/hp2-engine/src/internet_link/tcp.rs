//! Linux stream sockets for HP1 IpDrv. Keep all descriptors and unsent data
//! with the live engine owner. Script integers never identify OS resources.
mod peers;
mod socket;
use super::*;
use events::Payload;
use hp2_abi::engine::generated::AActor;
use socket::Bound;
use std::{
    collections::{HashMap, VecDeque},
    io::{Read, Write},
    net::{TcpListener, TcpStream},
};

enum State {
    Bound(Bound),
    Listen(TcpListener),
    Connecting(TcpStream),
    Connected(TcpStream),
    Closing(TcpStream),
    Closed,
}

#[derive(Clone, Copy, PartialEq, Eq)]
enum Event {
    Opened,
    Accepted,
    Closed,
}

pub(crate) struct Link {
    state: State,
    event: Option<Event>,
    out: VecDeque<u8>,
    line: Vec<u8>,
}

impl Link {
    fn close(&mut self) {
        self.state = State::Closed;
        self.event = Some(Event::Closed);
        self.out.clear();
        self.line.clear();
    }

    fn flush(&mut self) -> io::Result<()> {
        let (State::Connected(stream) | State::Closing(stream)) = &self.state else {
            return Ok(());
        };
        let mut stream = stream;
        while !self.out.is_empty() {
            match stream.write(self.out.as_slices().0) {
                Ok(0) => return Err(io::ErrorKind::WriteZero.into()),
                Ok(n) => {
                    self.out.drain(..n);
                }
                Err(e) if e.kind() == io::ErrorKind::WouldBlock => return Ok(()),
                Err(e) => return Err(e),
            }
        }
        if matches!(self.state, State::Closing(_)) {
            self.close();
        }
        Ok(())
    }

    fn advance(&mut self, listener_has_children: bool) -> io::Result<()> {
        match &self.state {
            State::Connecting(stream) => {
                if let Some(error) = stream.take_error()? {
                    return Err(error);
                }
                match stream.peer_addr() {
                    Ok(_) => {
                        let State::Connecting(stream) =
                            std::mem::replace(&mut self.state, State::Closed)
                        else {
                            unreachable!()
                        };
                        self.state = State::Connected(stream);
                        self.event = Some(Event::Opened);
                    }
                    Err(e) if e.kind() == io::ErrorKind::NotConnected => {}
                    Err(e) => return Err(e),
                }
            }
            State::Listen(listener) if !listener_has_children => match listener.accept() {
                Ok((stream, _)) => {
                    stream.set_nonblocking(true)?;
                    self.state = State::Connected(stream);
                    self.event = Some(Event::Accepted);
                }
                Err(e) if e.kind() == io::ErrorKind::WouldBlock => {}
                Err(e) => return Err(e),
            },
            _ => self.flush()?,
        }
        Ok(())
    }

    fn waiting(&mut self) -> io::Result<bool> {
        let State::Connected(stream) = &self.state else {
            return Ok(false);
        };
        match stream.peek(&mut [0]) {
            Ok(0) => {
                self.close();
                Ok(false)
            }
            Ok(_) => Ok(true),
            Err(e) if e.kind() == io::ErrorKind::WouldBlock => Ok(false),
            Err(e) => Err(e),
        }
    }
}

type Links = HashMap<usize, Link>;

fn with_links<T>(
    a: CoreAccess<'_>,
    o: *mut UObject,
    f: impl FnOnce(&mut Links, usize) -> RuntimeResult<T>,
) -> RuntimeResult<T> {
    let owner = a
        .owner_context::<EngineState>()
        .ok_or_else(|| RuntimeError::new("Missing TCP engine owner"))?;
    if o.is_null() || !a.contains_object(o) {
        return Err(RuntimeError::new("Invalid TCP receiver"));
    }
    f(&mut owner.hp1_tcp.borrow_mut(), o as usize)
}

fn byte(a: CoreAccess<'_>, o: *mut UObject, field: &str) -> RuntimeResult<*mut u8> {
    link_slot(a, o, field, "ByteProperty")
}

fn state(a: CoreAccess<'_>, o: *mut UObject, link: &mut Link) -> RuntimeResult<bool> {
    let state = byte(a, o, "LinkState")?;
    let pending = int_slot(a, o, "DataPending")?;
    let waiting = match link.waiting() {
        Ok(waiting) => waiting,
        Err(_) => {
            link.close();
            false
        }
    };
    let code = match link.state {
        State::Closed => 0,
        State::Bound(_) => 1,
        State::Listen(_) => 2,
        State::Connecting(_) => 3,
        State::Connected(_) => 4,
        State::Closing(_) => 6,
    };
    // SAFETY: checked, live reflected fields and no script calls here.
    unsafe {
        state.write(code);
        pending.write_unaligned(i32::from(waiting));
    }
    Ok(waiting)
}

pub(super) fn pending(a: CoreAccess<'_>, o: *mut UObject) -> RuntimeResult<Option<bool>> {
    with_links(a, o, |links, key| {
        links
            .get_mut(&key)
            .map(|link| state(a, o, link))
            .transpose()
    })
}

pub(super) unsafe fn bind_port(
    a: CoreAccess<'_>,
    o: *mut UObject,
    c: &mut NativeCall<'_>,
) -> RuntimeResult<()> {
    let port_field = int_slot(a, o, "Port")?;
    let next = c.boolean(Argument(1), 0)?;
    let Ok(mut port) = u16::try_from(c.int(Argument(0), 0)?) else {
        return c.set_int(Return, 0, 0);
    };
    let interface = bind_interface(a)?;
    let result = with_links(a, o, |links, key| {
        if links
            .get(&key)
            .is_some_and(|l| !matches!(l.state, State::Closed))
        {
            return Ok(0);
        }
        let (socket, port) = loop {
            match Bound::bind(SocketAddrV4::new(interface, port)) {
                Ok(pair) => break pair,
                Err(e)
                    if next
                        && port != 0
                        && port < u16::MAX
                        && e.kind() == io::ErrorKind::AddrInUse =>
                {
                    port += 1
                }
                Err(_) => return Ok(0),
            }
        };
        let mut link = Link {
            state: State::Bound(socket),
            event: None,
            out: VecDeque::new(),
            line: Vec::new(),
        };
        state(a, o, &mut link)?;
        // SAFETY: Port is a checked live integer on this receiver.
        unsafe {
            port_field.write_unaligned(i32::from(port));
        }
        links.insert(key, link);
        Ok(i32::from(port))
    })?;
    c.set_int(Return, 0, result)
}

fn activate(
    a: CoreAccess<'_>,
    o: *mut UObject,
    f: impl FnOnce(Bound) -> io::Result<State>,
) -> RuntimeResult<bool> {
    with_links(a, o, |links, key| {
        let Some(link) = links.get_mut(&key) else {
            return Ok(false);
        };
        if !matches!(link.state, State::Bound(_)) {
            return Ok(false);
        }
        let State::Bound(bound) = std::mem::replace(&mut link.state, State::Closed) else {
            unreachable!()
        };
        let result = f(bound);
        let ok = result.is_ok();
        if let Ok(s) = result {
            link.state = s;
        }
        state(a, o, link)?;
        Ok(ok)
    })
}

pub(super) unsafe fn listen(
    a: CoreAccess<'_>,
    o: *mut UObject,
    c: &mut NativeCall<'_>,
) -> RuntimeResult<()> {
    let ok = activate(a, o, |s| s.listen().map(State::Listen))?;
    c.set_boolean(Return, 0, ok)
}

pub(super) unsafe fn open(
    a: CoreAccess<'_>,
    o: *mut UObject,
    c: &mut NativeCall<'_>,
) -> RuntimeResult<()> {
    // SAFETY: the input parameter is a checked IpAddr pair.
    let [ip, port] = unsafe { address_slot(c, 0, false)?.read_unaligned() };
    let Ok(port) = u16::try_from(port) else {
        return c.set_boolean(Return, 0, false);
    };
    if port == 0 {
        return c.set_boolean(Return, 0, false);
    }
    let addr = SocketAddrV4::new(Ipv4Addr::from(ip as u32), port);
    let ok = activate(a, o, |s| s.connect(addr).map(State::Connecting))?;
    c.set_boolean(Return, 0, ok)
}

pub(super) unsafe fn close(
    a: CoreAccess<'_>,
    o: *mut UObject,
    c: &mut NativeCall<'_>,
) -> RuntimeResult<()> {
    let ok = with_links(a, o, |links, key| {
        let Some(link) = links.get_mut(&key) else {
            return Ok(false);
        };
        if matches!(link.state, State::Closed | State::Closing(_)) {
            return Ok(false);
        }
        match std::mem::replace(&mut link.state, State::Closed) {
            State::Connected(stream) if !link.out.is_empty() => link.state = State::Closing(stream),
            _ => link.close(),
        }
        state(a, o, link)?;
        Ok(true)
    })?;
    c.set_boolean(Return, 0, ok)
}

pub(super) unsafe fn is_connected(
    a: CoreAccess<'_>,
    o: *mut UObject,
    c: &mut NativeCall<'_>,
) -> RuntimeResult<()> {
    let connected = with_links(a, o, |links, key| {
        let Some(link) = links.get_mut(&key) else {
            return Ok(false);
        };
        let dedicated =
            matches!(link.state, State::Listen(_)) && peers::accept_class(a, o)?.is_some();
        if link.advance(dedicated).is_err() {
            link.close();
        }
        state(a, o, link)?;
        Ok(matches!(link.state, State::Connected(_)))
    })?;
    c.set_boolean(Return, 0, connected)
}

// Limit the queue to prevent a client that never drains data from growing
// the game process indefinitely. A rejected write leaves the queue intact.
const QUEUE_LIMIT: usize = 1 << 20;
fn send(a: CoreAccess<'_>, o: *mut UObject, bytes: &[u8]) -> RuntimeResult<i32> {
    with_links(a, o, |links, key| {
        let Some(link) = links.get_mut(&key) else {
            return Ok(0);
        };
        if !matches!(link.state, State::Connected(_)) || bytes.len() > QUEUE_LIMIT - link.out.len()
        {
            return Ok(0);
        }
        link.out.extend(bytes);
        if link.flush().is_err() {
            link.close();
            state(a, o, link)?;
            return Ok(0);
        }
        Ok(bytes.len() as i32)
    })
}

pub(super) unsafe fn send_text(
    a: CoreAccess<'_>,
    o: *mut UObject,
    c: &mut NativeCall<'_>,
) -> RuntimeResult<()> {
    let mut data: Vec<u8> = c
        .string(Argument(0), 0)?
        .into_iter()
        .map(|v| u8::try_from(v).unwrap_or(b'?'))
        .collect();
    // SAFETY: reflected byte on the live link.
    if unsafe { byte(a, o, "LinkMode")?.read() } == 1 {
        data.extend(b"\r\n");
    }
    c.set_int(Return, 0, send(a, o, &data)?)
}
pub(super) unsafe fn send_binary(
    a: CoreAccess<'_>,
    o: *mut UObject,
    c: &mut NativeCall<'_>,
) -> RuntimeResult<()> {
    let mut data = [0; 255];
    let n = count(c, 0, false)?;
    for (i, b) in data[..n].iter_mut().enumerate() {
        *b = c.byte(Argument(1), i)?;
    }
    c.set_int(Return, 0, send(a, o, &data[..n])?)
}

fn read(link: &mut Link, buf: &mut [u8]) -> usize {
    let State::Connected(stream) = &link.state else {
        return 0;
    };
    let mut stream = stream;
    if buf.is_empty() {
        return 0;
    }
    match stream.read(buf) {
        Ok(0) => {
            link.close();
            0
        }
        Ok(n) => n,
        Err(e) if e.kind() == io::ErrorKind::WouldBlock => 0,
        Err(_) => {
            link.close();
            0
        }
    }
}

fn receive(a: CoreAccess<'_>, o: *mut UObject, buf: &mut [u8]) -> RuntimeResult<usize> {
    with_links(a, o, |links, key| {
        let Some(link) = links.get_mut(&key) else {
            return Ok(0);
        };
        let n = read(link, buf);
        state(a, o, link)?;
        Ok(n)
    })
}
pub(super) unsafe fn read_binary(
    a: CoreAccess<'_>,
    o: *mut UObject,
    c: &mut NativeCall<'_>,
) -> RuntimeResult<()> {
    let mut buf = [0u8; 255];
    let n = count(c, 0, true)?;
    let read = receive(a, o, &mut buf[..n])?;
    for (i, b) in buf[..read].iter().enumerate() {
        c.set_byte(Argument(1), i, *b)?;
    }
    c.set_int(Return, 0, read as i32)
}
pub(super) unsafe fn read_text(
    a: CoreAccess<'_>,
    o: *mut UObject,
    c: &mut NativeCall<'_>,
) -> RuntimeResult<()> {
    let mut buf = [0u8; 1023];
    let n = receive(a, o, &mut buf)?;
    if n != 0 {
        let units: Vec<_> = hp2_core::ansi::ansi_scalars(buf[..n].iter().copied()).collect();
        c.set_string(Argument(0), 0, &units)?;
    }
    c.set_int(Return, 0, n as i32)
}

fn error(e: io::Error) -> RuntimeError {
    RuntimeError::new("HP1 TCP operation failed").with_context(&e.to_string())
}

enum Action {
    Notify(Event),
    Data(Payload),
    Accept(*mut hp2_abi::engine::generated::UClass, TcpStream),
}

fn receive_event(link: &mut Link, mode: u8) -> RuntimeResult<Option<Action>> {
    let mut buf = [0u8; 1023];
    let count = match mode {
        0 => buf.len(),
        1 => {
            // Only remove as many bytes as the first line owns. Leave
            // subsequent lines with the socket, even if the callback switches
            // the link into manual mode or destroys the actor.
            let State::Connected(stream) = &link.state else {
                return Ok(None);
            };
            let got = match stream.peek(&mut buf) {
                Ok(n) => n,
                Err(e) if e.kind() == io::ErrorKind::WouldBlock => return Ok(None),
                Err(e) => return Err(error(e)),
            };
            buf[..got]
                .iter()
                .position(|&v| v == b'\n')
                .map_or(got, |n| n + 1)
        }
        2 => 255,
        _ => return Err(RuntimeError::new("Invalid TCP link mode")),
    };
    let n = read(link, &mut buf[..count]);
    if n == 0 {
        return Ok(None);
    }
    let data = match mode {
        0 => Payload::Text(buf[..n].to_vec()),
        1 => {
            if link.line.len() + n > QUEUE_LIMIT {
                link.close();
                return Err(RuntimeError::new("TCP line exceeded buffer limit"));
            }
            link.line.extend_from_slice(&buf[..n]);
            if link.line.last() != Some(&b'\n') {
                return Ok(None);
            }
            link.line.pop();
            if link.line.last() == Some(&b'\r') {
                link.line.pop();
            }
            Payload::Line(std::mem::take(&mut link.line))
        }
        _ => Payload::Binary(buf[..n].to_vec()),
    };
    Ok(Some(Action::Data(data)))
}

pub(super) unsafe fn tick(a: CoreAccess<'_>, actor: *mut AActor) -> RuntimeResult<()> {
    let o = actor.cast::<UObject>();
    let action = with_links(a, o, |links, key| {
        let Some(link) = links.get_mut(&key) else {
            return Ok(None);
        };
        if let State::Listen(listener) = &link.state
            && let Some(class) = peers::accept_class(a, o)?
        {
            return match listener.accept() {
                Ok((stream, _)) => {
                    stream.set_nonblocking(true).map_err(error)?;
                    Ok(Some(Action::Accept(class, stream)))
                }
                Err(e) if e.kind() == io::ErrorKind::WouldBlock => Ok(None),
                Err(e) => Err(error(e)),
            };
        }
        if link.advance(false).is_err() {
            link.close();
        }
        let waiting = state(a, o, link)?;
        if let Some(event) = link.event.take() {
            if let State::Connected(stream) = &link.state {
                let SocketAddr::V4(peer) = stream.peer_addr().map_err(error)? else {
                    return Err(RuntimeError::new("Unexpected IPv6 TCP peer"));
                };
                peers::remote(a, o, peer)?;
            }
            return Ok(Some(Action::Notify(event)));
        }
        if !waiting {
            return Ok(None);
        }
        // SAFETY: reflected bytes on the current live receiver.
        let (receive, mode) = unsafe {
            (
                byte(a, o, "ReceiveMode")?.read(),
                byte(a, o, "LinkMode")?.read(),
            )
        };
        match receive {
            0 => Ok(None),
            1 => receive_event(link, mode),
            _ => Err(RuntimeError::new("Invalid TCP receive mode")),
        }
    })?;
    // SAFETY: nothing above invoked game code. Do not access the actor or
    // the old socket again after an event can destroy or replace either.
    unsafe {
        match action {
            Some(Action::Notify(event)) => {
                let name = match event {
                    Event::Opened => "Opened",
                    Event::Accepted => "Accepted",
                    Event::Closed => "Closed",
                };
                if !a.execute_named_event(o, name)? {
                    return Err(RuntimeError::new("Missing TCP event").with_context(name));
                }
            }
            Some(Action::Data(data)) => events::dispatch(a, actor, None, data)?,
            Some(Action::Accept(class, stream)) => peers::attach(a, actor, class, stream)?,
            None => {}
        }
    }
    Ok(())
}

#[cfg(test)]
mod tests {
    use super::*;
    use std::time::{Duration, Instant};

    fn connection() -> (TcpStream, Link) {
        let listener = TcpListener::bind((Ipv4Addr::LOCALHOST, 0)).unwrap();
        let peer = TcpStream::connect(listener.local_addr().unwrap()).unwrap();
        peer.set_read_timeout(Some(Duration::from_secs(2))).unwrap();
        let (stream, _) = listener.accept().unwrap();
        stream.set_nonblocking(true).unwrap();
        (
            peer,
            Link {
                state: State::Connected(stream),
                event: None,
                out: VecDeque::new(),
                line: Vec::new(),
            },
        )
    }

    fn next_data(link: &mut Link, mode: u8) -> Payload {
        let start = Instant::now();
        loop {
            assert!(start.elapsed() < Duration::from_secs(2), "no data event");
            if link.waiting().unwrap()
                && let Some(Action::Data(payload)) = receive_event(link, mode).unwrap()
            {
                return payload;
            }
            std::thread::yield_now();
        }
    }

    #[test]
    fn fragmented_lines_and_mode_change() {
        let (mut peer, mut link) = connection();
        peer.write_all(b"hello\r").unwrap();
        let start = Instant::now();
        while link.line.len() < 6 {
            assert!(start.elapsed() < Duration::from_secs(2));
            assert!(receive_event(&mut link, 1).unwrap().is_none());
        }
        peer.write_all(b"\nnext\n!").unwrap();
        for text in [&b"hello"[..], &b"next"[..]] {
            let Payload::Line(data) = next_data(&mut link, 1) else {
                panic!("expected line")
            };
            assert_eq!(data, text);
        }
        let Payload::Text(text) = next_data(&mut link, 0) else {
            panic!("expected text")
        };
        assert_eq!(text, b"!");
        assert!(!link.waiting().unwrap());
    }

    #[test]
    fn binary_events_are_bounded_and_preserve_order() {
        let (mut peer, mut link) = connection();
        let packet: Vec<u8> = (0..=255).cycle().take(769).collect();
        peer.write_all(&packet).unwrap();
        let mut seen = Vec::new();
        while seen.len() < packet.len() {
            let Payload::Binary(bytes) = next_data(&mut link, 2) else {
                panic!("expected bytes")
            };
            assert!((1..=255).contains(&bytes.len()));
            seen.extend(bytes);
        }
        assert_eq!(seen, packet);
        assert!(!link.waiting().unwrap());
    }

    #[test]
    fn closing_flushes_remaining_bytes_before_eof() {
        let (mut peer, mut link) = connection();
        let State::Connected(stream) = link.state else {
            unreachable!()
        };
        link.state = State::Closing(stream);
        link.out.extend(b"last message");
        link.flush().unwrap();
        assert!(matches!(link.state, State::Closed));
        assert!(matches!(link.event.take(), Some(Event::Closed)));
        link.advance(false).unwrap();
        assert!(link.event.is_none());
        let mut message = Vec::new();
        peer.read_to_end(&mut message).unwrap();
        assert_eq!(message, b"last message");
    }
}
