"""Inspect a US HP1 save pair and optionally copy it to a new Linux profile.

For trusted local saves only. This checks the package and level identity,
not the safety or compatibility of every serialized object. Never repairs,
renumbers or changes a source slot. It does not write to an existing profile.
"""

import argparse
import hashlib
import os
from pathlib import Path
import stat
import sys
import tempfile

from package79_reference import Cursor, PackageReader
from prepare_hp1_data import ManifestError, check_tree, load_manifest


def read_member(folder: Path, name: str, limit: int) -> bytes:
    matches = [p for p in folder.iterdir() if p.name.casefold() == name.casefold()]
    if len(matches) != 1:
        raise ValueError(f"Expected exactly one {name}, found {len(matches)}")
    path = matches[0]
    if not stat.S_ISREG(path.lstat().st_mode):
        raise ValueError(f"Expected a regular file for {name}")
    fd = os.open(path, os.O_RDONLY | os.O_NONBLOCK | os.O_NOFOLLOW)
    with os.fdopen(fd, "rb") as stream:
        info = os.fstat(fd)
        if not stat.S_ISREG(info.st_mode) or not 0 < info.st_size <= limit:
            raise ValueError(f"Unexpected type or size for {name}")
        data = stream.read(limit + 1)
        if len(data) != info.st_size:
            raise ValueError(f"Size changed while reading {name}")
        return data


def installed_maps(root: Path) -> set[str]:
    manifest = load_manifest(root)
    check_tree(root, manifest)
    return {Path(row["path"]).stem.casefold() for row in manifest["files"]
            if row["path"].lower().startswith("maps/") and row["path"].lower().endswith(".unr")}


def read_slot(folder: Path, slot: int, maps: set[str]) -> tuple[str, dict[str, bytes]]:
    if slot not in range(6):
        raise ValueError("Use a menu slot from 0 through 5")
    if folder.is_symlink() or not folder.is_dir():
        raise ValueError("Choose a regular Save directory")
    world, info = f"Save{slot}.usa", f"GameSaveInfo{slot}"
    metadata = read_member(folder, info, 4096)
    # Four signed integers and the map FString. Keep every byte of the original.
    menu = Cursor(metadata, info, 16, "slot map")
    map_name, _, _ = menu.name_string()
    if menu.pos != len(metadata) or map_name.casefold() not in maps:
        raise ValueError(f"{info} does not name an installed HP1 map or has trailing bytes")

    data = read_member(folder, world, 64 * 1024 * 1024)
    package = PackageReader(world, data).read()
    summary = package["summary"]
    imports = {row["object_path"].casefold() for row in package["imports"]}
    levels = [row for row in package["exports"] if row["class_path"].casefold() == "engine.level"]
    if ((summary["version"], summary["licensee"]) != (76, 0)
            or not {"harrypotter", "hpbase"} <= imports or "hgame" in imports
            or len(levels) != 1 or levels[0]["object_path"].casefold() != f"save{slot}.mylevel"):
        raise ValueError(f"{world} is not a US HP1 v76 world with one MyLevel")

    # The campaign's local Level URL starts with protocol "unreal" and
    # an empty host. Check the following map in the Level payload only.
    serial = levels[0]["serial"]
    if not serial:
        raise ValueError(f"{world} has an empty level")
    payload = data[serial["offset"]:serial["end"]]
    prefix = b"\x07unreal\x00\x00"
    lower = payload.lower()
    if lower.count(prefix) != 1:
        raise ValueError(f"{world} lacks a unique local HP1 level URL")
    url = Cursor(payload, world, lower.index(prefix) + len(prefix), "level URL map")
    target, _, _ = url.name_string()
    if target.casefold().removesuffix(".unr") != map_name.casefold():
        raise ValueError(f"{world} and {info} name different maps")
    return map_name, {world: data, info: metadata}


def copy_slot(folder: Path, slot: int, maps: set[str], home: Path | None) -> str:
    level, pair = read_slot(folder, slot, maps)
    if home is not None:
        if not home.is_absolute() or home.resolve().is_relative_to(folder.resolve()):
            raise ValueError("Choose a new absolute data home outside the source directory")
        # Exclusive creation keeps user profiles and previous attempts untouched.
        home.mkdir(mode=0o700)
        with tempfile.TemporaryDirectory(dir=home) as temp:
            save = Path(temp) / "harry-potter-1/User/Save"
            save.mkdir(parents=True)
            for name, data in pair.items():
                with (save / name).open("xb") as stream:
                    stream.write(data)
            if read_slot(save, slot, maps) != (level, pair) or read_slot(folder, slot, maps) != (level, pair):
                raise ValueError("Slot changed during import")
            (Path(temp) / "harry-potter-1").rename(home / "harry-potter-1")
    for name, data in pair.items():
        print(f"{hashlib.sha256(data).hexdigest()}  {name}")
    return level


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, required=True, help="Directory containing both original files")
    parser.add_argument("--slot", type=int, choices=range(6), required=True, help="File number, starting at zero")
    parser.add_argument("--data-root", type=Path, required=True, help="Verified HP1 Unreal directory")
    parser.add_argument("--new-data-home", type=Path, help="Copy to a new, absolute XDG_DATA_HOME. Omit to inspect.")
    args = parser.parse_args()
    try:
        if args.new_data_home and args.new_data_home.resolve().is_relative_to(args.data_root.resolve()):
            raise ValueError("Choose a new data home outside the installed game files")
        level = copy_slot(args.source, args.slot, installed_maps(args.data_root), args.new_data_home)
    except (OSError, ValueError, ManifestError, RecursionError) as exc:
        print(f"Cannot import slot {args.slot}: {exc}", file=sys.stderr)
        return 1
    print(f"Slot {args.slot}, {level}.", "Copied to a new profile." if args.new_data_home
          else "Structure checked. No files copied.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
