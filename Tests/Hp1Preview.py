"""Check an HP1 preview archive without installing or running its contents."""

from hashlib import sha256
import os
from pathlib import Path
import sys
import tarfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "Build"))
import package_hp1 as package

# Keep this independent of the writer so adding an entry requires review.
NAMES = {
    "bin/hp1", "play", "LICENSE", "README.txt", "SHA256SUMS",
    "licenses/NOTICE.md", "licenses/RUNTIME-LICENSES.txt",
    "licenses/sadie_h14_LICENSE.txt", "licenses/sadie_h14_provenance.txt",
    "licenses/gilrs.txt", "licenses/hrtf.txt", "licenses/controllers.txt",
    "licenses/Liberation.txt", "licenses/NotoSansCJK.txt", "licenses/vgmstream.txt",
    "tools/prepare_hp1_data.py",
}


def verify(path: Path) -> None:
    if path.is_symlink() or not path.is_file() or path.stat().st_size > 128 * 1024 * 1024:
        raise ValueError("Expected a regular local archive under 128 MiB")
    digest = sha256(path.read_bytes()).hexdigest()
    if path.name != f"{package.NAME}-{digest[:16]}.tar.gz":
        raise ValueError("Preview archive name does not match digest")
    contents = {}
    with tarfile.open(path, mode="r:gz") as tar:
        for member in tar:
            prefix = f"{package.NAME}/"
            name = member.name.removeprefix(prefix)
            if (not member.name.startswith(prefix) or name not in NAMES or name in contents
                    or member.type != tarfile.REGTYPE or member.linkname or member.pax_headers
                    or member.uid or member.gid or member.mtime or member.uname or member.gname):
                raise ValueError(f"Unexpected preview entry {member.name!r}")
            executable = name in {"play", "bin/hp1"}
            limit = (96 if name == "bin/hp1" else 5) * 1024 * 1024
            if member.mode != (0o755 if executable else 0o644) or not 0 < member.size <= limit:
                raise ValueError(f"Unexpected mode or length for {name}")
            contents[name] = tar.extractfile(member).read()
    if contents.keys() != NAMES:
        raise ValueError(f"Incomplete preview {sorted(NAMES - contents.keys())}")
    binary = contents["bin/hp1"]
    if binary[:6] != b"\x7fELF\x02\x01" or binary[18:20] != b"\x3e\x00":
        raise ValueError("Unexpected player format")
    if os.fsencode(ROOT) + b"/" in binary or b".debug_info\0" in binary:
        raise ValueError("Player contains local build paths or debug sections")
    if contents != package.payload(binary):
        raise ValueError("Unexpected source file, launcher, documentation or checksum")
    artifacts = Path(os.environ["HP2_ARTIFACT_DIR"])
    rebuilt = artifacts / f"repacked-{os.getpid()}.tar.gz"
    package.archive(rebuilt, contents)
    if sha256(rebuilt.read_bytes()).hexdigest() != digest:
        raise ValueError("Byte-for-byte repack failed")
    rebuilt.unlink()
    (artifacts / "preview.txt").write_text(
        f"{digest}  {path.name}\n{sha256(binary).hexdigest()}  bin/hp1\n"
        f"{len(contents)} files, byte-identical repack\n", encoding="utf-8"
    )


if __name__ == "__main__":
    verify(Path(sys.argv[1]))
