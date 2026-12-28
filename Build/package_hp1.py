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


def build(target: Path, cargo: str) -> bytes:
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
    result = subprocess.run(
        [cargo, "build", "--release", "--offline", "--locked", "--no-default-features",
         "--package=hp2-game", "--bin=hp2_game_rust", "--features=hp1-reference",
         "--target-dir", str(target), "--message-format=json-render-diagnostics"],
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
    return data


LAUNCH = b"""#!/usr/bin/env bash
set -eu
if (( $# < 1 )); then
    echo "Usage: ./play /path/to/HarryPotter1/Unreal [-window]" >&2
    exit 2
fi
here=$(cd -- "$(dirname -- "$0")" && pwd -P)
root=$(cd -- "$1" && pwd -P)
shift
exec "$here/bin/hp1" "-datadir=$root" "$@"
"""

README = b"""HP1 for Linux x86-64
Private interpreter preview

This experimental build requires your own US English PC data. It contains
no game data or importer. The HP2 importer mentioned in the upstream
notices is for the separate HP2 game.

1. Use your local prepared Unreal folder. Follow the source distribution's
   data instructions, including System/0/Default.ini as System/Default.ini.
2. To check a previously generated local manifest, run
   python3 tools/prepare_hp1_data.py --root /path/to/Unreal --check
3. Launch with ./play /path/to/Unreal
   Add -window for windowed mode. Quote paths containing spaces.

Use an x86-64 Linux desktop with Vulkan drivers and X11 or Xwayland.
The host provides GTK 3, libX11, libudev, PulseAudio, ALSA and glibc.
This is a local build. Compatibility with older distributions is untested.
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
    args = parser.parse_args()
    player = build(args.target_dir.resolve(), args.cargo)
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
