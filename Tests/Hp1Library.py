"""Use the HP1 cloak to cross the library and reach the tower book."""

import hashlib
import sys
from pathlib import Path

from Hp1Flipendo import from_menu
from Hp1Potions import player_at, xyz
from Hp1Resume import identity, load_checkpoint, save_checkpoint
from Hp1Shelf import approach, check_shelf, upper_walk
from Hp1Sneak import cloak_save


def last_plates():
    # Open the lower door and hide beside the plate until the guard turns.
    recess = ("idle 540\nhold Left 46\nidle 23\nhold Up 161\nidle 71\nhold Left 40\nidle 96\n"
              "hold LeftMouse 61\nidle 134\nhold Up 157\nidle 26\nhold Right 43\nidle 21\n"
              "hold Up 26\nidle 723\nhold Left 72\nidle 25\nhold LeftMouse 61\n")
    # Return to the tilted shelf. The lower plate opened a different
    # exit from the upper shelves. The last switch raises the bars below.
    shelves = ("idle 697\nhold Left 13\nidle 24\nhold Up 26\nidle 29\nhold Left 43\nidle 24\n"
               "hold Up 151\nidle 29\nhold Left 43\nidle 23\nhold Up 194\nidle 145\n"
               "hold Right 43\nidle 24\nhold Up 76\nidle 26\nhold Left 43\nidle 26\nhold Up 23\n"
               "idle 29\nhold Left 43\nidle 25\nhold Up 28\npress Ctrl\nhold Up 89\nidle 764\n"
               "hold Left 61\nidle 24\nhold Up 19\npress Ctrl\nhold Up 59\nidle 118\n"
               "hold Right 19\nidle 25\nhold Up 134\nidle 166\nhold Right 28\nidle 26\n"
               "hold Up 16\npress Ctrl\nhold Up 64\nidle 130\nhold Right 15\nidle 25\n"
               "hold Up 38\npress Ctrl\nhold Up 56\nidle 184\nhold Up 59\nidle 28\n"
               "hold Right 43\nidle 25\nhold LeftMouse 62\n")
    return recess + shelves


def check_plates(work, step, actors):
    positions = {7052: (3475, -2252, 172), 7322: (3824, -2261, 172), 7706: (3976, -2204, 172),
                 8318: (3976, -2204, 172), 8528: (3976, -2204, 172), 8821: (3976, -2204, 172),
                 9833: (3499, -1681, 172), 10449: (3535, -1631, 364), 11571: (3381, -1957, 364),
                 12169: (3629, -2080, 428), 12478: (3807, -2080, 428), 12694: (3807, -2080, 428)}
    states = {7052: "playeraiming", 8318: "playeraiming", 8528: "CutIdleing",
              12478: "playeraiming", 12694: "CutIdleing"}
    player_at(work, step, actors, positions, states, pawn="InvisibleHarry0")
    guard = actors["save0.SneakFilch2"]
    if step == 7322 and (guard["state"] != "RuningToStation"
                         or actors["save0.Mover13"]["rotation"][1] % 65536 != 44032):
        raise RuntimeError(f"Wrong door or patrol response in {work}")
    if step == 7706 and (guard["state"] != "lookaround" or xyz(guard) != (3684, -2270, 182)):
        raise RuntimeError(f"Wrong search outside the recess in {work}")
    if step == 8821 and (actors["save0.Mover40"]["rotation"][1] % 65536 != 49152
                         or xyz(actors["save0.Mover18"])[2] != 672
                         or xyz(actors["save0.Mover42"])[2] != 224):
        raise RuntimeError(f"Wrong lower plate or upper passage in {work}")
    if step == 12694 and (actors["save0.Mover43"]["rotation"][1] % 65536 != 0
                          or xyz(actors["save0.Mover42"])[2] != 384):
        raise RuntimeError(f"Wrong upper plate or lower bars in {work}")


def first_lumos():
    # Drop to the green carpet to open the gargoyle gate. Retrace
    # the shelf route to light the path, then return behind the patrol.
    route = ("idle 774\nhold Right 43\nidle 24\nhold Up 112\nidle 127\nhold Up 62\nidle 130\n"
             "hold Up 30\nidle 281\nhold Left 43\nidle 34\nhold Up 288\nidle 222\nhold Right 43\n"
             "idle 26\nhold Up 69\nidle 38\nhold LeftMouse 61\nidle 565\nhold Right 86\nidle 22\n"
             "hold Up 67\nidle 31\nhold Left 43\nidle 24\nhold Up 135\nidle 32\nhold Right 43\n"
             "idle 24\nhold Up 52\npress Ctrl\nhold Up 76\nidle 166\nhold Up 10\nidle 25\n"
             "hold Left 62\nidle 22\nhold Up 26\npress Ctrl\nhold Up 56\nidle 104\n"
             "hold Right 19\nidle 27\nhold Up 129\nidle 163\nhold Right 28\nidle 26\nhold Up 16\n"
             "press Ctrl\nhold Up 64\nidle 130\nhold Right 15\nidle 25\nhold Up 38\npress Ctrl\n"
             "hold Up 56\nidle 104\nhold Up 59\nidle 28\nhold Left 43\nidle 22\nhold Up 152\n"
             "idle 24\nhold LeftMouse 62\nidle 1115\nhold Right 86\nidle 23\nhold Up 153\n"
             "idle 31\nhold Right 43\nidle 24\nhold Up 112\nidle 127\nhold Up 62\nidle 130\n"
             "hold Up 30\nidle 179\nhold Left 43\nidle 27\nhold Up 278\n")
    return route


def check_first_light(work, step, actors):
    positions = {14157: (3176, -2086, 364), 14475: (3176, -1185, 172), 14932: (2964, -1185, 172),
                 15148: (2964, -1185, 172), 16552: (3375, -1809, 364), 17797: (3803, -2568, 428),
                 17951: (3803, -2569, 428), 20387: (3174, -1186, 172)}
    states = {14932: "playeraiming", 15148: "CutIdleing", 17797: "playeraiming", 17951: "CutIdleing"}
    player_at(work, step, actors, positions, states, pawn="InvisibleHarry0")
    if step == 15387 and xyz(actors["save0.Mover19"])[2] != 672:
        raise RuntimeError(f"Gargoyle gate did not open in {work}")
    if step in (15387, 17951, 20387):
        platforms = tuple(xyz(actors[f"save0.AttachMover{i}"])[2] for i in (2, 0, 1))
        if platforms != ((48, 48, 48) if step == 15387 else (144, 272, 400)):
            raise RuntimeError(f"Wrong platform heights {platforms} at {step} in {work}")


def upper_library():
    # Climb the light platforms, jump the dividing wall and cast from
    # the red carpet. The next gargoyle adds platforms on both sides.
    carpet = ("idle 159\nhold Left 64\nidle 25\nhold Up 17\npress Ctrl\nhold Up 35\nidle 114\n"
              "hold Left 64\nidle 24\nhold Up 17\npress Ctrl\nhold Up 48\nidle 253\n"
              "hold Left 31\nidle 24\nhold Up 22\npress Ctrl\nhold Up 66\nidle 165\n"
              "axis MouseX 5\nidle 33\nhold Up 34\npress Ctrl\nhold Up 126\nidle 206\n"
              "hold Left 22\nidle 24\nhold LeftMouse 61\nidle 1106\nhold Left 21\nidle 24\n"
              "hold Up 96\nidle 31\nhold Left 43\nidle 23\nhold Up 36\nidle 29\nhold Right 43\n"
              "idle 24\nhold LeftMouse 62\n")
    # Return through the now open bars and use the second flight of
    # platforms to reach the high gargoyle on the opposite side.
    ascent = ("idle 1160\nhold Left 84\nidle 23\nhold Up 84\nidle 28\nhold Right 43\nidle 23\n"
              "hold Up 171\nidle 201\nhold Right 14\nidle 24\nhold Up 14\npress Ctrl\n"
              "hold Up 32\nidle 115\nhold Left 57\nidle 26\nhold Up 17\npress Ctrl\nhold Up 51\n"
              "idle 185\nhold Left 31\nidle 24\nhold Up 22\npress Ctrl\nhold Up 66\nidle 129\n"
              "hold Up 34\npress Ctrl\nhold Up 68\nidle 78\nhold Up 26\npress Ctrl\nhold Up 58\n"
              "idle 176\nhold Left 22\nidle 24\nhold Up 14\npress Ctrl\nhold Up 38\nidle 99\n"
              "hold Left 43\nidle 24\nhold Up 20\npress Ctrl\nhold Up 58\nidle 201\n"
              "hold Left 14\nidle 25\nhold Up 27\npress Ctrl\nhold Up 65\nidle 186\nhold Left 5\n"
              "idle 23\nhold Up 77\npress Ctrl\nhold Up 88\nidle 225\nhold Left 38\nidle 23\n"
              "hold Up 23\npress Ctrl\nhold Up 107\nidle 134\nhold LeftMouse 61\n")
    # Cross the upper hall and both suspended steps. Open the tower
    # door from the landing and use the third book.
    tower = ("idle 1139\nhold Right 86\nidle 25\nhold Up 59\npress Ctrl\nhold Up 76\nidle 163\n"
             "hold Right 38\nidle 24\nhold Up 31\npress Ctrl\nhold Up 75\nidle 184\n"
             "hold Right 8\nidle 22\nhold Up 56\npress Ctrl\nhold Up 74\nidle 192\n"
             "hold Right 33\nidle 26\nhold Up 26\npress Ctrl\nhold Up 81\nidle 188\n"
             "hold Right 10\nidle 22\nhold Up 67\nidle 25\nhold Left 43\nidle 22\nhold Up 57\n"
             "press Ctrl\nhold Up 59\nidle 64\nhold Up 24\npress Ctrl\nhold Up 65\nidle 185\n"
             "hold Up 35\npress Ctrl\nhold Up 106\nidle 114\nhold Right 43\nidle 26\n"
             "hold LeftMouse 61\nidle 284\nhold Up 197\nidle 207\n")
    return carpet + ascent + tower


def check_upper_library(work, step, actors):
    positions = {20683: (3308, -1321, 204), 20997: (3131, -1321, 332), 21456: (3057, -1178, 460),
                 21597: (3051, -892, 436), 21724: (3042, -506, 172), 21982: (3042, -505, 172),
                 22877: (3042, -505, 172), 23519: (3344, -602, 172), 23941: (3418, -605, 172),
                 25312: (3216, -1161, 172), 26441: (3049, -596, 460), 27127: (3267, -562, 588),
                 27417: (3330, -742, 684), 27742: (3253, -1268, 652), 28376: (2833, -1265, 684),
                 29152: (2833, -1265, 684), 30491: (3278, -570, 716), 30757: (2959, -451, 684),
                 31379: (2752, 49, 686), 31561: (2753, 70, 764), 31945: (2753, 525, 684),
                 32436: (2199, 520, 684), 32504: (2114, 519, 684), 32631: (2114, 519, 684)}
    states = {21982: "playeraiming", 22877: "CutIdleing", 23519: "playeraiming", 23941: "CutIdleing",
              28376: "CutIdleing", 31379: "MountFinish", 31945: "playeraiming"}
    player_at(work, step, actors, positions, states, pawn="InvisibleHarry0")
    if step == 21597 and actors["save0.InvisibleHarry0"]["rotation"][1] % 65536 != 16631:
        raise RuntimeError(f"Wrong heading over the divider in {work}")
    if step in (21724, 22877) and xyz(actors["save0.Mover33"])[2] != (224 if step == 21724 else 384):
        raise RuntimeError(f"Wrong library bars at {step} in {work}")
    if step == 23941:
        heights = tuple(xyz(actors[f"save0.AttachMover{i}"])[2] for i in (4, 5, 6, 8))
        if heights != (400, 432, 528, 592):
            raise RuntimeError(f"Wrong second set of light platforms {heights} in {work}")
    if step in (28376, 29152) and xyz(actors["save0.AttachMover9"])[2] != (48 if step == 28376 else 656):
        raise RuntimeError(f"Wrong upper light platform at {step} in {work}")
    if step == 32099 and actors["save0.Mover39"]["rotation"][1] % 65536 != 54272:
        raise RuntimeError(f"Tower door did not swing in {work}")
    if ("save0.savepoint2" in actors) != (step < 32504):
        raise RuntimeError(f"Wrong tower book at {step} in {work}")


def third_book(binary, root, files):
    route = approach() + upper_walk() + last_plates() + first_lumos() + upper_library()
    offset = 2124
    steps = [126, 426, 793, 1244, 1656, 2033, 2707, 3161, 3251, 3264, 3267, 3271, 3278, 3299, 3845,
             3918, 3954, 4061, 4397, 4541, 4877, 5070, 5184, 5661, 5808, 5966, 7052, 7322, 7706,
             8318, 8528, 8821, 9833, 10449, 11571, 12169, 12478, 12694, 14157, 14475, 14932, 15148,
             15387, 16552, 17797, 17951, 20387, 20683, 20997, 21456, 21597, 21724, 21982, 22877,
             23519, 23941, 25312, 26441, 27127, 27417, 27742, 28376, 29152, 30491, 30757, 31379,
             31561, 31945, 32099, 32436, 32504, 32631]
    ticks = [offset + step for step in steps]
    targets = tuple(f"spellTrigger{i}" for i in (10, 8, 13, 12, 4, 9, 2, 3, 14, 7, 15, 18, 16, 20))
    work, saved, samples = from_menu(
        binary, root, files, route, ticks, ticks, offset + 32754, targets, (68, 3, 217, -1),
        pawn="InvisibleHarry save0.InvisibleHarry0", map_metadata=b"\x0bLEV4_SNEAK\0")
    cloak_save(work)
    for tick, actors in samples.items():
        step = tick - offset
        if step <= 5966:
            check_shelf(work, step, actors)
        elif step <= 12694:
            check_plates(work, step, actors)
        elif step <= 20387:
            check_first_light(work, step, actors)
        else:
            check_upper_library(work, step, actors)
    return saved


def library(binary, root, checkpoint, producer=None):
    stage, files = load_checkpoint(producer or binary, root, checkpoint)
    if stage != "stacks":
        raise ValueError(f"Expected the second cloak book, got {stage}")
    print(f"Checking library from {checkpoint} with {identity(binary, root)}", flush=True)
    saved = third_book(binary, root, files)
    save_checkpoint(binary, root, "library", saved, source=hashlib.sha256(checkpoint.read_bytes()).hexdigest())


if __name__ == "__main__":
    library(*map(Path, sys.argv[1:]))
