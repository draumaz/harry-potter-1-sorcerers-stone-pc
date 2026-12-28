"""Request a normal X11 window close after the packaged HP1 title appears."""

import ctypes as c
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import time

from Hp1Preview import verify
from Hp1PreviewLaunch import verify_extraction


class ClientMessage(c.Structure):
    # XClientMessageEvent, with the five native longs used for format 32.
    _fields_ = [("type", c.c_int), ("serial", c.c_ulong), ("sent", c.c_int),
                ("display", c.c_void_p), ("window", c.c_ulong), ("message_type", c.c_ulong),
                ("format", c.c_int), ("data", c.c_long * 5)]


class XEvent(c.Union):
    _fields_ = [("client", ClientMessage), ("pad", c.c_long * 24)]


def close_player(pid: int) -> None:
    """Address only the window owned by this invocation's player process."""
    x = c.CDLL("libX11.so.6")
    display, xid, integer = c.c_void_p, c.c_ulong, c.c_int
    numbers = c.POINTER(xid)
    x.XOpenDisplay.argtypes = [c.c_char_p]
    x.XOpenDisplay.restype = display
    x.XDefaultRootWindow.argtypes = [display]
    x.XDefaultRootWindow.restype = xid
    x.XInternAtom.argtypes = [display, c.c_char_p, integer]
    x.XInternAtom.restype = xid
    x.XGetWindowProperty.argtypes = [display, xid, xid, c.c_long, c.c_long, integer, xid,
                                     numbers, c.POINTER(integer), numbers, numbers, c.POINTER(numbers)]
    x.XQueryTree.argtypes = [display, xid, numbers, numbers, c.POINTER(numbers), c.POINTER(c.c_uint)]
    x.XSendEvent.argtypes = [display, xid, integer, c.c_long, c.POINTER(XEvent)]
    x.XFree.argtypes = [c.c_void_p]
    x.XCloseDisplay.argtypes = [display]
    connection = x.XOpenDisplay(None)
    if not connection:
        raise RuntimeError("An X11 or Xwayland display is required")

    def atom(name):
        return x.XInternAtom(connection, name, 0)

    def property_values(window, name):
        kind, bits, count, remaining, data = xid(), integer(), xid(), xid(), numbers()
        status = x.XGetWindowProperty(connection, window, atom(name), 0, 4096, 0, 0,
                                      c.byref(kind), c.byref(bits), c.byref(count),
                                      c.byref(remaining), c.byref(data))
        try:
            if status or bits.value != 32 or remaining.value:
                return []
            return data[:count.value] if count.value else []
        finally:
            if data:
                x.XFree(data)

    try:
        root = x.XDefaultRootWindow(connection)
        windows = property_values(root, b"_NET_CLIENT_LIST")
        if not windows:
            # A bare X server has no window manager to publish the client list.
            top, parent, children, count = xid(), xid(), numbers(), c.c_uint()
            if not x.XQueryTree(connection, root, c.byref(top), c.byref(parent),
                                c.byref(children), c.byref(count)):
                raise RuntimeError("Cannot enumerate top-level X11 windows")
            windows = children[:count.value] if count.value else []
            if children:
                x.XFree(children)
        delete = atom(b"WM_DELETE_WINDOW")
        owned = [w for w in windows if property_values(w, b"_NET_WM_PID") == [pid]
                 and delete in property_values(w, b"WM_PROTOCOLS")]
        if len(owned) != 1:
            raise RuntimeError(f"Expected one closable window for player {pid}, got {owned}")
        event = XEvent()
        event.client = ClientMessage(33, 0, 1, connection, owned[0], atom(b"WM_PROTOCOLS"), 32)
        event.client.data[0] = delete
        if not x.XSendEvent(connection, owned[0], 0, 0, c.byref(event)):
            raise RuntimeError("Failed to send WM_DELETE_WINDOW")
    finally:
        x.XCloseDisplay(connection)


def main(archive: Path, binary: Path, data: Path) -> None:
    verify(archive, release=True)
    app = binary.parent.parent
    verify_extraction(app, archive)
    work = Path(tempfile.mkdtemp(prefix="desktop-", dir=os.environ["HP2_ARTIFACT_DIR"]))
    home = work / "Home"
    home.mkdir()
    env = dict(os.environ, HOME=str(home), XDG_DATA_HOME=str(home / ".local/share"),
               HP2_CRASH_LOG_DIR=str(work / "Logs"), HP2_STOCK_DISPLAY_TRACE="1")
    for key in ("WAYLAND_DISPLAY", "HP2_BACKGROUND", "HP2_DETERMINISTIC_VERIFICATION"):
        env.pop(key, None)
    log = work / "play.log"
    with log.open("wb") as stream:
        player = subprocess.Popen([app / "play", data, "-nosound", "-log"], cwd=work, env=env,
                                  stdin=subprocess.DEVNULL, stdout=stream, stderr=subprocess.STDOUT)
        try:
            deadline = time.monotonic() + 120
            while b"ChangePage Transient.FEMainPage" not in log.read_bytes():
                if player.poll() is not None or time.monotonic() > deadline:
                    raise RuntimeError(f"Title did not appear in {log}")
                time.sleep(0.2)
            close_player(player.pid)
            if player.wait(timeout=20) != 0:
                raise RuntimeError(f"Abnormal exit after desktop close request in {log}")
        finally:
            if player.poll() is None:
                player.kill()
                player.wait()
    text = log.read_text(encoding="utf-8", errors="replace")
    if ("<HP1_SCRIPT_BACKEND> data-hp1 reference-interpreter" not in text
            or "StockDisplayProbe startup requested=BorderlessFullscreen actual=BorderlessFullscreen" not in text
            or not re.search(r"WgpuDrv: frames presented=[1-9]\d* occluded=\d+ outdated=\d+ other_failure=0", text)
            or "Saving game..." in text or list((work / "Logs").glob("crash-*.log"))):
        raise RuntimeError(f"Missing live display or clean shutdown evidence in {log}")
    print(f"HP1 title presented and WM_DELETE_WINDOW closed the player cleanly in {work}")


if __name__ == "__main__":
    main(*map(Path, sys.argv[1:]))
