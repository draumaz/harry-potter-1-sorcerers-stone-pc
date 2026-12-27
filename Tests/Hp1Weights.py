"""Carry all four weights past the patrols in the second HP1 cloak map."""

import argparse
import re
from pathlib import Path

from Hp1Campaign import checkpoints, select_first_slot
from Hp1Menu import run
from Hp1Potions import player_at, xyz
from Hp1Resume import identity, load_checkpoint
from Hp1Sneak import cloak_save


def weight_route(*, crossing=610):
    # Open the lock and climb the railing toward the second switch.
    stairs = ("hold Right 86\nidle 24\nhold Up 133\nidle 26\nhold Right 43\nidle 26\n"
              "hold Up 265\nidle 82\nhold Right 42\nidle 25\nhold LeftMouse 62\nidle 263\n"
              "hold Up 171\nidle 380\nhold Left 43\nidle 25\nhold Up 143\nidle 103\n"
              "hold Left 43\nidle 24\nhold Up 89\nidle 231\nhold Up 32\nidle 26\nhold Right 43\n"
              "idle 26\nhold Up 35\nidle 27\nhold Right 43\nidle 23\nhold Up 86\nidle 128\n"
              "hold Down 42\nidle 25\nhold Right 43\nidle 25\nhold Up 95\nidle 197\n"
              "hold Right 43\nidle 25\nhold Up 92\nidle 27\nhold Left 43\nidle 23\n"
              "hold LeftMouse 62\nidle 278\nhold Up 134\nidle 1375\n")
    # Drop into the hall once the scene finishes.
    balcony = ("hold Up 83\nidle 434\nhold Left 21\nidle 26\nhold Up 148\nidle 293\n")
    # Follow the guard to the first weight, then carry it to its plate.
    west = ("hold Left 33\nidle 23\nhold Up 75\nidle 25\nhold Right 33\nidle 25\nhold Up 67\n"
            "idle 104\nhold Left 22\nidle 26\nhold Up 86\nidle 36\nhold LeftMouse 207\nidle 180\n"
            "hold Up 158\nidle 33\nhold LeftMouse 1\nidle 1788\n")
    # Pass the column and place the second block.
    north = ("hold Right 85\nidle 29\nhold Up 138\nidle 172\nhold Right 43\nidle 26\nhold Up 51\n"
             "idle 24\nhold Left 43\nidle 26\nhold Up 96\nidle 117\nhold Up 233\nidle 24\n"
             "hold Left 19\nidle 26\nhold Up 89\nidle 102\nhold Right 21\nidle 25\nhold Up 61\n"
             "idle 35\nhold LeftMouse 201\nidle 189\nhold Up 163\nidle 47\nhold LeftMouse 1\n"
             "idle 1144\n")
    # Wait for the cat to turn before crossing to the far block.
    east = ("hold Right 84\nidle 23\nhold Up 124\nidle 23\nhold Right 42\nidle 23\nhold Up 44\n"
            "idle 23\nhold Left 43\nidle 23\nhold Up 110\nidle 26\nhold Right 43\nidle 23\n"
            f"hold Up 138\nidle {crossing}\nhold Up 114\nidle 23\nhold Right 43\nidle 24\nhold Up 111\n"
            "idle 25\nhold Right 43\nidle 26\nhold Up 59\nidle 26\nhold Left 43\nidle 25\n"
            "hold Up 117\nidle 101\nhold LeftMouse 206\nidle 179\nhold Up 159\nidle 38\n"
            f"hold LeftMouse 1\nidle {2744 - crossing}\n")
    # Go around the center wall and lower the fourth plate.
    south = ("hold Right 86\nidle 24\nhold Up 116\nidle 26\nhold Right 43\nidle 23\nhold Up 45\n"
             "idle 25\nhold Left 43\nidle 24\nhold Up 326\nidle 108\nhold Left 43\nidle 26\n"
             "hold Up 52\nidle 24\nhold Right 43\nidle 24\nhold Up 113\nidle 39\n"
             "hold LeftMouse 210\nidle 187\nhold Up 158\nidle 42\nhold LeftMouse 1\nidle 1160\n")
    # Return to the central passage. Wait for the patrol to leave.
    exit_hall = ("hold Right 86\nidle 24\nhold Up 128\nidle 26\nhold Left 43\nidle 25\n"
                 "hold Up 55\nidle 24\nhold Right 43\nidle 24\nhold Up 122\nidle 1577\n")
    return stairs + balcony + west + north + east + south + exit_hall


def weight_targets():
    # Releasing each block generates a series of explicit empty targets.
    hits = ["save0.spellTrigger3", "save0.spellTrigger12"]
    for block, empty in ((0, 18), (3, 19), (2, 18), (1, 19)):
        hits.append(f"save0.WingardiumBlock{block}")
        hits.extend(["None"] * empty)
    return hits


def check_plates(work, step, actors, *, crossing=610):
    settled = {126: (0, 1040, 1040), 8588: (1, 1120, 1040), 12154: (2, 1120, 1120),
               16120 + crossing: (3, 1120, 1216), 20087: (4, 1216, 1216), 22848: (4, 1216, 1216)}
    if step in settled:
        count, south, north = settled[step]
        lifts = tuple(xyz(actors[f"save0.ElevatorMover{i}"])[2] for i in (0, 1))
        if lifts != (south, north):
            raise RuntimeError(f"Wrong counterweights {lifts} at {step} in {work}")
        start = ((4992, -5792, 1024), (4992, -3681, 1024), (5760, -3681, 1024), (5760, -5792, 1024))
        end = ((4991, -5953, 1025), (4991, -3521, 1026), (5761, -3521, 1026), (5760, -5953, 1026))
        for i, (block, plate) in enumerate(((0, 3), (3, 7), (2, 6), (1, 5))):
            position = xyz(actors[f"save0.WingardiumBlock{block}"])
            height = xyz(actors[f"save0.Mover{plate}"])[2]
            if position != (end[i] if i < count else start[i]) or height != (976 if i < count else 1008):
                raise RuntimeError(f"Wrong block {block} or plate {plate} at {step} in {work}")
    if step in (126, 20087, 21532, 22848):
        doors = tuple(actors[f"save0.GradualMover{i}"]["rotation"][1] % 65536 for i in (0, 2))
        if doors != ((0, 0) if step < 21532 else (16384, 49152)):
            raise RuntimeError(f"Wrong exit doors {doors} at {step} in {work}")
    if step == 22848:
        cat = actors["save0.SneakNorris3"]
        if (xyz(cat) != (6129, -4737, 1015) or cat["state"] != "Idle"
                or actors["save0.SneakFilch3"]["state"] != "Dormant"
                or actors["save0.FlipendoVaseGreen1"]["state"] != "waitforspell"):
            raise RuntimeError(f"Unexpected guard or vase before the exit in {work}")


def vase_route():
    return ("hold Up 65\nidle 26\nhold Right 43\nidle 27\nhold Up 78\nidle 26\nhold Left 43\n"
            "idle 25\naxis MouseY 1\nidle 24\nhold LeftMouse 62\nidle 361\n")


def check_vase(work, step, actors):
    if step == 23271:
        if ("save0.FlipendoVaseGreen1" not in actors
                or actors["save0.SneakNorris3"]["state"] != "Idle"):
            raise RuntimeError(f"Vase or guard moved before the hit in {work}")
    if step in (23355, 23630):
        if "save0.FlipendoVaseGreen1" in actors:
            raise RuntimeError(f"Table blocked the spell at {step} in {work}")
        cat = actors["save0.SneakNorris3"]
        if cat["state"] != ("RuningToStation" if step == 23355 else "lookaround"):
            raise RuntimeError(f"Wrong guard response at {step} in {work}")
        if step == 23630 and (xyz(actors["save0.InvisibleHarry0"]) != (5700, -4943, 1036)
                              or abs(xyz(cat)[0] - 5695) > 5):
            raise RuntimeError(f"Wrong position after the distraction in {work}")


def weights(binary, root, checkpoint, producer=None, *, vase=False):
    stage, files = load_checkpoint(producer or binary, root, checkpoint)
    if stage != "mirror":
        raise ValueError(f"Expected the fifth cloak book, got {stage}")
    print(f"Checking fifth book {checkpoint} with {identity(binary, root)}", flush=True)
    offset = 2124
    positions = {126: (3891, -3831, 1132), 435: (3491, -3840, 1132), 797: (3494, -4681, 1132),
                 1010: (3494, -4706, 1132), 1445: (4020, -4716, 1132), 2038: (4045, -4919, 1154),
                 2695: (3836, -4973, 1321), 3237: (4079, -5024, 1389), 3753: (4074, -4735, 1389),
                 4031: (4074, -4735, 1389), 4427: (4568, -4719, 1388), 5541: (4568, -4719, 1388),
                 6059: (4605, -4719, 1452), 6549: (4935, -5040, 1036), 6938: (4989, -5395, 1036),
                 7318: (4987, -5663, 1036), 7498: (4987, -5663, 1036), 7692: (4987, -5663, 1036),
                 7953: (4987, -5663, 1036), 8588: (4987, -5663, 1036), 9480: (4987, -5663, 1036),
                 9906: (4983, -5222, 1036), 10570: (4829, -4196, 1036), 10879: (5021, -4030, 1036),
                 11178: (5006, -3846, 1036), 11367: (5006, -3846, 1036), 11580: (5006, -3846, 1036),
                 11841: (5006, -3846, 1036), 12154: (5006, -3846, 1036), 12724: (5006, -3846, 1036),
                 13292: (5140, -4564, 1036), 14134: (5582, -4591, 1036), 14452: (5942, -4266, 1036),
                 14820: (5762, -3896, 1036), 15128: (5762, -3871, 1036), 15307: (5762, -3871, 1036),
                 15507: (5762, -3871, 1036), 15768: (5762, -3871, 1036), 16730: (5762, -3871, 1036),
                 17641: (5762, -3871, 1036), 18008: (5878, -4236, 1036), 18428: (5925, -5274, 1036),
                 18865: (5766, -5622, 1036), 19115: (5767, -5647, 1036), 19302: (5767, -5647, 1036),
                 19505: (5767, -5647, 1036), 19766: (5767, -5647, 1036), 20087: (5767, -5647, 1036),
                 20665: (5767, -5647, 1036), 21056: (5913, -5242, 1036), 21271: (5939, -5142, 1036),
                 21532: (5939, -5142, 1036), 22062: (5939, -5142, 1036), 22848: (5939, -5142, 1036)}
    states = {1010: "playeraiming", 2038: "MountFinish", 2695: "MountFinish", 3753: "playeraiming",
              4427: "CutIdleing", 7318: "playeraiming", 7498: "wingspell", 7692: "wingspell",
              7953: "CutIdleing", 11178: "playeraiming", 11367: "wingspell", 11580: "wingspell",
              11841: "CutIdleing", 15128: "playeraiming", 15307: "wingspell", 15507: "wingspell",
              15768: "CutIdleing", 19115: "playeraiming", 19302: "wingspell", 19505: "wingspell",
              19766: "CutIdleing", 20087: "CutIdleing", 21271: "CutIdleing", 21532: "CutIdleing",
              22062: "CutIdleing"}
    steps = list(positions)
    route = weight_route()
    targets = weight_targets()
    if vase:
        steps.extend([22940, 23066, 23187, 23243, 23271, 23305, 23355, 23429, 23501, 23630])
        route += vase_route()
        targets.append("save0.spellTrigger14")
    ticks = [offset + k for k in steps]
    script = select_first_slot() + route + "idle 180\n"
    limit = offset + (23720 if vase else 22941)
    work, text = run(binary, root, "startup", script, limit, audio=True, size=(640, 480),
                     render_rate=60, checkpoints=ticks, capture=ticks, slot_files=files,
                     progress_frames=1, timeout=1200)
    hits = re.findall(r"^The Target is (\S+)", text, re.M)
    if hits != targets:
        raise RuntimeError(f"Wrong weight room targets {hits} in {work}")
    if (text.count("Browse: save0.usa") != 1 or "Saving game... filename:" in text
            or text.count("Possessed PlayerPawn: InvisibleHarry save0.InvisibleHarry0") != 1):
        raise RuntimeError(f"Unexpected weight room replay in {work}")
    cloak_save(work)
    for point in checkpoints(work, ticks):
        step = point["tick"] - offset
        actors = {a["id"]: a for a in point["actors"]["value"]}
        player_at(work, step, actors, positions, states, pawn="InvisibleHarry0")
        check_plates(work, step, actors)
        if vase:
            check_vase(work, step, actors)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("binary", type=Path)
    parser.add_argument("root", type=Path)
    parser.add_argument("checkpoint", type=Path)
    parser.add_argument("producer", type=Path, nargs="?")
    parser.add_argument("--vase", action="store_true")
    weights(**vars(parser.parse_args()))
