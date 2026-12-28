"""Verify the US disc copy against an independently prepared HP1 tree."""

import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

TOOL = Path(__file__).resolve().parents[1] / "Build/prepare_hp1_data.py"
RUNTIME = (".u", ".unr", ".utx", ".umx", ".uax", ".int", ".ini")
MANIFEST = "hp1-data-manifest.json"


def invoke(target, *args, reject=None):
    result = subprocess.run([sys.executable, "-B", TOOL, "--root", target, *args],
                            capture_output=True, text=True, timeout=120)
    if reject is None:
        if result.returncode:
            raise RuntimeError(result.stderr)
        print(result.stdout.strip(), flush=True)
    elif result.returncode != 1 or reject not in result.stderr:
        raise RuntimeError(f"Expected rejection for {reject!r}: {result.stderr}")


def verify(disc, reference):
    expected = {row["path"]: row for row in json.loads((reference / MANIFEST).read_bytes())["files"]
                if Path(row["path"]).suffix.lower() in RUNTIME}
    if len(expected) != 269 or sum(row["file_version"] is not None for row in expected.values()) != 242:
        raise ValueError("Expected 242 packages and 27 runtime text files")
    with tempfile.TemporaryDirectory(dir=os.environ["HP2_ARTIFACT_DIR"]) as temp:
        work = Path(temp)
        tree = work / "English data"
        invoke(tree, "--from-disc", disc)
        invoke(tree, "--check")
        rows = json.loads((tree / MANIFEST).read_bytes())["files"]
        files = {f.relative_to(tree).as_posix() for f in tree.rglob("*") if f.is_file()}
        if (len(rows) != 269 or {row["path"]: row for row in rows} != expected
                or files != set(expected) | {MANIFEST} or not (tree / "Help").is_dir()):
            raise ValueError("Staged runtime differs from the reference")
        for name, row in expected.items():
            file = tree / name
            if file.is_symlink() or hashlib.sha256(file.read_bytes()).hexdigest() != row["sha256"]:
                raise ValueError(f"Unexpected staged file {name}")
        invoke(tree, "--from-disc", disc, reject="already exists")
        invoke(tree, "--check")

        # Keep all negative cases on the private copy, including the bad template.
        other = work / "rejected"
        invoke(other, "--from-disc", tree, reject="System/0")
        invoke(tree / "nested", "--from-disc", tree, reject="outside the source")
        template = tree / "System/0/Default.ini"
        template.parent.mkdir()
        template.symlink_to(tree / "System/Default.ini")
        invoke(other, "--from-disc", tree, reject="regular disc file")
        template.unlink()
        template.write_bytes(b"wrong language template")
        invoke(other, "--from-disc", tree, reject="US English retail edition")
        if list(work.iterdir()) != [tree] or (tree / "nested").exists():
            raise ValueError("Failed copy left a partial installation")
        print("Matched 269 files and rejected existing, incomplete, nested, linked and altered inputs")


if __name__ == "__main__":
    verify(*map(Path, sys.argv[1:]))
