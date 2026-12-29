#!/usr/bin/env python3
"""Build Linux HP1 interpreter packages from an explicit file list."""

from __future__ import annotations

import argparse
import gzip
from hashlib import sha256
import io
import json
import os
from pathlib import Path
import platform
import re
import subprocess
import sys
import tarfile
import tempfile

ROOT = Path(__file__).resolve().parents[1]
NAME = "hp1-linux-x86_64-preview"
VERSION = "1.0.0"
RELEASE_NAME = f"hp1-linux-x86_64-v{VERSION}"
RELEASE_GLIBC = "2.35"
FILES = {
    "LICENSE": "LICENSE",
    "licenses/NOTICE.md": "NOTICE.md",
    "licenses/RUNTIME-LICENSES.txt": "ThirdParty/rust/RUNTIME-LICENSES.txt",
    "licenses/sadie_h14_LICENSE.txt": "crates/hp2-audio/src/sadie_h14_LICENSE.txt",
    "licenses/sadie_h14_provenance.txt": "crates/hp2-audio/src/sadie_h14_provenance.txt",
    "licenses/Liberation.txt": "ThirdParty/fonts/LICENSE-Liberation.txt",
    "licenses/NotoSansCJK.txt": "ThirdParty/fonts/LICENSE-NotoSansCJK.txt",
    "licenses/vgmstream.txt": "ThirdParty/vgmstream/COPYING",
    "licenses/gilrs.txt": "ThirdParty/rust/gilrs/LICENSE-MIT",
    "licenses/controllers.txt": "ThirdParty/rust/gilrs/SDL_GameControllerDB/LICENSE",
    "licenses/hrtf.txt": "ThirdParty/rust/hrtf/LICENSE",
    "tools/prepare_hp1_data.py": "Build/prepare_hp1_data.py",
}


def linux_link(sysroot: Path) -> list[str]:
    """Use the target distribution's development files at the final link only."""
    usr = sysroot / "usr/lib/x86_64-linux-gnu"
    lib = sysroot / "lib/x86_64-linux-gnu"
    for name in ("Scrt1.o", "crti.o", "crtn.o", "libc.so", "libm.so", "libX11.so",
                 "libgtk-3.so", "libudev.so", "libpulse.so", "libasound.so"):
        path = usr / name
        if not path.is_file() or not path.resolve().is_relative_to(sysroot):
            raise ValueError(f"Missing or external sysroot input {name}")
    return ["--", "-C", f"link-arg=--sysroot={sysroot}", "-C", f"link-arg=-B{usr}/",
            "-L", f"native={usr}", "-L", f"native={lib}"]


def check_versions(text: str, limit: str | None) -> str:
    versions = re.findall(r"Name: GLIBC_(\S+)", text)
    numeric = [v for v in versions if re.fullmatch(r"[0-9]+(?:\.[0-9]+)+", v)]
    if not numeric:
        raise ValueError("No glibc version requirements found")
    newest = max(tuple(map(int, v.split("."))) for v in numeric)
    version = ".".join(map(str, newest))
    if limit is not None:
        if not re.fullmatch(r"[0-9]+\.[0-9]+(?:\.[0-9]+)?", limit):
            raise ValueError("Use a numeric GLIBC limit such as 2.35")
        if len(numeric) != len(versions):
            raise ValueError("Cannot verify a numeric limit with additional glibc ABI tags")
        if newest > tuple(map(int, limit.split("."))):
            raise ValueError(f"Player requires GLIBC_{version} above configured limit {limit}")
    return version


def glibc_version(binary: Path, limit: str | None) -> str:
    text = subprocess.check_output(["readelf", "--wide", "--version-info", "--dynamic", str(binary)],
                                   env=dict(os.environ, LC_ALL="C"), text=True)
    if "(RPATH)" in text or "(RUNPATH)" in text:
        raise ValueError("Player must use the host library search path")
    return check_versions(text, limit)


def build(target: Path, cargo: str, sysroot: Path | None, limit: str | None) -> bytes:
    """Request only the reference graph and check the actual compiler outputs."""
    if sys.platform != "linux" or platform.machine() != "x86_64":
        raise ValueError("Packaging requires a native Linux x86-64 build")
    registry = Path(os.environ.get("CARGO_HOME", Path.home() / ".cargo")).resolve()
    env = os.environ.copy()
    # Use a private target directory. Keep user and build paths out of panic
    # locations even after the linker has stripped the debugging sections.
    env["CARGO_ENCODED_RUSTFLAGS"] = "\x1f".join(
        f"--remap-path-prefix={source}={dest}"
        for source, dest in ((Path.home(), "/home/user"), (ROOT, "/hp1"),
                             (target, "/build"), (registry, "/cargo"))
    )
    env["CARGO_PROFILE_RELEASE_STRIP"] = "symbols"
    env["CARGO_PROFILE_RELEASE_DEBUG"] = "0"
    link = linux_link(sysroot) if sysroot else []
    result = subprocess.run(
        [cargo, "rustc" if link else "build", "--release", "--offline", "--locked", "--no-default-features",
         "--package=hp2-game", "--bin=hp2_game_rust", "--features=hp1-reference",
         "--target-dir", str(target), "--message-format=json-render-diagnostics", *link],
        cwd=ROOT, env=env, stdout=subprocess.PIPE, check=True,
    )
    binaries = []
    for row in map(json.loads, result.stdout.splitlines()):
        if row["reason"] != "compiler-artifact":
            continue
        name = row["target"]["name"]
        if name.startswith("hp2_script_aot") or "compiled-script-catalog" in row["features"]:
            raise ValueError("Unexpected compiled script dependency in interpreter build")
        if name == "hp2_game_rust":
            if row["features"] != ["hp1-reference"] or row["target"]["kind"] != ["bin"]:
                raise ValueError("Unexpected player feature graph")
            binaries.append(Path(row["executable"]))
    if binaries != [target / "release/hp2_game_rust"] or binaries[0].is_symlink():
        raise ValueError("Expected one native interpreter executable from Cargo")
    data = binaries[0].read_bytes()
    if data[:6] != b"\x7fELF\x02\x01" or data[18:20] != b"\x3e\x00":
        raise ValueError("Expected a little-endian x86-64 ELF player")
    for source in (ROOT, registry, target, Path.home()):
        if len(source.parts) > 2 and os.fsencode(source) + b"/" in data:
            raise ValueError("Local build paths remain in the executable")
    if sysroot and os.fsencode(sysroot) + b"/" in data:
        raise ValueError("Local sysroot path remains in the executable")
    print("Highest required glibc symbol version", glibc_version(binaries[0], limit))
    return data


LAUNCH_HEADER = b"""#!/usr/bin/env bash
set -eu
unset CDPATH
here=$(dirname -- "$(readlink -f -- "$0")")
"""
LAUNCH_BODY = b"""\
usage() {
    echo "Usage: ./play [data-directory] [-window]" >&2
    echo "       ./play --install-data /path/to/disc" >&2
    echo "       ./play --check-data" >&2
    echo "Run ./play --help for US retail data preparation instructions." >&2
    exit 2
}
if [[ ${1:-} == --help || ${1:-} == -h ]]; then
    cat "$here/README.txt"
    exit 0
fi
# Follow the player's Linux data-home rules, keeping retail files separate
# from the writable User directory even when the package is read-only.
if [[ ${XDG_DATA_HOME:-} == /* ]]; then
    data_home=$XDG_DATA_HOME
else
    data_home=${HOME:?Set HOME or an absolute XDG_DATA_HOME}/.local/share
fi
root=$data_home/harry-potter-1/Unreal
if [[ ${1:-} == --install-data ]]; then
    [[ $# == 2 && -d $2 ]] || usage
    exec python3 -I -B "$here/tools/prepare_hp1_data.py" --from-disc="$2" --root="$root"
elif [[ ${1:-} == --check-data ]]; then
    [[ $# == 1 ]] || usage
    exec python3 -I -B "$here/tools/prepare_hp1_data.py" --root="$root" --check
elif [[ $# -gt 0 && -d $1 ]]; then
    root=$1
    shift
elif [[ ( $# -gt 0 && $1 != -* ) || ! -f "$root/hp1-data-manifest.json" ]]; then
    usage
fi
root=$(cd -- "$root" && pwd -P)
exec "$here/bin/hp1" "-datadir=$root" "$@"
"""
LAUNCH = LAUNCH_HEADER + LAUNCH_BODY
RELEASE_TITLE = f"HP1 for Linux x86-64 v{VERSION}"
RELEASE_LAUNCH = LAUNCH_HEADER + f"""\
if [[ ${{1:-}} == --version ]]; then
    echo "{RELEASE_TITLE}"
    exit 0
fi
""".encode() + LAUNCH_BODY

README = b"""HP1 for Linux x86-64
Private interpreter preview

This experimental build requires your own US English PC data. No game
data is included. The HP2 importer in the upstream notices is for HP2.

With a mounted US retail disc, choose a new local folder. Run these
commands from the extracted package using Python 3.10 or later. Replace
/path/to/disc with the folder that contains System, Maps and Music.

  ./play --install-data "/path/to/disc"
  ./play --check-data
  ./play -window

Install once. The tool copies and verifies 269 files, including the
English template from System/0. It uses $XDG_DATA_HOME/harry-potter-1/Unreal
or ~/.local/share/harry-potter-1/Unreal and refuses to overwrite an
existing directory. Run ./play to use your configured display mode.

Use Options to change the FPS cap or turn on Show FPS. A padlock means
the launcher has set HP1_FPS_CAP for this session. To try the original
menus and lettering, run HP1_STOCK_MENUS=1 HP1_BITMAP_TEXT=1 ./play.

Already have prepared data elsewhere? Run ./play "/path/to/Unreal"
directly. This leaves the default installation alone. Python is needed
only for installation and data checks.

Use an x86-64 Linux desktop with Vulkan drivers and X11 or Xwayland.
The host provides GTK 3, libX11, libudev, PulseAudio, ALSA and glibc.
The minimum glibc version depends on the build host or selected SDK.
Back up existing saves before testing. On Linux the user directory is
$XDG_DATA_HOME/harry-potter-1/User or ~/.local/share/harry-potter-1/User.
Use a separate XDG_DATA_HOME for a clean profile. Keep your data, saves
and logs private. Verify the extracted files with sha256sum -c SHA256SUMS.
"""


RELEASE_README = f"""{RELEASE_TITLE}
Harry Potter and the Sorcerer's Stone (2001) | Offline single-player

You need your own US English PC disc. This unofficial port includes no
game data. The player runs the original scripts from your installation.

First launch
------------
Extract into a new folder and open a terminal in it. Mount the disc.
Replace /path/to/disc with the folder containing System, Maps and Music.

  sha256sum -c SHA256SUMS
  ./play --install-data "/path/to/disc"
  ./play --check-data
  ./play

The installer copies and verifies 269 files. It refuses to overwrite
an existing installation. Once installed, you can unmount the disc.
For later launches, use ./play or ./play -window. With a prepared data
folder elsewhere, use ./play "/path/to/Unreal". Run ./play --version to
check the package version.

Requirements
------------
Linux x86-64, glibc {RELEASE_GLIBC} or newer, Vulkan drivers, X11 or Xwayland,
GTK 3, libX11, libudev, PulseAudio and ALSA. Use Python 3.10 or newer
for installation and data checks. Play works without Python.

Saves and settings
------------------
Look in ~/.local/share/harry-potter-1 or, if you set an absolute data
home, $XDG_DATA_HOME/harry-potter-1. Unreal holds the game files.
User/Save holds your slots. Back up the entire User directory before
upgrading. Keep the files for each slot together. Start a new game or
use this port's saves. Original Windows save imports are unsupported.

In Options, choose 30, 60, 120, 144 FPS or Uncapped. Show FPS toggles
the counter. A padlock means HP1_FPS_CAP is set for this session.
Run HP1_STOCK_MENUS=1 HP1_BITMAP_TEXT=1 ./play for the original menus
and lettering.
Run ./play -window if full screen fails. If a data check fails, keep
User safe and install from the original disc into a fresh data home.

Based on cefege's Rust engine. See LICENSE and licenses/ for attribution.
The HP2 importer mentioned in the upstream notices is separate.
Source and issue tracker
https://github.com/draumaz/harry-potter-1-sorcerers-stone-pc
Keep game files, saves, and private logs out of public issue reports.
""".encode()


def payload(player: bytes, *, release: bool = False) -> dict[str, bytes]:
    entries = {"bin/hp1": player, "play": RELEASE_LAUNCH if release else LAUNCH,
               "README.txt": RELEASE_README if release else README}
    for name, relative in FILES.items():
        source = ROOT / relative
        if source.resolve(strict=True) != source or not source.is_file():
            raise ValueError(f"Expected a regular source file at {relative}")
        entries[name] = source.read_bytes()
    entries["SHA256SUMS"] = "".join(
        f"{sha256(data).hexdigest()}  {name}\n" for name, data in sorted(entries.items())
    ).encode()
    return entries


def archive(destination: Path, entries: dict[str, bytes], *, release: bool = False) -> None:
    """Make a stable tarball. Never collect a directory or reuse staging files."""
    with destination.open("xb") as stream, gzip.GzipFile(
        fileobj=stream, mode="wb", filename="", mtime=0, compresslevel=6
    ) as zipped, tarfile.open(fileobj=zipped, mode="w", format=tarfile.USTAR_FORMAT) as tar:
        for name, data in sorted(entries.items()):
            item = tarfile.TarInfo(f"{RELEASE_NAME if release else NAME}/{name}")
            item.mode = 0o755 if name in {"bin/hp1", "play"} else 0o644
            item.size = len(data)
            tar.addfile(item, io.BytesIO(data))


def store_package(output: Path, player: bytes, *, release: bool = False) -> Path:
    """Keep existing packages immutable, including fixed-name release files."""
    output.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=output) as scratch:
        new = Path(scratch) / "hp1.tar.gz"
        archive(new, payload(player, release=release), release=release)
        digest = sha256(new.read_bytes()).hexdigest()
        name = RELEASE_NAME if release else f"{NAME}-{digest[:16]}"
        destination = output / f"{name}.tar.gz"
        files = {destination: new}
        if release:
            checksum = Path(scratch) / "checksum"
            checksum.write_bytes(f"{digest}  {destination.name}\n".encode())
            files[output / (destination.name + ".sha256")] = checksum
        for target, source in files.items():
            if target.is_symlink() or (target.exists() and target.read_bytes() != source.read_bytes()):
                raise ValueError(f"Refusing to replace a different package file at {target}")
        for target, source in files.items():
            if not target.exists():
                os.link(source, target)
    print(f"Player SHA-256 {sha256(player).hexdigest()}")
    print(f"{digest}  {destination}")
    return destination


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--target-dir", type=Path, required=True, help="Private Cargo build cache")
    parser.add_argument("--output", type=Path, required=True, help="Directory for the local archive")
    parser.add_argument("--cargo", default="cargo")
    parser.add_argument("--sysroot", type=Path, help="Optional x86-64 multiarch SDK for the final link")
    parser.add_argument("--max-glibc", help="Reject a player importing newer glibc symbols")
    parser.add_argument("--release", action="store_true",
                        help="Build the standalone versioned package and its SHA-256 file")
    args = parser.parse_args()
    if args.release and args.max_glibc not in (None, RELEASE_GLIBC):
        parser.error(f"The standalone release requires --max-glibc={RELEASE_GLIBC}")
    player = build(args.target_dir.resolve(), args.cargo,
                   args.sysroot.resolve(strict=True) if args.sysroot else None,
                   RELEASE_GLIBC if args.release else args.max_glibc)
    store_package(args.output, player, release=args.release)


if __name__ == "__main__":
    main()
