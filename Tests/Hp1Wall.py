"""Verify the HP1 wall platforms and mounts in the second dungeon map."""

import sys
from pathlib import Path

from Hp1Bark import bark, check_ingredients
from Hp1Flipendo import from_menu
from Hp1Potions import player_at, xyz


def wall_book(binary, root, files):
    # Wait for the first platform to swing back, then jump from each
    # outer edge and pull up before the floor folds into the wall.
    route = ("idle 41\nhold Up 84\nidle 230\nhold Right 41\nidle 23\nhold Up 53\npress Ctrl\n"
             "hold Up 87\nidle 114\nhold Left 8\nidle 18\nhold Up 107\npress Ctrl\nhold Up 92\n"
             "idle 82\nhold Left 5\nidle 22\nhold Up 97\npress Ctrl\nhold Up 81\nidle 137\n"
             "hold Left 5\nidle 21\nhold Up 96\npress Ctrl\nhold Up 90\nidle 135\nhold Left 3\n"
             "idle 21\nhold Up 83\nidle 298\n")
    offset = 2124
    positions = {
        126: (-5503, -715, -676), 415: (-5510, -453, -676), 667: (-5650, -448, -676),
        696: (-5745, -445, -617), 717: (-5816, -442, -649), 738: (-5819, -448, -666),
        855: (-5839, -443, -595), 1033: (-6185, -225, -537), 1051: (-6228, -199, -556),
        1081: (-6231, -201, -556), 1171: (-6247, -188, -499), 1298: (-6414, -2, -499),
        1360: (-6549, 149, -476), 1375: (-6556, 146, -518), 1475: (-6566, 164, -435),
        1646: (-6650, 407, -435), 1690: (-6698, 544, -381), 1723: (-6721, 599, -427),
        1804: (-6723, 617, -360), 1838: (-6723, 620, -355), 1980: (-6726, 823, -355),
        1989: (-6727, 853, -355), 2255: (-6727, 878, -355),
    }
    states = dict.fromkeys((717, 1051, 1360), "FallingMount")
    states.update(dict.fromkeys((738, 766, 1081, 1375, 1723, 1804), "MountFinish"))
    rolls = {126: (0, 0, 0), 415: (-16330, 0, 0), 556: (-12846, 0, 0),
             667: (0, 0, 0), 766: (0, -14933, 0), 855: (0, 0, 0),
             1051: (0, 0, -16384), 1171: (-9009, 0, -6564), 1260: (-16384, 0, 0),
             1475: (0, 0, 0), 1646: (0, -16384, 0), 1804: (0, 0, -16384),
             1989: (-16384, 0, 0)}
    steps = positions.keys() | states.keys() | rolls.keys()
    ticks = [offset + step for step in sorted(steps)]
    work, saved, samples = from_menu(
        binary, root, files, route, ticks, ticks, offset + 2380, (), (0, 2, 220, -1),
        pawn="Harry save0.Harry0", map_metadata=b"\x0eLEV3_DUNGEONB\0", same_info=True)
    check_ingredients(work, 2)
    for tick, actors in samples.items():
        step = tick - offset
        player_at(work, step, actors, positions, states, pawn="Harry0")
        if step in rolls:
            angles = tuple(actors[f"save0.Mover{i}"]["rotation"][2] for i in (58, 3, 32))
            if angles != rolls[step]:
                raise RuntimeError(f"Dungeon floor moved at the wrong time at {step} in {work}")
        if ("save0.savepoint0" in actors) != (step < 1989):
            raise RuntimeError(f"Unexpected dungeon book at {step} in {work}")
    return saved


def upper_book(binary, root, files):
    # Light the three rising platforms and climb to the star.
    light = ("idle 64\nhold Right 62\nidle 21\naxis MouseY 3\nidle 18\nhold LeftMouse 62\n"
             "idle 506\nhold Right 59\nidle 31\nhold Up 29\npress Ctrl\nhold Up 44\nidle 168\n"
             "hold Up 27\npress Ctrl\nhold Up 41\nidle 173\nhold Up 25\npress Ctrl\nhold Up 44\n"
             "idle 183\nhold Up 29\npress Ctrl\nhold Up 49\nidle 237\n")
    # The switch raises the central cage. The wall grate stays put.
    switch = ("hold Up 84\nidle 79\nhold Left 39\nidle 23\naxis MouseY 3\nidle 18\n"
              "hold LeftMouse 59\nidle 960\nhold Left 47\nidle 22\n")
    # Descend to the first book and catch the next three wall platforms.
    returning = ("hold Up 261\nidle 133\nhold Left 47\nidle 252\nhold Up 52\npress Ctrl\n"
                 "hold Up 80\nidle 115\nhold Left 6\nidle 21\n")
    upper = ("hold Up 107\npress Ctrl\nhold Up 94\nidle 109\nhold Left 6\nidle 22\nhold Up 107\n"
             "press Ctrl\nhold Up 93\nidle 154\nhold Left 6\nidle 21\nhold Up 102\npress Ctrl\n"
             "hold Up 88\nidle 177\nhold Left 5\nidle 20\nhold Up 85\nidle 281\n")
    route = light + switch + returning + upper
    offset = 2124
    positions = {
        126: (-6727, 830, -355), 876: (-6727, 830, -356), 1104: (-6639, 768, -342),
        1225: (-6618, 767, -260), 1330: (-6480, 767, -207), 1470: (-6458, 767, -164),
        1575: (-6319, 767, -114), 1715: (-6298, 767, -68), 1820: (-6161, 767, -10),
        1960: (-6138, 767, 28), 2120: (-6058, 767, 28), 2867: (-5877, 767, 28),
        3545: (-6253, 773, -27), 3591: (-6401, 776, -108), 3644: (-6571, 779, -215),
        3930: (-6769, 782, -340), 4257: (-6719, 1088, -315), 4345: (-6714, 1103, -275),
        4551: (-6500, 1515, -246), 4682: (-6489, 1534, -179), 4906: (-6136, 1839, -195),
        5010: (-6119, 1850, -118), 5281: (-5675, 1999, -106), 5340: (-5670, 2014, -64),
        5418: (-5654, 2004, -35), 5576: (-5508, 1996, -35), 5603: (-5418, 1991, -35),
        5861: (-5390, 1989, -35),
    }
    states = {361: "playeraiming", 449: "CutIdleing", 1104: "Mounting",
              2432: "CutIdleing", 4257: "MountFinish", 5340: "MountFinish"}
    states.update(dict.fromkeys((1330, 1575, 1820, 4551, 4906, 5281), "FallingMount"))
    rolls = {3930: (-16384, 0, 0), 4050: (-6833, 0, 0), 4257: (0, -15014, 0),
             4345: (0, -16384, 0), 4551: (0, 0, -16384), 4682: (-16384, 0, 0),
             4906: (0, 0, 0), 5010: (0, -9009, 0), 5281: (0, 0, -16384)}
    cage = {2120: (24576, 128), 2432: (20057, 128), 2542: (57344, 128),
            2613: (57344, 221), 2771: (57344, 520)}
    steps = positions.keys() | states.keys() | rolls.keys() | cage.keys() | {647, 2092}
    ticks = [offset + step for step in sorted(steps)]
    work, saved, samples = from_menu(
        binary, root, files, route, ticks, ticks, offset + 5978,
        ("spellTrigger10", "spellTrigger1"), (0, 3, 220, -1),
        pawn="Harry save0.Harry0", map_metadata=b"\x0eLEV3_DUNGEONB\0")
    check_ingredients(work, 3)
    for tick, actors in samples.items():
        step = tick - offset
        player_at(work, step, actors, positions, states, pawn="Harry0")
        if (("save0.Star0" in actors) != (step < 2120)
                or step == 2092 and actors["save0.Star0"]["state"] != "pickupstar"
                or ("save0.savepoint1" in actors) != (step < 5603)
                or "save0.savepoint0" in actors or "save0.FlobberwormMucus1" not in actors):
            raise RuntimeError(f"Unexpected upper book or pickup at {step} in {work}")
        if step in (126, 449, 647, 1715):
            heights = tuple(xyz(actors[f"save0.Mover{i}"])[2] for i in (8, 59, 60))
            expected = (-1312,) * 3 if step < 647 else (-320, -224, -128)
            glow = "lookaround" if step == 126 else "Green"
            if heights != expected or actors["save0.gargoyle2"]["state"] != glow:
                raise RuntimeError(f"Wrong light platforms at {step} in {work}")
        if step in cage:
            angle = actors["save0.Mover19"]["rotation"][1] % 65536
            if (angle, xyz(actors["save0.Mover16"])[2]) != cage[step]:
                raise RuntimeError(f"Unexpected cage at {step} in {work}")
        if step in rolls:
            angles = tuple(actors[f"save0.Mover{i}"]["rotation"][2] for i in (5, 6, 7))
            if angles != rolls[step]:
                raise RuntimeError(f"Wrong upper wall platform at {step} in {work}")
    return saved


def wall(binary, root):
    return upper_book(binary, root, wall_book(binary, root, bark(binary, root)))


if __name__ == "__main__":
    wall(*map(Path, sys.argv[1:]))
