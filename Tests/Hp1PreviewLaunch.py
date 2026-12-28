"""Start the trusted local preview with no map, fixture, INI or slot override."""

import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tarfile
import tempfile

import Hp1Preview
from Hp1DiscStage import MANIFEST, RUNTIME


def install(launcher, work, env, disc, reference):
    def invoke(args, status, message):
        proc = subprocess.run([launcher, *args], cwd=work, env=env,
                              capture_output=True, text=True, timeout=120)
        if proc.returncode != status or message not in proc.stdout + proc.stderr:
            raise RuntimeError(f"Unexpected {args} result in {work}: {proc.stdout} {proc.stderr}")

    target = Path(env["XDG_DATA_HOME"]) / "harry-potter-1"
    world = target / "Unreal"
    invoke(["--check-data"], 1, "missing manifest")
    if target.exists():
        raise RuntimeError("Checking a missing installation created a profile")
    invoke(["--install-data", disc], 0, "269 verified US English files")
    if list(target.iterdir()) != [world]:
        raise RuntimeError("Installing retail data touched the user profile")
    expected = [row for row in json.loads((reference / MANIFEST).read_bytes())["files"]
                if Path(row["path"]).suffix.lower() in RUNTIME]
    if len(expected) != 269 or json.loads((world / MANIFEST).read_bytes())["files"] != expected:
        raise RuntimeError(f"Unexpected installed files in {world}")
    invoke(["--install-data", disc], 1, "already exists")
    invoke(["--check-data"], 0, "269 files verified")


def main(archive: Path, binary: Path, data: Path, disc: Path | None = None) -> None:
    Hp1Preview.verify(archive)
    launcher = binary.parent.parent / "play"
    if launcher.is_symlink() or launcher.read_bytes() != Hp1Preview.package.LAUNCH:
        raise ValueError("Unexpected preview launcher")
    if binary != launcher.parent / "bin/hp1" or binary.is_symlink():
        raise ValueError("Expected the packaged bin/hp1")
    tool = launcher.parent / "tools/prepare_hp1_data.py"
    if (tool.resolve(strict=True) != tool
            or tool.read_bytes() != (Hp1Preview.ROOT / "Build/prepare_hp1_data.py").read_bytes()):
        raise ValueError("Unexpected bundled data preparation tool")
    with tarfile.open(archive, mode="r:gz") as tar:
        if tar.extractfile(f"{Hp1Preview.package.NAME}/bin/hp1").read() != binary.read_bytes():
            raise ValueError("The archive and the extracted player differ")
    work = Path(tempfile.mkdtemp(prefix="local preview ", dir=os.environ["HP2_ARTIFACT_DIR"]))
    home = work / "Home"
    home.mkdir()
    link = work / "US retail data"
    link.symlink_to(data, target_is_directory=True)
    env = dict(os.environ, HOME=str(home), XDG_DATA_HOME=str(home / ".local/share"),
               HP2_ARTIFACT_DIR=str(work), HP2_CRASH_LOG_DIR=str(work / "Logs"), HP2_BACKGROUND="1")
    for args, status in ((["--help"], 0), ([], 2), (["missing folder"], 2),
                         (["--install-data"], 2), (["--check-data", "extra"], 2)):
        result = subprocess.run([launcher, *args], cwd=work, env=env, capture_output=True, timeout=20)
        if (result.returncode != status or any(home.iterdir())
                or (status == 0 and result.stdout != Hp1Preview.package.README)
                or (status == 2 and b"./play --help" not in result.stderr)):
            raise RuntimeError(f"Unexpected launcher guidance for {args} in {work}")
    roots = [link]
    if disc is not None:
        env["XDG_DATA_HOME"] = str(home / "Local data")
        launcher_link = work / "play hp1"
        launcher_link.symlink_to(launcher)
        launcher = launcher_link
        install(launcher, work, env, disc, data)
        roots = []
    log = work / "launch.log"
    with log.open("wb") as stream:
        result = subprocess.run([launcher, *roots, "-window", "-nosound", "-testticks=180", "-log"],
                                cwd=work, env=env, stdout=stream, stderr=subprocess.STDOUT, timeout=120)
    text = log.read_text(encoding="utf-8", errors="replace")
    if result.returncode or re.search(r"History:|execUndefined|no Rust binding|unrecognized core native", text, re.I):
        raise RuntimeError(f"Preview launch failed in {log}")
    if ("<HP1_SCRIPT_BACKEND> data-hp1 reference-interpreter" not in text
            or not re.search(r"^LoadMap: startup\.unr\b", text, re.I | re.M)
            or "WgpuDrv: frames presented=0 occluded=180 outdated=0 other_failure=0" not in text):
        raise RuntimeError(f"Expected 180 HP1 startup frames in {log}")
    user = Path(env["XDG_DATA_HOME"]) / "harry-potter-1/User"
    if not (user / "Save").is_dir() or any(not (user / name).is_file() for name in ("HP.ini", "User.ini")):
        raise RuntimeError(f"Missing first-run configuration in {user}")
    if disc is not None:
        # The player must keep writable files out of the installed tree.
        subprocess.run([launcher, "--check-data"], cwd=work, env=env, check=True, timeout=120)


if __name__ == "__main__":
    main(*map(Path, sys.argv[1:]))
