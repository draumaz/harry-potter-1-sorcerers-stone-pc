"""The experimental player must reject absent, ambiguous and mixed data."""
import os
from pathlib import Path
import subprocess
import sys
import tempfile


def reject_slots(binary, valid_root):
    for flag, reason in (("-LOAD=1", b"HP1 save slot is missing or not a regular file"),
                         ("-LOAD=6", b"HP1 save slot must be in 0..=5 or 99"),
                         ("-LOAD=98", b"HP1 save slot must be in 0..=5 or 99"),
                         ("-LOAD=99", b"HP1 save slot is missing or not a regular file"),
                         ("-LOAD=100", b"HP1 save slot must be in 0..=5 or 99"),
                         ("-REPAIRSAVE=1", b"HP1 save repair is unsupported")):
        root = Path(tempfile.mkdtemp(prefix="slot-", dir=os.environ["HP2_ARTIFACT_DIR"]))
        env = dict(os.environ, HOME=str(root), XDG_DATA_HOME=str(root / "data"),
                   TMPDIR=str(root), HP2_BACKGROUND="1", HP2_CRASH_LOG_DIR=str(root / "Logs"))
        log = root / "slot.log"
        with log.open("wb") as stream:
            proc = subprocess.run([binary, f"-datadir={valid_root}", flag, "-window",
                                   "-nosound", "-testticks=3", "-log"],
                                  cwd=root, env=env, timeout=60,
                                  stdout=stream, stderr=subprocess.STDOUT)
        if proc.returncode <= 0 or b"hp1_game: " + reason not in log.read_bytes():
            raise RuntimeError(f"Expected explicit rejection of {flag}, see {log}")
        if any(p.suffix.lower() in {".usa", ".sav", ".bmp"} for p in root.rglob("*")):
            raise RuntimeError(f"Unexpected slot output under {root}")
        if sys.platform in ("linux", "darwin"):
            report, = (root / "Logs").glob("crash-*.log")
            header = report.read_bytes().splitlines()[:4]
            if (len(header) != 4 or header[0] != b"HP1 crash log"
                    or header[1] != b"kind: fatal error"
                    or not header[2].startswith(b"version: hp1 ")
                    or not header[3].startswith(b"process: hp1_game (pid ")):
                raise RuntimeError(f"Incorrect HP1 diagnostic header in {report}")


def main():
    if sys.argv[3:] == ["--slots"]:
        return reject_slots(*sys.argv[1:3])
    binary, valid_root = sys.argv[1:]
    with tempfile.TemporaryDirectory(dir=os.environ["HP2_ARTIFACT_DIR"]) as tmp:
        root = Path(tmp)
        for folder in ("System", "Maps", "Textures", "Sounds", "Music", "Help"):
            (root / folder).mkdir()
        (root / "System" / "Default.ini").touch()
        (root / "System" / "HGame.u").touch()
        env = dict(os.environ, HOME=tmp, XDG_DATA_HOME=tmp, HP2_CRASH_LOG_DIR=str(root / "Logs"))
        for args in ([], [f"-datadir={root}/absent"], [f"-datadir={root}"],
                     [f"-datadir={valid_root}", f"-datadir={root}"]):
            proc = subprocess.run([binary, *args], cwd=root, env=env, timeout=20,
                                  stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
            if proc.returncode <= 0 or b"Prepare the US retail data-hp1 root" not in proc.stdout:
                raise SystemExit(f"Expected admission rejection for {args}, got {proc.returncode}: {proc.stdout[-500:]}")
            if b"<HP1_SCRIPT_BACKEND>" in proc.stdout or list(root.rglob("User.ini")):
                raise SystemExit("Published configuration or created an owner before validation")


if __name__ == "__main__":
    main()
