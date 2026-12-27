"""Continue the menu campaign through the third Lev_Tut3 book and both platforms."""

import sys
from pathlib import Path

from Hp1Campaign import check_first_platform, check_grates, first_platform_inputs, grate_inputs
from Hp1Flipendo import from_menu
from Hp1SchoolBooks import school_books


def third_book(binary, root, files):
    # The menu save has a different encounter timeline from a direct map start.
    approach = ("hold Up 161\nidle 8\nhold Left 45\nidle 6\nhold Up 40\nidle 6\nhold Right 95\n"
                "idle 6\naxis MouseY -6\nidle 97\nhold LeftMouse 189\nidle 352\nhold Down 84\n"
                "idle 30\nhold Right 181\nidle 74\npress LeftMouse\nidle 366\nhold Left 48\nidle 12\n"
                "hold Up 500\nidle 202\nhold Left 34\nidle 15\nhold Up 37\nidle 18\nhold Right 41\n"
                "idle 18\nhold Up 153\nidle 25\nhold Right 43\nidle 20\nhold Up 70\nidle 40\n"
                "hold Left 43\nidle 25\nhold Up 103\nidle 764\n")
    offset = 2124
    steps = [234, 975, 1545, 2628, 3369, 4167, 4851, 5022, 5136, 7416, 7815, 7986,
             8043, 8677, 8720, 8784, 9170, 9525, 9600, 9987, 10430]
    targets = ["GridMover1", "spellTrigger20", "GridMover0", "GridMover0", "spellTrigger6",
               "WingardiumBlock13", *([None] * 43), "WingardiumBlock10", *([None] * 31)]
    work, saved, samples = from_menu(
        binary, root, files, grate_inputs() + approach, [2250, 2305, *(offset + t for t in steps)],
        [offset + t for t in (1545, 3369, 4167, 5022, 7416, 7986, 8043, 8720, 8784, 9600, 9987)],
        offset + 10440, targets, (0, 2, 85, -1),
        map_metadata=b"\x09LEV_TUT3\0", pawn="Harry save0.Harry1")
    for tick, actors in samples.items():
        step = tick - offset
        check_grates(work, step, actors, "save0")
        if ({"save0.savepoint8", "save0.Star1"} & actors.keys()
                or ("save0.Star3" in actors) != (step < 8784)
                or ("save0.savepoint9" in actors) != (step < 9987)):
            raise RuntimeError(f"Wrong star or book lifetime at {tick} in {work}")
        if step in (4167, 7416, 7986, 10430):
            state = {7986: "CutIdleing", 10430: "PlayerWalking"}.get(step, "wingspell")
            if actors["save0.Harry1"]["state"] != state:
                raise RuntimeError(f"Wrong levitation or recovery at {tick} in {work}")
    return saved


def across_courtyard(binary, root, files):
    # Follow the far corridor, levitate the second block, ride the next
    # platform and pull up onto the higher ledge before approaching the exit.
    crossing = ("idle 212\nhold Up 41\nidle 18\nhold Left 42\nidle 20\nhold Up 101\nidle 23\n"
                "hold Right 42\nidle 24\nhold Up 40\nidle 25\nhold Left 42\nidle 20\nhold Up 87\n"
                "idle 20\nhold Right 34\nidle 35\naxis MouseY -7\nidle 24\nhold LeftMouse 200\n"
                "idle 312\nhold Left 46\nidle 121\npress LeftMouse\nidle 350\nhold Left 16\nidle 26\n"
                "hold Up 130\nidle 368\nhold Up 81\nidle 927\nhold Up 362\nidle 1020\nhold Right 73\n"
                "idle 23\nhold Up 185\nidle 3620\n")
    offset = 2124
    keys = {}
    for start in (3053, 3529, 6112, 7116):
        keys[offset + start] = {"Ctrl"}
        keys[offset + start + 14] = set()
    first = [204, 1184, 1716, 1828, 1912, 3032, 3088, 3130, 3256, 3368, 3455,
             3564, 3592, 3620, 3800]
    second = [4610, 4840, 5100, 5390, 5530, 6108, 6148, 6260, 6520, 6790,
              6990, 7070, 7140, 7160, 7190, 7240, 7290, 7435, 8380, 8650, 8790]
    arrival = {8900: "CutMovingTo", 8970: "CutMovingTo", 9200: "PlayerWalking",
               12120: "PlayerWalking"}
    steps = [*first, *second, *arrival]
    targets = ["WingardiumBlock0", *([None] * 30), "WingardiumBlock5", *([None] * 21)]
    work, saved, samples = from_menu(
        binary, root, files, first_platform_inputs() + crossing,
        [2250, 2305, *(offset + t for t in steps)],
        [offset + t for t in (204, 1828, 3088, 3455, 3592, 4840, 5390, 6148, 6520, 7070,
                              7140, 7190, 7290, 7435, 8790, 8900, 9200, 12120)],
        offset + 12140, targets, (0, 0, 95, -1), map_metadata=b"\x0aLEV_TUT3B\0",
        pawn="Harry save0.Harry1", keys=keys, progress_frames=6)
    ride = []
    travel = []
    phases = {4610: "playeraiming", 4840: "wingspell", 5100: "wingspell", 5390: "CutIdleing",
              7160: "FallingMount", 7190: "MountFinish", 7240: "MountFinish",
              7435: "CutMovingTo", 8790: "CutIdleing"}
    for tick, actors in samples.items():
        step = tick - offset
        if step in arrival:
            if (any(name.startswith("save0.") for name in actors)
                    or actors["Lev_Tut3b.Harry0"]["state"] != arrival[step]):
                raise RuntimeError(f"Wrong player after courtyard exit at {tick} in {work}")
            angles = [actors[f"Lev_Tut3b.Mover{i}"]["rotation"][1] % 65536 for i in (32, 33)]
            if step < 9200:
                if not (0 < angles[0] < 16384 and angles[0] + angles[1] == 65536):
                    raise RuntimeError(f"Wrong entry door movement at {tick} in {work}")
            elif angles != [0, 0]:
                raise RuntimeError(f"Entry doors still open at {tick} in {work}")
            continue
        if step in first:
            check_first_platform(work, step, actors, "save0", ride)
            continue
        if step not in second:
            if {"save0.Star3", "save0.savepoint9"} & actors.keys():
                raise RuntimeError(f"Lost third book on reload at {tick} in {work}")
            continue
        player = actors["save0.Harry1"]
        x, y, z = (v / 1024 for v in player["location"])
        if player["state"] != phases.get(step, "PlayerWalking") or "save0.Star4" in actors:
            raise RuntimeError(f"Unexpected player state or star at {tick} in {work}")
        block = actors["save0.WingardiumBlock5"]["location"][2] / 1024
        height = {4610: 462, 4840: 542, 5100: 562}.get(step, 474)
        pad = actors["save0.Mover51"]["location"][2] / 1024
        if abs(block - height) > 1 or pad != (448 if step < 5390 else 424):
            raise RuntimeError(f"Incorrect second courtyard plate at {tick} in {work}")
        if step in (6148, 7140) and z < 525:
            raise RuntimeError(f"Missed second platform jump at {tick} in {work}")
        if 6260 <= step <= 7070:
            platform = actors["save0.LoopMover1"]
            px, py, pz = (v / 1024 for v in platform["location"])
            if (platform["state"] != "LoopMove" or abs(x - px) > 8
                    or abs(y - py) > 12 or abs(z - pz - 92) > 1):
                raise RuntimeError(f"Lost contact with second platform at {tick} in {work}")
            travel.append(px)
        if step >= 7290 and abs(z - 540) > 1:
            raise RuntimeError(f"Failed to climb the exit ledge at {tick} in {work}")
        if step in (8650, 8790):
            left, right = (actors[f"save0.Mover{i}"]["rotation"][1] % 65536 for i in (32, 33))
            if ((step == 8650 and (left or right))
                    or (step == 8790 and not (0 < left < 16384 and left + right == 65536))):
                raise RuntimeError(f"Exit doors failed to open at {tick} in {work}")
    for path, distance in ((ride, 330), (travel, 200)):
        if path[-1] - path[0] < distance or any(b <= a for a, b in zip(path, path[1:])):
            raise RuntimeError(f"Insufficient platform travel in {work}")
    return saved


def school_exit(binary, root):
    return across_courtyard(binary, root, third_book(binary, root, school_books(binary, root)))


if __name__ == "__main__":
    school_exit(*map(Path, sys.argv[1:]))
