"""Check the HP1 moving bookcase against the spell that triggered it."""

import argparse
import re
from pathlib import Path

from Hp1Campaign import checkpoints, compare_rates, select_first_slot
from Hp1Menu import run
from Hp1Potions import player_at, xyz
from Hp1Resume import identity, load_checkpoint
from Hp1Sneak import cloak_save


def approach():
    # Open the two locks, hit the plate behind the second door and
    # follow the patrol back to the shelf while the guard looks away.
    route = ("idle 28\nhold Right 49\nidle 26\nhold Up 61\nidle 46\nhold LeftMouse 61\n"
             "idle 189\nhold Up 188\nidle 41\nhold Left 44\nidle 24\nhold Up 166\nidle 42\n"
             "hold Left 43\nidle 23\nhold LeftMouse 61\nidle 213\nhold Up 78\nidle 42\n"
             "hold LeftMouse 61\nidle 576\nhold Left 85\nidle 314\nhold Up 74\nidle 33\n"
             "hold Right 42\nidle 28\nhold Up 182\nidle 57\nhold Left 42\nidle 24\n"
             "axis MouseY 5\nidle 23\nhold LeftMouse 62\n")
    return route


def upper_walk():
    # Jump onto the tilted case, collect the bean, climb two ledges
    # and unlock the ground-floor passage from the upper plate.
    route = ("idle 514\nhold Up 127\nidle 12\nhold Ctrl 7\nhold Up 94\nidle 145\nhold Left 65\n"
             "idle 23\nhold Up 33\npress Ctrl\nhold Up 57\nidle 95\nhold Right 22\nidle 27\n"
             "hold Up 28\npress Ctrl\nhold Up 76\nidle 55\nhold Up 18\npress Ctrl\nhold Up 67\n"
             "idle 200\nhold Right 4\nidle 23\nhold Up 31\npress Ctrl\nhold Up 68\nidle 125\n"
             "hold Up 33\npress Ctrl\nhold Up 52\nidle 182\nhold Down 37\nidle 27\nhold Left 43\n"
             "idle 24\nhold LeftMouse 64\nidle 385\n")
    return route


def check_shelf(work, step, actors):
    positions = {126: (2316, -1713, 172), 426: (2501, -1704, 172), 793: (2920, -1690, 172),
                 1244: (3110, -2217, 172), 1656: (2868, -2216, 172), 2033: (2868, -2216, 172),
                 2707: (2971, -2214, 172), 3161: (3104, -1624, 172), 3251: (3104, -1624, 172),
                 3845: (3348, -1620, 172), 3918: (3356, -1619, 231), 3954: (3439, -1617, 299),
                 4061: (3575, -1615, 365), 4397: (3370, -1814, 364), 4541: (3371, -1938, 311),
                 4877: (3371, -2245, 365), 5070: (3410, -2503, 353), 5184: (3410, -2547, 428),
                 5661: (3410, -2759, 428), 5808: (3410, -2759, 428), 5966: (3410, -2759, 428)}
    states = {426: "playeraiming", 1244: "playeraiming", 1656: "playeraiming",
              2033: "CutIdleing", 3251: "playeraiming", 4541: "MountFinish",
              5070: "MountFinish", 5661: "playeraiming", 5808: "CutIdleing", 5966: "CutIdleing"}
    player_at(work, step, actors, positions, states, pawn="InvisibleHarry0")
    if step == 793 and actors["save0.Mover12"]["rotation"][1] % 65536 != 14336:
        raise RuntimeError(f"First lock stayed shut in {work}")
    if step == 2033 and (actors["save0.Mover17"]["rotation"][1] % 65536 != 11264
                         or actors["save0.Mover24"]["rotation"][1] % 65536 != 16384
                         or xyz(actors["save0.Mover26"])[2] != 672
                         or actors["save0.SneakFilch2"]["state"] != "lookaround"):
        raise RuntimeError(f"Wrong upper passage or patrol in {work}")
    if step == 3251 and xyz(actors["save0.spellFlip1"]) != (3218, -1616, 212):
        raise RuntimeError(f"Wrong projectile path in {work}")
    shelf = actors["save0.Mover15"]
    if step <= 3251 and (xyz(shelf) != (3424, -1536, 128) or shelf["rotation"][0] != 0):
        raise RuntimeError(f"Bookcase moved before the hit at {step} in {work}")
    # The blocking regression stopped on the third step while the projectile
    # was still present. Check both sides of its removal and the full swing.
    pitch = {3264: 1466, 3267: 2933, 3271: 4888, 3278: 8311}
    if step in pitch and (shelf["rotation"][0] != pitch[step]
                          or ("save0.spellFlip1" in actors) != (step == 3264)):
        raise RuntimeError(f"Wrong bookcase motion at {step} in {work}")
    # Map-authored KeyPos[1] and KeyRot[1] translate the shelf by -16
    # on X and tilt it by 8800 units in 0.3 seconds.
    if step >= 3299 and (xyz(shelf) != (3408, -1536, 128) or shelf["rotation"][0] != 8800):
        raise RuntimeError(f"Bookcase stopped at pitch {shelf['rotation'][0]} at {step} in {work}")
    if step == 5966 and (actors["save0.Mover34"]["rotation"][1] % 65536 != 16384
                         or xyz(actors["save0.Mover29"])[1] != -2400
                         or xyz(actors["save0.Mover30"])[1] != -2144
                         or actors["save0.SneakFilch2"]["state"] != "lookaround"):
        raise RuntimeError(f"Wrong lower gate or patrol in {work}")


def bookshelf(binary, root, checkpoint, producer=None, *, timing=False):
    stage, files = load_checkpoint(producer or binary, root, checkpoint)
    if stage != "stacks":
        raise ValueError(f"Expected the second cloak book, got {stage}")
    print(f"Checking second book {checkpoint} with {identity(binary, root)}", flush=True)
    if timing:
        compare_rates(lambda rate: replay(binary, root, files, rate, aligned=True))
    else:
        replay(binary, root, files, 60, aligned=False)


def replay(binary, root, files, rate, *, aligned):
    offset = 2124
    steps = [126, 426, 793, 1244, 1656, 2033, 2707, 3161, 3251, 3264, 3267, 3271, 3278, 3299,
             3511, 3744, 3845, 3918, 3954, 4061, 4397, 4541, 4877, 5070, 5184, 5661, 5808, 5966]
    if aligned:
        # A 30 Hz draw covers two simulation steps. Check both neighboring
        # even steps around the odd samples without changing the input clock.
        steps = sorted({k + delta for k in steps for delta in ((-1, 1) if k % 2 else (0,))})
    ticks = [(offset + k) * rate // 60 for k in steps]
    script = select_first_slot() + approach() + upper_walk() + "idle 240\n"
    work, text = run(binary, root, "startup", script, (offset + 6120) * rate // 60, audio=True,
                     size=(640, 480), render_rate=rate, checkpoints=ticks, capture=ticks, slot_files=files,
                     progress_frames=1, timeout=1200)
    hits = re.findall(r"^The Target is (\S+)", text, re.M)
    if (hits != [f"save0.spellTrigger{n}" for n in (10, 8, 13, 12, 4)]
            or text.count("Browse: save0.usa") != 1 or "Saving game... filename:" in text
            or text.count("Possessed PlayerPawn: InvisibleHarry save0.InvisibleHarry0") != 1):
        raise RuntimeError(f"Unexpected bookcase replay in {work}")
    cloak_save(work)
    result = {}
    for step, point in zip(steps, checkpoints(work, ticks), strict=True):
        actors = {a["id"]: a for a in point["actors"]["value"]}
        check_shelf(work, step, actors)
        result[step] = {key: point[key] for key in ("actors", "animation", "audio", "camera")}
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("binary", type=Path)
    parser.add_argument("root", type=Path)
    parser.add_argument("checkpoint", type=Path)
    parser.add_argument("producer", type=Path, nargs="?")
    parser.add_argument("--timing", action="store_true")
    bookshelf(**vars(parser.parse_args()))
