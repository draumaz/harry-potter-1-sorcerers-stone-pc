"""Exercise the optional HP1 importer with a trusted local slot, in isolation."""

import os
from pathlib import Path
import re
import struct
import subprocess
import sys
import tempfile

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "Build"))
import import_hp1_save as importer


def main(binary: Path, root: Path, source: Path | None = None, slot: int = 5) -> None:
    work = Path(tempfile.mkdtemp(dir=os.environ["HP2_ARTIFACT_DIR"], prefix="slot-"))
    maps = importer.installed_maps(root)
    if source is None:
        from Hp1Menu import opening_save

        # Exercise the last menu slot with real, unmodified files from a new game.
        _, files = opening_save(binary, root, slot=slot)
        source = work / "original"
        source.mkdir()
        for name, data in files.items():
            (source / name).write_bytes(data)
    level, before = importer.read_slot(source, slot, maps)
    world, info = f"Save{slot}.usa", f"GameSaveInfo{slot}"
    legacy = work / "Windows Save"
    legacy.mkdir()
    for name, data in before.items():
        (legacy / name.swapcase()).write_bytes(data)
    (legacy / "unrelated.ini").write_bytes(b"unrelated")
    home = work / "Trial profile"
    tool = Path(importer.__file__)

    def invoke(folder, *args, success=True):
        proc = subprocess.run([sys.executable, "-B", tool, "--data-root", root, "--source", folder,
                               "--slot", str(slot), *args], capture_output=True, text=True, timeout=120)
        if proc.returncode != (0 if success else 1):
            raise RuntimeError(f"Unexpected import result in {work}: {proc.stdout} {proc.stderr}")
        return proc.stdout if success else proc.stderr

    if level not in invoke(legacy) or home.exists():
        raise RuntimeError("A dry run changed the destination or omitted the level")
    if level not in invoke(legacy, "--new-data-home", home):
        raise RuntimeError("The importer did not identify the source level")
    if "File exists" not in invoke(legacy, "--new-data-home", home, success=False):
        raise RuntimeError("The importer did not refuse an occupied home")
    saved = home / "harry-potter-1/User/Save"

    def verify_files():
        for folder in (legacy, saved, source):
            if importer.read_slot(folder, slot, maps) != (level, before):
                raise RuntimeError(f"Import or load changed the slot in {folder}")
        if {p.name for p in saved.iterdir()} != set(before):
            raise RuntimeError(f"Unexpected files in {saved}")

    verify_files()
    bad = work / "unusable"
    alternate = next(name for name in sorted(maps) if name != level.casefold() and len(name) < 60)
    wrong_map = before[info][:16] + bytes([len(alternate) + 1]) + alternate.encode("ascii") + b"\0"
    invalid = {
        "missing metadata": {world: before[world]},
        "missing world": {info: before[info]},
        "mixed case collision": {**before, world.upper(): before[world]},
        "truncated world": {**before, world: before[world][:80]},
        "wrong package": {**before, world: before[world][:4] + struct.pack("<I", 79) + before[world][8:]},
        "truncated metadata": {**before, info: before[info][:-1]},
        "trailing metadata": {**before, info: before[info] + b"\0"},
        "unrelated map": {**before, info: wrong_map},
        "linked world": {**before, world: None},
        "linked metadata": {**before, info: None},
    }
    for case, contents in invalid.items():
        folder = work / case
        folder.mkdir()
        for name, data in contents.items():
            if data is None:
                (folder / name).symlink_to(saved / name)
            else:
                (folder / name).write_bytes(data)
        try:
            importer.copy_slot(folder, slot, maps, bad)
        except ValueError:
            if bad.exists():
                raise RuntimeError(f"Invalid input created a profile for {case}")
        else:
            raise RuntimeError(f"Incorrectly imported {case}")

    # A normal load, with only the copied files visible in this data home.
    env = dict(os.environ, HOME=str(work / "Home"), XDG_DATA_HOME=str(home),
               HP2_CRASH_LOG_DIR=str(work / "Logs"), HP2_BACKGROUND="1")
    Path(env["HOME"]).mkdir()
    log = work / "load.log"
    with log.open("wb") as stream:
        proc = subprocess.run([binary, f"-LOAD={slot}", f"-datadir={root}", "-window",
                               "-nosound", "-testticks=12", "-log"], cwd=work, env=env,
                              stdout=stream, stderr=subprocess.STDOUT, timeout=120)
    text = log.read_text(encoding="utf-8", errors="replace")
    if (proc.returncode or not re.search(rf"^Possessed PlayerPawn: \S+ Save{slot}\.\S+", text, re.M | re.I)
            or "<HP1_SCRIPT_BACKEND> data-hp1 reference-interpreter" not in text
            or "WgpuDrv: frames presented=0 occluded=13 outdated=0 other_failure=0" not in text
            or re.search(r"History:|execUndefined|no Rust binding|unrecognized core native", text, re.I)):
        raise RuntimeError(f"Imported slot failed to load, see {log}")
    verify_files()
    print(f"Verified slot {slot} at {level}, refused overwrite and {len(invalid)} invalid inputs, "
          f"loaded in a new process and preserved both files in {work}")


def upgrade_ending(binary: Path, root: Path, previous: Path, receipt: Path) -> None:
    """Qualify an upgrade from a completed Linux campaign without extending its history."""
    import Hp1Chain as chain
    import Hp1Ending as ending
    import Hp1Resume as resume

    receipt = receipt.resolve(strict=True)
    folder = receipt.parent.parent
    if folder.name != "Artifacts" or folder.parent.name != "hp1_campaign_chain":
        raise ValueError("Expected an office receipt under hp1_campaign_chain/Artifacts")
    old = resume.identity(previous, root)
    new = resume.identity(binary, root)
    if old["manifest"] != new["manifest"] or old["player"] == new["player"]:
        raise ValueError("Use two distinct players with the same verified installation")
    stages = [stage[0] for stage in chain.ROUTE]
    last = chain.digest(receipt)
    history = chain.verify_history(folder, receipt, stages, old)
    maps = importer.installed_maps(root)
    levels = {importer.read_slot(history[stage], 0, maps)[0].casefold() for stage in stages}
    if len(stages) != 73 or len(levels) != 30:
        raise RuntimeError("Expected 73 complete save pairs covering 30 campaign maps")
    print("Verified previous campaign", old, "target", new, flush=True)

    work = Path(tempfile.mkdtemp(dir=os.environ["HP2_ARTIFACT_DIR"], prefix="upgrade-"))
    home = work / "Trial profile"
    source = history["mirror_book"]
    importer.copy_slot(source, 0, maps, home)
    saved = home / "harry-potter-1/User/Save"
    level, mirror = importer.read_slot(saved, 0, maps)
    if level.casefold() != "lev5_final" or mirror != importer.read_slot(source, 0, maps)[1]:
        raise RuntimeError("Imported Mirror slot differs from its verified source")
    office = ending.office_save(binary, root, mirror, uninterrupted=True)
    if office != importer.read_slot(history["office"], 0, maps)[1]:
        raise RuntimeError("Endgame save differs from the previous player")
    ending.credits(binary, root, office)
    if (importer.read_slot(saved, 0, maps)[1] != mirror
            or resume.identity(binary, root) != new or resume.identity(previous, root) != old
            or chain.digest(receipt) != last or chain.verify_history(folder, receipt, stages, old) != history):
        raise RuntimeError("An input changed during the upgrade test")
    print("Verified 73 previous slots, imported Mirror, identical office and both credits paths",
          resume.hashes(office))


if __name__ == "__main__":
    if len(sys.argv) == 6 and sys.argv[3] == "--upgrade":
        upgrade_ending(Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[4]), Path(sys.argv[5]))
    elif len(sys.argv) == 3:
        main(Path(sys.argv[1]), Path(sys.argv[2]))
    elif len(sys.argv) == 5:
        main(*map(Path, sys.argv[1:4]), int(sys.argv[4]))
    else:
        raise SystemExit("Expected player, data root and optionally a source and slot or --upgrade player receipt")
