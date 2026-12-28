"""Run just the next HP1 title-menu segment from a local verification checkpoint."""

import hashlib
import json
import os
import sys
import tempfile
from pathlib import Path

SLOT = ("Save0.usa", "GameSaveInfo0")


def identity(binary, root):
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "Build"))
    from prepare_hp1_data import MANIFEST_NAME, check_tree, hash_file, load_manifest

    check_tree(root, load_manifest(root))
    return {"profile": "data-hp1", "version": 1, "player": hash_file(binary)[1],
            "manifest": hash_file(root / MANIFEST_NAME)[1]}


def hashes(files):
    return {name: hashlib.sha256(files[name]).hexdigest() for name in SLOT}


def save_checkpoint(binary, root, stage, files, *, source=None):
    # Only called after the normal route's gameplay and save assertions pass.
    data = identity(binary, root)
    data.update(stage=stage, files=hashes(files), source=source)
    folder = Path(tempfile.mkdtemp(prefix="checkpoint-", dir=os.environ["HP2_ARTIFACT_DIR"]))
    for name in SLOT:
        (folder / name).write_bytes(files[name])
    path = folder / "checkpoint.json"
    path.write_text(json.dumps(data, sort_keys=True, indent=2) + "\n", encoding="utf-8")
    print(f"HP1 checkpoint after {stage} in {path}", flush=True)
    return path


def load_checkpoint(binary, root, path):
    data = json.loads(path.read_bytes())
    for key, expected in identity(binary, root).items():
        if data.get(key) != expected:
            raise RuntimeError(f"Wrong HP1 checkpoint {key} in {path}")
    files = {name: (path.parent / name).read_bytes() for name in SLOT}
    if hashes(files) != data.get("files"):
        raise RuntimeError(f"Changed HP1 checkpoint files in {path.parent}")
    return data["stage"], files


def resume(binary, root, path):
    from Hp1Sneak import caught, first_book

    stage, files = load_checkpoint(binary, root, path)
    print(f"HP1 segment after {stage} from {path}", flush=True)
    if stage == "second_match":
        output = first_book(binary, root, caught(binary, root, files))
        end = "sneak"
    elif stage == "sneak":
        from Hp1Stacks import second_book

        output = second_book(binary, root, files)
        end = "stacks"
    elif stage == "stacks":
        from Hp1Library import third_book

        output = third_book(binary, root, files)
        end = "library"
    elif stage == "library":
        from Hp1Tower import tower

        output = tower(binary, root, files)
        end = "tower"
    elif stage == "tower":
        from Hp1Return import fourth_book

        output = fourth_book(binary, root, files)
        end = "return_book"
    elif stage == "return_book":
        from Hp1Mirror import fifth_book

        output = fifth_book(binary, root, files)
        end = "mirror"
    elif stage == "mirror":
        from Hp1Vault import cloak_exit

        output = cloak_exit(binary, root, files)
        end = "fluffy"
    elif stage == "fluffy":
        from Hp1Fluffy import fluffy_book

        output = fluffy_book(binary, root, files)
        end = "fluffy_book"
    elif stage == "fluffy_book":
        from Hp1Fluffy import fluffy_fight

        output = fluffy_fight(binary, root, files)
        end = "snare"
    elif stage == "snare":
        from Hp1Snare import snare

        output = snare(binary, root, files)
        end = "flykeys"
    elif stage == "flykeys":
        from Hp1FlyKeys import flykeys

        output = flykeys(binary, root, files)
        end = "chess"
    elif stage == "chess":
        from Hp1Chess import chess_book

        output = chess_book(binary, root, files)
        end = "chess_book"
    elif stage == "chess_book":
        from Hp1Chess import chess

        output = chess(binary, root, files)
        end = "final"
    elif stage == "final":
        from Hp1Final import potion_book

        output = potion_book(binary, root, files)
        end = "potion_book"
    elif stage == "potion_book":
        from Hp1Final import potion_puzzle

        output = potion_puzzle(binary, root, files)
        end = "quirrell_book"
    elif stage == "quirrell_book":
        from Hp1Final import block_chamber

        output = block_chamber(binary, root, files)
        end = "mirror_book"
    elif stage == "mirror_book":
        from Hp1Ending import office_save

        output = office_save(binary, root, files)
        end = "office"
    elif stage == "office":
        from Hp1Ending import credits

        # The credits return to the title. They do not create a new slot.
        return credits(binary, root, files)
    else:
        raise ValueError(f"No HP1 segment registered after {stage}")
    save_checkpoint(binary, root, end, output, source=hashlib.sha256(path.read_bytes()).hexdigest())


if __name__ == "__main__":
    resume(*map(Path, sys.argv[1:]))
