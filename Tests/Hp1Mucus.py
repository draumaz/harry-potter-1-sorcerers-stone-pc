"""Collect the third HP1 Potions ingredient and ride the lift to the next book."""

import sys
from pathlib import Path

from Hp1Bark import check_ingredients
from Hp1Flipendo import from_menu
from Hp1Potions import player_at, xyz
from Hp1Wall import wall


def third_ingredient(binary, root, files):
    # Light the platforms from the second book and climb to the rim.
    light = ("idle 65\nhold Right 63\nidle 19\nhold LeftMouse 60\nidle 594\nhold Right 59\n"
             "idle 21\nhold Up 27\npress Ctrl\nhold Up 46\nidle 127\nhold Right 8\nidle 21\n"
             "hold Up 19\npress Ctrl\nhold Up 54\nidle 151\nhold Up 18\npress Ctrl\nhold Up 48\n"
             "idle 193\n")
    # Jump again off the rim to reach the ingredient and open the arch.
    pickup = ("hold Up 55\npress Ctrl\nhold Up 44\npress Ctrl\nhold Up 96\nidle 137\n"
              "hold Up 36\nidle 317\n")
    # Follow the narrow outer walkway back to the inner chamber.
    gallery = ("hold Up 133\nidle 120\nhold Right 43\nidle 24\nhold Up 69\nidle 96\n"
               "hold Right 28\nidle 21\nhold Up 59\nidle 230\nhold Left 8\nidle 20\n"
               "hold Up 112\nidle 91\nhold Right 20\nidle 27\nhold Up 75\nidle 221\n"
               "hold Right 44\nidle 29\nhold Up 72\nidle 244\n")
    # Stand under the opening before casting at the first switch.
    lift = ("hold Right 47\nidle 27\nhold Up 23\nidle 88\naxis MouseY 4\nidle 18\n"
            "hold LeftMouse 64\nidle 439\nhold Right 41\nidle 21\nhold Up 56\nidle 96\n")
    # Turn back to trigger the moving platform. Ride it toward the stairs.
    crossing = ("hold Right 85\nidle 37\naxis MouseY 2\nidle 21\nhold LeftMouse 67\nidle 76\n"
                "hold Left 86\nidle 29\nhold Up 35\npress Ctrl\nhold Up 52\nidle 208\n"
                "hold Up 12\npress Ctrl\nhold Up 74\nidle 121\nhold Left 2\nidle 21\n"
                "hold Up 156\nidle 300\n")
    route = light + pickup + gallery + lift + crossing
    offset = 2124
    positions = {
        126: (-5441, 1992, -35), 948: (-5441, 1992, -36), 1128: (-5479, 1866, 22),
        1221: (-5515, 1741, -36), 1397: (-5513, 1631, -51), 1493: (-5513, 1610, 28),
        1594: (-5513, 1475, 82), 1641: (-5513, 1390, 28), 1855: (-5513, 1250, 28),
        1895: (-5513, 1118, 81), 1938: (-5513, 977, 133), 1975: (-5513, 857, 44),
        1997: (-5513, 785, 53), 2040: (-5513, 747, 53), 2240: (-5513, 648, 28),
        2581: (-5513, 398, 28), 2688: (-5513, 223, 28), 3144: (-5177, 331, 28),
        3490: (-4916, 570, 28), 3715: (-4894, 801, 28), 4091: (-5115, 812, 44),
        4440: (-5109, 756, 44), 4654: (-5109, 756, 48), 4774: (-5109, 756, 215),
        4899: (-5109, 756, 332), 5093: (-5052, 758, 332), 5141: (-4942, 763, 316),
        5656: (-4867, 763, 316), 5679: (-4793, 763, 371), 5733: (-4638, 764, 284),
        5755: (-4637, 764, 284), 5858: (-4571, 764, 284), 5946: (-4459, 764, 323),
        6005: (-4267, 765, 284), 6238: (-4010, 750, 383), 6283: (-3865, 739, 413),
        6311: (-3772, 733, 413), 6495: (-3747, 731, 413),
    }
    states = {402: "playeraiming", 448: "CutIdleing", 1397: "MountFinish",
              4516: "playeraiming", 5377: "playeraiming"}
    gate = {1975: 48, 2040: 48, 2139: 230, 2240: 264}
    elevator = {4440: (45056, -176), 4587: (42629, -176), 4654: (12288, -173),
                4774: (12288, -5), 5093: (45056, 112), 5483: (45056, -176)}
    platform = {5377: (16384, -4528), 5483: (62279, -4528), 5540: (49152, -4534),
                5755: (49152, -4688), 5858: (49152, -4622), 5946: (49152, -4543)}
    steps = positions.keys() | states.keys() | gate.keys() | elevator.keys() | platform.keys() | {765}
    ticks = [offset + step for step in sorted(steps)]
    work, saved, samples = from_menu(
        binary, root, files, route, ticks, ticks, offset + 6704,
        ("spellTrigger0", "spellTrigger18", "spellTrigger19"), (0, 3, 220, -1),
        pawn="Harry save0.Harry0", map_metadata=b"\x0eLEV3_DUNGEONB\0", same_info=True)
    check_ingredients(work, 3, mucus=True)
    for tick, actors in samples.items():
        step = tick - offset
        player_at(work, step, actors, positions, states, pawn="Harry0")
        if (("save0.FlobberwormMucus1" in actors) != (step < 1997)
                or ("save0.savepoint4" in actors) != (step < 6311)
                or "save0.savepoint1" in actors):
            raise RuntimeError(f"Unexpected dungeon pickup or book at {step} in {work}")
        if step in (126, 448, 765):
            heights = tuple(xyz(actors[f"save0.Mover{i}"])[2] for i in (61, 62))
            expected = (-1312, -1312) if step < 765 else (-96, -32)
            glow = "lookaround" if step == 126 else "Green"
            if heights != expected or actors["save0.gargoyle0"]["state"] != glow:
                raise RuntimeError(f"Wrong light platforms at {step} in {work}")
        if step in gate and xyz(actors["save0.Mover17"])[2] != gate[step]:
            raise RuntimeError(f"Ingredient gate moved at the wrong time at {step} in {work}")
        if step in elevator:
            angle = actors["save0.Mover12"]["rotation"][1] % 65536
            if (angle, xyz(actors["save0.Mover55"])[2]) != elevator[step]:
                raise RuntimeError(f"Unexpected dungeon lift at {step} in {work}")
        if step in platform:
            angle = actors["save0.Mover20"]["rotation"][1] % 65536
            if (angle, xyz(actors["save0.LoopMover0"])[0]) != platform[step]:
                raise RuntimeError(f"Unexpected moving platform at {step} in {work}")
    return saved


def mucus(binary, root):
    return third_ingredient(binary, root, wall(binary, root))


if __name__ == "__main__":
    mucus(*map(Path, sys.argv[1:]))
