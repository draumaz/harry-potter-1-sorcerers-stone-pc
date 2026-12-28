#!/usr/bin/env python3
"""Build a private Linux HP1 interpreter preview from an explicit file list."""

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
        raise ValueError("The preview currently requires a native Linux x86-64 build")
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


LAUNCH = b"""#!/usr/bin/env bash
set -eu
unset CDPATH
here=$(dirname -- "$(readlink -f -- "$0")")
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


def payload(player: bytes) -> dict[str, bytes]:
    entries = {"bin/hp1": player, "play": LAUNCH, "README.txt": README}
    for name, relative in FILES.items():
        source = ROOT / relative
        if source.resolve(strict=True) != source or not source.is_file():
            raise ValueError(f"Expected a regular source file at {relative}")
        entries[name] = source.read_bytes()
    entries["SHA256SUMS"] = "".join(
        f"{sha256(data).hexdigest()}  {name}\n" for name, data in sorted(entries.items())
    ).encode()
    return entries


def archive(destination: Path, entries: dict[str, bytes]) -> None:
    """Make a stable tarball. Never collect a directory or reuse staging files."""
    with destination.open("xb") as stream, gzip.GzipFile(
        fileobj=stream, mode="wb", filename="", mtime=0, compresslevel=6
    ) as zipped, tarfile.open(fileobj=zipped, mode="w", format=tarfile.USTAR_FORMAT) as tar:
        for name, data in sorted(entries.items()):
            item = tarfile.TarInfo(f"{NAME}/{name}")
            item.mode = 0o755 if name in {"bin/hp1", "play"} else 0o644
            item.size = len(data)
            tar.addfile(item, io.BytesIO(data))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--target-dir", type=Path, required=True, help="Private Cargo build cache")
    parser.add_argument("--output", type=Path, required=True, help="Directory for the local archive")
    parser.add_argument("--cargo", default="cargo")
    parser.add_argument("--sysroot", type=Path, help="Optional x86-64 multiarch SDK for the final link")
    parser.add_argument("--max-glibc", help="Reject a player importing newer glibc symbols")
    args = parser.parse_args()
    player = build(args.target_dir.resolve(), args.cargo,
                   args.sysroot.resolve(strict=True) if args.sysroot else None, args.max_glibc)
    args.output.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=args.output) as scratch:
        new = Path(scratch) / "preview.tar.gz"
        archive(new, payload(player))
        digest = sha256(new.read_bytes()).hexdigest()
        destination = args.output / f"{NAME}-{digest[:16]}.tar.gz"
        if destination.is_symlink() or (destination.exists() and destination.read_bytes() != new.read_bytes()):
            raise ValueError("Refusing to replace a different package")
        if not destination.exists():
            new.rename(destination)
    print(f"Player SHA-256 {sha256(player).hexdigest()}")
    print(f"{digest}  {destination}")


if __name__ == "__main__":
    main()
