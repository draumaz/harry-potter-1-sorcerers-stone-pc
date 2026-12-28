"""Check an HP1 Linux archive without installing or running its contents."""

import argparse
from hashlib import sha256
import os
from pathlib import Path
import sys
import tarfile
import tempfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "Build"))
import package_hp1 as package

# Keep this independent of the writer so adding an entry requires review.
RELEASE = "hp1-linux-x86_64-v1.0.0"
NAMES = {
    "bin/hp1", "play", "LICENSE", "README.txt", "SHA256SUMS",
    "licenses/NOTICE.md", "licenses/RUNTIME-LICENSES.txt",
    "licenses/sadie_h14_LICENSE.txt", "licenses/sadie_h14_provenance.txt",
    "licenses/gilrs.txt", "licenses/hrtf.txt", "licenses/controllers.txt",
    "licenses/Liberation.txt", "licenses/NotoSansCJK.txt", "licenses/vgmstream.txt",
    "tools/prepare_hp1_data.py",
}


def verify_versions() -> None:
    cases = [
        ("Name: GLIBC_2.9  Name: GLIBC_2.35  Name: GLIBC_2.2.5", "2.35", "2.35"),
        ("Name: GLIBC_2.2.5", "2.35", "2.2.5"),
        ("Name: GLIBC_2.9  Name: GLIBC_2.10", "2.9", None),
        ("Name: GLIBC_2.44", "2.35", None),
        ("Name: GLIBC_2.35  Name: GLIBC_ABI_DT_RELR", "2.35", None),
        ("Name: GLIBC_2.35", "2.35.0.0", None),
        ("Name: GCC_4.2.0", "2.35", None),
    ]
    for text, limit, expected in cases:
        try:
            version = package.check_versions(text, limit)
        except ValueError:
            if expected is not None:
                raise
        else:
            if version != expected:
                raise ValueError(f"Unexpected glibc requirement {version} for {text!r}")


def verify(path: Path, limit: str | None = None, *, release: bool = False) -> None:
    if path.is_symlink() or not path.is_file() or path.stat().st_size > 128 * 1024 * 1024:
        raise ValueError("Expected a regular local archive under 128 MiB")
    digest = sha256(path.read_bytes()).hexdigest()
    if release:
        checksum = path.with_name(path.name + ".sha256")
        if (path.name != f"{RELEASE}.tar.gz" or checksum.is_symlink() or not checksum.is_file()
                or checksum.read_bytes() != f"{digest}  {path.name}\n".encode()):
            raise ValueError("Unexpected release name or checksum")
        limit = "2.35"
    elif path.name != f"{package.NAME}-{digest[:16]}.tar.gz":
        raise ValueError("Preview archive name does not match digest")
    contents = {}
    with tarfile.open(path, mode="r:gz") as tar:
        for member in tar:
            prefix = f"{RELEASE if release else package.NAME}/"
            name = member.name.removeprefix(prefix)
            if (not member.name.startswith(prefix) or name not in NAMES or name in contents
                    or member.type != tarfile.REGTYPE or member.linkname or member.pax_headers
                    or member.uid or member.gid or member.mtime or member.uname or member.gname):
                raise ValueError(f"Unexpected preview entry {member.name!r}")
            executable = name in {"play", "bin/hp1"}
            max_bytes = (96 if name == "bin/hp1" else 5) * 1024 * 1024
            if member.mode != (0o755 if executable else 0o644) or not 0 < member.size <= max_bytes:
                raise ValueError(f"Unexpected mode or length for {name}")
            contents[name] = tar.extractfile(member).read()
    if contents.keys() != NAMES:
        raise ValueError(f"Incomplete preview {sorted(NAMES - contents.keys())}")
    binary = contents["bin/hp1"]
    if binary[:6] != b"\x7fELF\x02\x01" or binary[18:20] != b"\x3e\x00":
        raise ValueError("Unexpected player format")
    if os.fsencode(ROOT) + b"/" in binary or b".debug_info\0" in binary:
        raise ValueError("Player contains local build paths or debug sections")
    if contents != package.payload(binary, release=release):
        raise ValueError("Unexpected source file, launcher, documentation or checksum")
    artifacts = Path(os.environ["HP2_ARTIFACT_DIR"])
    verify_versions()
    with tempfile.TemporaryDirectory(dir=artifacts) as temp:
        elf = Path(temp) / "hp1"
        elf.write_bytes(binary)
        version = package.glibc_version(elf, limit)
    rebuilt = artifacts / f"repacked-{os.getpid()}.tar.gz"
    package.archive(rebuilt, contents, release=release)
    if sha256(rebuilt.read_bytes()).hexdigest() != digest:
        raise ValueError("Byte-for-byte repack failed")
    rebuilt.unlink()
    (artifacts / ("release.txt" if release else "preview.txt")).write_text(
        f"{digest}  {path.name}\n{sha256(binary).hexdigest()}  bin/hp1\n"
        f"{len(contents)} files, byte-identical repack, highest numeric symbol GLIBC_{version}\n", encoding="utf-8"
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("max_glibc", nargs="?")
    parser.add_argument("--release", action="store_true")
    args = parser.parse_args()
    verify(args.archive, args.max_glibc or None, release=args.release)
