"""Complete the Lumos challenge on the original HP1 campaign slot."""

import sys
from pathlib import Path

from Hp1Flipendo import from_menu
from Hp1Gargoyles import advance, check_crossing, gargoyles


def fourth_book(binary, root, files):
    # Ride the moving platform to the first Doxie and light the lift.
    platforms = ("idle 52\nhold Down 74\nidle 68\nhold Left 42\nidle 31\nhold LeftMouse 60\n"
                 "idle 703\nhold Right 28\nidle 27\nhold Up 92\npress Ctrl\nhold Up 63\nidle 177\n"
                 "hold Left 48\nidle 25\nhold Up 15\npress Ctrl\nhold Up 88\nidle 23\n"
                 "hold LeftMouse 66\nidle 247\nhold Up 109\nidle 38\nhold Left 43\nidle 21\n"
                 "hold Up 112\nidle 50\nhold Right 43\nidle 22\nhold LeftMouse 62\nidle 963\n")
    # Take the lower passage to the second Doxie.
    lower = ("hold Right 43\nidle 24\nhold Up 102\nidle 49\nhold Right 43\nidle 23\nhold Up 121\n"
             "idle 49\nhold Up 25\npress Ctrl\nhold Up 65\nidle 30\nhold Up 13\npress Ctrl\n"
             "hold Up 79\nidle 86\nhold Up 302\nidle 61\nhold Left 43\nidle 29\nhold Up 391\n"
             "idle 38\nhold LeftMouse 61\nidle 583\n")
    # Cross the island, take the star and open the way back.
    island = ("hold Up 67\nidle 54\nhold Left 43\nidle 25\nhold Up 149\nidle 48\nhold Right 43\n"
              "idle 23\nhold Up 49\nidle 45\nhold Left 43\nidle 23\nhold Up 119\npress Ctrl\n"
              "hold Up 77\nidle 226\nhold Up 38\nidle 42\nhold Right 33\nidle 26\nhold Up 51\n"
              "idle 44\nhold Left 33\nidle 21\nhold Up 57\nidle 47\nhold Left 31\nidle 23\n"
              "hold Up 48\nidle 47\nhold Right 31\nidle 24\nhold Up 31\npress Ctrl\nhold Up 78\n"
              "idle 240\nhold Up 126\nidle 55\nhold Right 43\nidle 23\nhold Up 67\nidle 48\n"
              "hold Left 43\nidle 24\nhold Up 114\nidle 61\nhold LeftMouse 61\nidle 398\n"
              "hold Up 53\nidle 61\naxis MouseY 4\nidle 20\nhold LeftMouse 65\nidle 1006\n")
    # Return around the column and ride the lift.
    climb = ("hold Right 86\nidle 24\nhold Up 160\nidle 45\nhold Right 43\nidle 22\nhold Up 64\n"
             "idle 57\nhold Left 43\nidle 26\nhold Up 124\npress Ctrl\nhold Up 78\nidle 163\n"
             "hold Up 38\nidle 42\nhold Left 33\nidle 26\nhold Up 51\nidle 44\nhold Right 33\n"
             "idle 21\nhold Up 57\nidle 47\nhold Right 31\nidle 23\nhold Up 48\nidle 47\n"
             "hold Left 31\nidle 24\nhold Up 31\npress Ctrl\nhold Up 78\nidle 240\nhold Up 92\n"
             "idle 48\nhold Right 43\nidle 21\nhold Up 50\nidle 49\nhold Left 43\nidle 25\n"
             "hold Up 150\nidle 48\nhold Right 43\nidle 24\nhold Up 410\nidle 213\nhold Up 53\n"
             "idle 53\nhold Right 43\nidle 142\nhold Up 208\nidle 318\n")
    # Light the upper bridge and step through the arch to the book.
    bridge = ("hold Right 43\nidle 24\nhold Up 20\npress Ctrl\nhold Up 74\nidle 133\nhold Left 43\n"
              "idle 24\nhold Up 182\nidle 200\nhold Up 100\nidle 69\nhold LeftMouse 60\nidle 1379\n"
              "hold Right 86\nidle 27\nhold Up 71\nidle 94\nhold Left 34\nidle 28\nhold Up 78\n"
              "idle 410\n")
    route = platforms + lower + island + climb + bridge
    targets = ("spellTrigger15", "Doxie0", "spellTrigger13", "Doxie1",
               "spellTrigger14", "spellTrigger0", "spellTrigger16")
    positions = {
        126: (3909, 341, 428), 1481: (4293, 367, 428), 1664: (4473, 367, 428),
        2243: (4558, -265, 428), 3485: (4203, -285, 428), 4279: (4507, 640, 428),
        5194: (5717, 1656, 220), 6695: (6081, 623, 92), 6892: (6081, 602, 172),
        7559: (6094, 143, 172), 7631: (6094, -81, 98), 7755: (6094, -102, 172),
        9062: (6299, -1022, 172), 11966: (6099, 806, 172),
        13820: (4527, 1007, 415), 13997: (4532, 980, 520), 14125: (4532, 980, 662),
        14425: (4824, 982, 684), 15966: (4824, 79, 684), 16782: (4820, 299, 708),
        16914: (4993, 360, 687), 16924: (5025, 371, 684), 17424: (5048, 379, 684),
    }
    states = {578: "CutMovingTo", 969: "PlayerWalking", 2734: "CutIdleing",
              6695: "MountFinish", 7631: "FallingMount", 10936: "MountFinish",
              11816: "MountFinish", 13820: "MountFinish", 15966: "CutIdleing",
              16402: "PlayerWalking"}
    enemies = {1796: (0, "MoveToScowl"), 1930: (0, "knockback"), 2012: (0, "KillDoxie"),
               5194: (1, "MoveToScowl"), 5347: (1, "knockback"), 5444: (1, "KillDoxie")}
    angles = {126: (0, 0, 16384, 16384, 0, 16384), 1871: (49152, 17408, 16384, 16384, 0, 16384),
              5280: (49152, 17408, 0, 33792, 0, 16384), 8630: (49152, 17408, 0, 33792, 3312, 16384),
              9300: (49152, 17408, 0, 33792, 16384, 49152)}
    heights = {9300: 496, 9442: 355, 9501: 240}
    arch = {9548: -33792, 9711: -13537, 9960: 0, 16914: 0}
    steps = (positions.keys() | states.keys() | enemies.keys() | angles.keys()
             | heights.keys() | arch.keys() | {2064, 5481, 15263})
    work, saved, samples = advance(binary, root, files, route, steps, 17427, targets, 6)
    for step, actors in samples.items():
        check_crossing(work, step, actors, positions, states, ((1, 578), (0, 2734), (2, 15263)),
                       ((0, None, 7755),), 2, 16924)
        if (("save0.savepoint2" in actors) != (step < 16924)
                or "save0.savepoint1" in actors or "save0.savepoint5" in actors):
            raise RuntimeError(f"Wrong book lifetime at {step} in {work}")
        for i, gone in enumerate((2064, 5481)):
            if (f"save0.Doxie{i}" in actors) != (step < gone):
                raise RuntimeError(f"Wrong Doxie {i} lifetime at {step} in {work}")
        if step in enemies:
            i, state = enemies[step]
            if actors[f"save0.Doxie{i}"]["state"] != state:
                raise RuntimeError(f"Wrong Doxie {i} state at {step} in {work}")
        if step in angles:
            yaw = tuple(actors[f"save0.Mover{i}"]["rotation"][1] % 65536 for i in (3, 4, 5, 6, 9, 22))
            if yaw != angles[step]:
                raise RuntimeError(f"Wrong passage angles at {step} in {work}")
        if step in heights and any(round(actors[f"save0.Mover{i}"]["location"][2] / 1024)
                                   != heights[step] for i in (7, 8, 17)):
            raise RuntimeError(f"Wrong gate height at {step} in {work}")
        if step in arch and any(actors[f"save0.Mover{i}"]["rotation"][axis] != arch[step]
                                for i, axis in ((10, 2), (11, 2), (13, 0))):
            raise RuntimeError(f"Wrong arch rotation at {step} in {work}")
    return saved


def final_crossing(binary, root, files):
    # Jump onto the circulating platform, ride past the pillar and
    # jump off to meet the teacher before the game changes maps.
    route = ("idle 33\nhold Left 9\nidle 38\nhold Up 171\nidle 1397\nhold Up 26\npress Ctrl\n"
             "hold Up 63\nidle 928\nhold Up 14\npress Ctrl\nhold Up 102\nidle 105\nhold Up 70\n"
             "idle 1734\n")
    positions = {
        126: (5006, 364, 687), 1828: (5562, 369, 684), 1898: (5707, 370, 743),
        1970: (5836, 396, 684), 2140: (5896, 551, 684), 2321: (5995, 635, 684),
        2654: (6311, 612, 684), 2848: (6385, 467, 684), 2934: (6584, 388, 690),
        3011: (6761, 387, 684), 3157: (6936, 355, 685), 3256: (6956, 350, 684),
        3844: (7042, 350, 685), 3901: (7232, 349, 685), 3942: (7369, 349, 685),
        4040: (816, -2911, 156), 4105: (661, -2912, 156), 4981: (661, -2912, 156),
    }
    ride = {1970: (5808, 351), 2140: (5868, 507), 2321: (5968, 591),
            2654: (6283, 568), 2848: (6357, 423)}
    door = {3011: 49152, 3844: 49165, 3901: 65482, 3942: 0}
    states = {3157: "CutMovingTo", 3256: "CutIdleing", 3844: "CutMovingTo",
              3901: "CutMovingTo", 3942: "CutMovingTo", 4040: "CutMovingTo"}
    offset = 2124
    ticks = [offset + step for step in sorted(positions)]
    work, saved, samples = from_menu(
        binary, root, files, route, ticks, ticks, offset + 4984, (),
        (0, 0, 225, -1), progress_frames=6, pawn="Harry Lev3_PreDungeon.Harry0",
        map_metadata=b"\x10Lev3_PreDungeon\0")
    for tick, actors in samples.items():
        step = tick - offset
        arrived = step >= 4040
        player = actors["Lev3_PreDungeon.Harry0" if arrived else "save0.Harry3"]
        xyz = tuple(round(v / 1024) for v in player["location"])
        if xyz != positions[step] or player["state"] != states.get(step, "PlayerWalking"):
            raise RuntimeError(f"Wrong final crossing at {step} in {work}")
        if arrived:
            if any(name.startswith("save0.") for name in actors):
                raise RuntimeError(f"Previous map still present at {step} in {work}")
            continue
        teacher = "patrol" if step < 3256 else "CutTalking" if step == 3256 else "CutIdle"
        if ("save0.savepoint2" in actors or "save0.Star0" in actors
                or actors["save0.Tut1Quirrell3"]["state"] != teacher):
            raise RuntimeError(f"Wrong challenge ending at {step} in {work}")
        if step in ride:
            platform = actors["save0.LoopMover2"]
            point = tuple(round(v / 1024) for v in platform["location"])
            if platform["state"] != "LoopMove" or point != (*ride[step], 624):
                raise RuntimeError(f"Wrong platform at {step} in {work}")
        if step in door and actors["save0.Mover31"]["rotation"][1] % 65536 != door[step]:
            raise RuntimeError(f"Wrong exit door at {step} in {work}")
    return saved


def dungeon_entrance(binary, root, files):
    # Walk to the table and wait for control to return.
    hall = ("idle 64\nhold Up 375\nidle 1069\n")
    # Go down the side stairs and cross the landing.
    landing = ("hold Down 54\nidle 67\nhold Left 48\nidle 32\nhold Up 274\nidle 61\nhold Right 43\n"
               "idle 31\nhold Up 268\nidle 62\nhold Right 43\nidle 26\nhold Up 278\nidle 669\n")
    # Turn at the foot of the main stairs and walk through the double doors.
    door = ("hold Right 32\nidle 26\nhold Up 82\nidle 58\nhold Left 43\nidle 24\nhold Up 255\n"
            "idle 62\nhold Right 43\nidle 27\nhold Up 189\nidle 1400\n")
    positions = {
        126: (1032, -2909, 153), 254: (661, -2912, 156), 412: (188, -2916, 198),
        630: (-392, -2907, 284), 700: (-392, -2907, 284), 1106: (-392, -2907, 284),
        1338: (-432, -2749, 284), 1628: (-432, -2749, 284), 1802: (-412, -2867, 284),
        2150: (348, -2872, 156), 2498: (462, -2308, 118), 2644: (462, -2018, 29),
        2864: (8, -2023, 29), 2962: (-104, -1998, 29), 3060: (-192, -1940, 28),
        3452: (-192, -1940, 28), 3846: (-447, -1945, 28), 4186: (-446, -1180, -227),
        4370: (-569, -1156, -227), 4415: (-712, -1154, -227),
        4460: (3834, 699, 1333), 4550: (3547, 658, 1309), 4601: (3462, 605, 1308),
        4652: (3462, 605, 1308), 5999: (3462, 605, 1308),
    }
    states = {126: "CutMovingTo", 630: "CutIdleing", 700: "CutAnimating", 1106: "None",
              1338: "CutIdleing", 2962: "CutMovingTo", 3060: "None", 4415: "CutMovingTo",
              4550: "CutMovingTo", 4601: "CutIdleing"}
    companions = {1106: ("Tut1Fred0", "CutTalking"), 1628: ("Tut1George0", "CutTalking"),
                  2962: ("H202Ron0", "CutMovingTo"), 3060: ("H202Ron0", "CutTalking"),
                  3452: ("H202Ron0", "CutMovingTo"), 3846: ("H202Ron0", "CutIdle")}
    offset = 2124
    ticks = [offset + step for step in sorted(positions)]
    work, saved, samples = from_menu(
        binary, root, files, hall + landing + door, ticks, ticks, offset + 6002, (),
        (0, 0, 225, -1), progress_frames=6, pawn="Harry Lev3_Dungeon.Harry1",
        map_metadata=b"\x0dLEV3_DUNGEON\0")
    for tick, actors in samples.items():
        step = tick - offset
        arrived = step >= 4460
        player = actors["Lev3_Dungeon.Harry1" if arrived else "save0.Harry0"]
        xyz = tuple(round(v / 1024) for v in player["location"])
        if xyz != positions[step] or player["state"] != states.get(step, "PlayerWalking"):
            raise RuntimeError(f"Wrong dungeon approach at {step} in {work}")
        if arrived and any(name.startswith("save0.") for name in actors):
            raise RuntimeError(f"Previous map still present at {step} in {work}")
        if step in companions:
            name, state = companions[step]
            if actors[f"save0.{name}"]["state"] != state:
                raise RuntimeError(f"Wrong {name} state at {step} in {work}")
        if step in (4370, 4415):
            yaw = tuple(actors[f"save0.Mover{i}"]["rotation"][1] % 65536 for i in (18, 19))
            if yaw != ((0, 0) if step == 4370 else (458, 65078)):
                raise RuntimeError(f"Unexpected dungeon doors at {step} in {work}")
    return saved


def lumos_exit(binary, root):
    fourth = fourth_book(binary, root, gargoyles(binary, root))
    return dungeon_entrance(binary, root, final_crossing(binary, root, fourth))


if __name__ == "__main__":
    lumos_exit(*map(Path, sys.argv[1:]))
