//! Linux permits binding a stream socket before choosing between listen and
//! connect. Keep the same socket and reserved local port across that choice.
use std::{
    io,
    net::{SocketAddrV4, TcpListener, TcpStream},
    os::fd::{AsRawFd, FromRawFd, OwnedFd},
};

pub(super) struct Bound(OwnedFd);

fn address(addr: SocketAddrV4) -> libc::sockaddr_in {
    libc::sockaddr_in {
        sin_family: libc::AF_INET as _,
        sin_port: addr.port().to_be(),
        sin_addr: libc::in_addr {
            s_addr: u32::from_ne_bytes(addr.ip().octets()),
        },
        sin_zero: [0; 8],
    }
}

const SIZE: libc::socklen_t = size_of::<libc::sockaddr_in>() as _;

impl Bound {
    pub(super) fn bind(addr: SocketAddrV4) -> io::Result<(Self, u16)> {
        // SAFETY: Linux socket takes integer arguments only. Take exclusive
        // ownership immediately on success, including all later error paths.
        let raw = unsafe {
            libc::socket(
                libc::AF_INET,
                libc::SOCK_STREAM | libc::SOCK_CLOEXEC | libc::SOCK_NONBLOCK,
                0,
            )
        };
        if raw < 0 {
            return Err(io::Error::last_os_error());
        }
        let fd = unsafe { OwnedFd::from_raw_fd(raw) };
        let mut local = address(addr);
        let mut len = SIZE;
        // SAFETY: live descriptor and correctly sized IPv4 storage. The
        // kernel supplies the actual port when the caller requested zero.
        unsafe {
            if libc::bind(raw, (&raw const local).cast(), SIZE) != 0
                || libc::getsockname(raw, (&raw mut local).cast(), &mut len) != 0
            {
                return Err(io::Error::last_os_error());
            }
        }
        Ok((Self(fd), u16::from_be(local.sin_port)))
    }

    pub(super) fn listen(self) -> io::Result<TcpListener> {
        // SAFETY: bound, nonblocking stream socket owned by this call.
        if unsafe { libc::listen(self.0.as_raw_fd(), 16) } != 0 {
            return Err(io::Error::last_os_error());
        }
        Ok(self.0.into())
    }

    pub(super) fn connect(self, remote: SocketAddrV4) -> io::Result<TcpStream> {
        let remote = address(remote);
        // SAFETY: live nonblocking socket. The IPv4 address is borrowed for
        // the duration of connect, even if completion is asynchronous.
        if unsafe { libc::connect(self.0.as_raw_fd(), (&raw const remote).cast(), SIZE) } != 0 {
            let error = io::Error::last_os_error();
            if error.raw_os_error() != Some(libc::EINPROGRESS) {
                return Err(error);
            }
        }
        Ok(self.0.into())
    }
}
