"""Play the final chambers through the original occupied slot."""

from Hp1Flipendo import from_menu
from Hp1FlyKeys import check_chess_save
from Hp1Potions import xyz


def final_book(binary, root, files, route, positions, book, collected, *,
               targets=(), extra=(), drag=(), keys=None):
    offset = 2124
    ticks = [offset + step for step in sorted(positions.keys() | set(extra))]
    work, saved, samples = from_menu(
        binary, root, files, route, ticks, ticks, ticks[-1] + 10, targets, (49, 3, 217, -1),
        pawn="Harry save0.Harry1", map_metadata=b"\x0bLEV5_FINAL\0", same_info=True, drag=drag,
        keys=keys)
    check_chess_save(work)
    records = {tick - offset: actors for tick, actors in samples.items()}
    for step, actors in records.items():
        if step in positions:
            player = actors["save0.Harry1"]
            if (player["state"], xyz(player)) != positions[step]:
                raise RuntimeError(f"Unexpected final chamber player at {step} in {work}")
        for index in (1, 2, 3):
            expected = index > book or (index == book and step < collected)
            if (f"save0.savepoint{index}" in actors) != expected:
                raise RuntimeError(f"Unexpected book {index} at {step} in {work}")
    return work, saved, records


def potion_book(binary, root, files):
    # Follow both bends in the ascending walkway and cross the upper landing.
    route = ("idle 140\nhold Right 34\nidle 22\nhold Up 195\nidle 20\n"
             "hold Left 35\nidle 20\nhold Up 67\nidle 22\n"
             "hold Left 22\nidle 20\nhold Up 67\nidle 22\n"
             "hold Right 20\nidle 20\nhold Up 100\nidle 22\n"
             "hold Right 43\nidle 20\nhold Up 170\nidle 210\n")
    positions = {
        330: ("PlayerWalking", (-1908, 3634, -148)),
        570: ("PlayerWalking", (-1369, 3490, -90)),
        750: ("PlayerWalking", (-1299, 3270, -59)),
        870: ("PlayerWalking", (-1437, 3130, -34)),
        1050: ("PlayerWalking", (-1456, 2811, 13)),
        1230: ("PlayerWalking", (-1106, 2797, 44)),
        1280: ("PlayerWalking", (-939, 2790, 44)),
        1290: ("PlayerWalking", (-918, 2789, 44)),
        1470: ("PlayerWalking", (-911, 2789, 44)),
    }
    work, saved, records = final_book(binary, root, files, route, positions, 1, 1290)
    for step, actors in records.items():
        if actors["save0.PotionPuzzleControler1"]["state"] != "Idle":
            raise RuntimeError(f"Puzzle triggered before the first book at {step} in {work}")
    return saved


def potion_puzzle(binary, root, files):
    # The first and third casts need clear lines past the decoys. Step
    # right for the first shuffle and return to the middle for the third.
    back_row = "axis MouseY 6\nidle 16\nhold LeftMouse 115\n"
    route = (
        "hold Left 51\nidle 25\nhold Up 93\nidle 25\nhold Right 9\nidle 25\n"
        "hold Up 198\nidle 1550\nhold Right 43\nidle 9\nhold Up 31\nidle 13\n"
        "hold Left 43\nidle 16\n" + back_row
        + "idle 1110\nhold Left 14\nidle 16\nhold LeftMouse 66\nidle 1140\n"
        "hold Left 29\nidle 14\nhold Up 35\nidle 20\nhold Right 43\nidle 13\n" + back_row
        + "idle 1190\nhold Right 20\nidle 18\nhold LeftMouse 66\nidle 1301\n"
        "hold Left 20\nidle 16\n" + back_row
        + "idle 1300\nhold Right 43\nidle 18\nhold Up 60\nidle 20\n"
        "hold Left 43\nidle 18\nhold Up 111\nidle 18\nhold Left 43\nidle 18\n"
        "hold Up 60\nidle 18\nhold Right 43\nidle 18\nhold Up 177\nidle 18\n"
        "hold Left 43\nidle 18\nhold Up 199\nidle 800\n"
        "hold Left 84\nidle 20\nhold Up 83\nidle 20\nhold Right 23\nidle 18\n"
        "hold Up 67\nidle 18\nhold Right 4\nidle 18\nhold Up 88\nidle 230\n"
    )
    # A held interval excludes the initial button press. Use a vertical sweep
    # to select the back row and a stationary cursor for the front row.
    sweep = [(0, 0)] * 15 + [(0, 1)] * 32 + [(0, -2)] * 45 + [(0, 0)] * 22
    drag = (sweep + [(0, 0)] * 65) * 2 + sweep
    shuffles = (1440, 2490, 3720, 5120, 6450)
    aim = {
        2426: ((-947, 1735, -3), (-947, 1739, -5)),
        3640: ((-993, 1845, -1), (-991, 1849, -4)),
        5060: ((-1037, 1786, -1), (-1037, 1790, -4)),
        6370: ((-942, 1837, -1), (-945, 1840, -4)),
        7862: ((-1034, 1753, -2), (-1034, 1757, -4)),
    }
    positions = {
        570: ("CutMovingTo", (-976, 2069, -6)),
        2100: ("PlayerWalking", (-1023, 1941, -20)),
        3480: ("PlayerWalking", (-938, 1942, -20)),
        4770: ("PlayerWalking", (-938, 1942, -20)),
        6220: ("PlayerWalking", (-1036, 1942, -20)),
        7550: ("PlayerWalking", (-1036, 1942, -20)),
        7890: ("CutIdleing", (-1036, 1942, -20)),
        9150: ("PlayerWalking", (-1023, 1941, -20)),
        9500: ("PlayerWalking", (-843, 1600, -20)),
        9850: ("PlayerWalking", (-1026, 1172, 45)),
        10100: ("CutIdleing", (-1433, 1035, 29)),
        10800: ("PlayerWalking", (-1637, 908, -20)),
        11150: ("PlayerWalking", (-1679, 1131, -33)),
        11250: ("PlayerWalking", (-1751, 1204, -49)),
        11390: ("PlayerWalking", (-2022, 1337, -115)),
        11410: ("PlayerWalking", (-2083, 1362, -115)),
        11650: ("PlayerWalking", (-2109, 1373, -115)),
    }
    work, saved, records = final_book(
        binary, root, files, route, positions, 2, 11410,
        targets=("MagicPotionBottle0",) * 5, extra=(*shuffles, *aim), drag=drag)
    for step, actors in records.items():
        expected = "BeginShuffle" if step in shuffles else "Idle"
        if actors["save0.PotionPuzzleControler1"]["state"] != expected:
            raise RuntimeError(f"Wrong potion shuffle at {step} in {work}")
        bottle = actors["save0.MagicPotionBottle0"]
        if (bottle["state"] == "DrinkingPotion") != (step >= 7890):
            raise RuntimeError(f"Unexpected potion result at {step} in {work}")
        if any(actors[f"save0.DummyPotionBottle{i}"]["state"] == "DrinkingPotion"
               for i in range(5)):
            raise RuntimeError(f"Drank a decoy at {step} in {work}")
    for index, (step, (bottle, target)) in enumerate(aim.items()):
        actors = records[step]
        if (actors["save0.Harry1"]["state"] != "playeraiming"
                or xyz(actors["save0.MagicPotionBottle0"]) != bottle
                or xyz(actors[f"save0.Target{index}"]) != target):
            raise RuntimeError(f"Wrong potion lock at {step} in {work}")
    return saved


def block_route():
    # Jump across the four gaps. Ctrl overlays the run so no movement
    # event is lost on the takeoff frame.
    approach = (
        "hold Right 32\nidle 20\nhold Up 158\nidle 22\n"
        "hold Right 22\nidle 20\nhold Up 140\nidle 22\n"
        "hold Right 21\nidle 20\nhold Up 158\nidle 22\n"
        "hold Right 20\nidle 20\nhold Up 166\nidle 22\n"
        "hold Left 42\nidle 20\nhold Up 170\nidle 1310\n"
    )
    keys = {}
    for tick in (2439, 2638, 2858, 3056, 6024, 7436, 7558, 7664, 7722, 7825, 11024, 11231, 11449):
        keys[tick] = {"Ctrl"}
        keys[tick + (20 if tick <= 3056 else 18)] = set()

    # Push the short block around the raised floor tiles. Approach it
    # from the right twice. Jump over the return fire between casts, then
    # finish the mount before turning towards the first frog.
    advance = "hold LeftMouse 42\nidle 35\nhold Up 27\nidle 15\n"
    cast = "hold LeftMouse 24\nidle 53\n"
    short = (
        "hold Right 43\nidle 16\nhold Up 49\nidle 16\nhold Left 43\nidle 16\n"
        + advance * 5
        + "hold Right 43\nidle 18\nhold Up 31\nidle 20\nhold Left 43\nidle 20\n"
        "hold Up 55\nidle 86\nhold Left 43\nidle 20\nhold LeftMouse 48\nidle 168\n"
        "hold Left 16\nidle 10\nhold Up 74\nidle 24\nhold Right 59\nidle 14\n"
        + (cast + "hold Up 27\nidle 15\n") * 4
        + "hold Right 15\nidle 8\nhold Up 90\nidle 6\nhold Left 58\nidle 6\n"
        "hold LeftMouse 30\nidle 28\nhold Left 15\nidle 108\nhold Up 90\nidle 5\n"
        "hold Right 58\nidle 3\nhold LeftMouse 24\nidle 116\naxis MouseY -6\nidle 2\n"
        "hold LeftMouse 14\nidle 125\nhold Up 230\nidle 103\n"
    )
    # Recover a frog on the way back. Send the tall block across the
    # third row, move up four rows, then push it east and north.
    tall = (
        "hold Right 64\nidle 12\nhold Up 204\nidle 18\nhold Right 22\nidle 13\n"
        "hold Up 155\nidle 15\nhold Right 43\nidle 14\nhold Up 32\nidle 16\n"
        "hold Right 43\nidle 12\n" + cast * 5
        + "hold Right 6\nidle 14\nhold Up 135\nidle 15\nhold Left 50\nidle 15\n" + cast * 3
        + "hold Up 38\nidle 53\n"
        "hold Left 12\nidle 4\nhold Up 108\nidle 12\nhold Right 55\nidle 12\n" + cast * 4
        + "hold Left 5\nidle 5\nhold Up 176\nidle 10\nhold Right 48\nidle 10\n" + cast
        + "hold Right 13\nidle 8\nhold Up 81\nidle 10\nhold Left 56\nidle 10\n" + cast * 2
    )
    # Mount both blocks and the ledge, then collect the two frogs
    # along the left wall before walking through the last book.
    climb = (
        "hold Left 43\nidle 14\nhold Up 62\nidle 14\nhold Right 43\nidle 13\n"
        "hold Up 125\nidle 72\nhold Right 38\nidle 2\nhold Up 97\nidle 70\n"
        "hold Left 43\nhold Up 245\nidle 550\nhold Up 215\nidle 18\n"
        "hold Left 22\nidle 14\nhold Up 49\nidle 22\nhold Right 33\nidle 14\n"
        "hold Up 45\nidle 19\nhold Right 38\nidle 15\nhold Up 78\nidle 240\n"
    )
    return approach + short + tall + climb, keys


def block_chamber(binary, root, files):
    route, keys = block_route()
    positions = {
        150: ("PlayerWalking", (-2080, 1361, -115)),
        350: ("PlayerWalking", (-2302, 1142, -72)),
        444: ("PlayerWalking", (-2439, 1036, -180)),
        604: ("PlayerWalking", (-2432, 628, -212)),
        799: ("PlayerWalking", (-2165, 324, -212)),
        945: ("PlayerWalking", (-1948, 225, -173)),
        1140: ("PlayerWalking", (-1542, 205, -211)),
        1800: ("None", (-1536, -431, -212)),
        3670: ("Hit", (-1305, -814, -228)),
        3930: ("PlayerWalking", (-1305, -825, -169)),
        5350: ("PlayerWalking", (-1585, -1075, -158)),
        5470: ("PlayerWalking", (-1585, -1075, -156)),
        5560: ("Hit", (-1585, -1177, -174)),
        5730: ("MountFinish", (-1585, -1367, -203)),
        5810: ("MountFinish", (-1585, -1385, -136)),
        5910: ("PlayerWalking", (-1585, -1388, -132)),
        6100: ("PlayerWalking", (-1208, -1015, -212)),
        6120: ("PlayerWalking", (-1160, -968, -212)),
        7290: ("Hit", (-1076, -850, -212)),
        8960: ("MountFinish", (-1616, -1361, -211)),
        9080: ("PlayerWalking", (-1616, -1382, -132)),
        9210: ("MountFinish", (-1451, -1404, -66)),
        9270: ("PlayerWalking", (-1436, -1413, -36)),
        9420: ("MountFinish", (-1436, -1559, -4)),
        9490: ("PlayerWalking", (-1438, -1575, 32)),
        10100: ("PlayerWalking", (-1438, -1614, 39)),
        10428: ("PlayerWalking", (-1759, -2073, 45)),
        10444: ("PlayerWalking", (-1768, -2077, 45)),
        10524: ("PlayerWalking", (-1766, -2137, 45)),
        10540: ("PlayerWalking", (-1764, -2190, 45)),
        10680: ("PlayerWalking", (-1582, -2233, 45)),
        10684: ("PlayerWalking", (-1568, -2235, 45)),
        10900: ("PlayerWalking", (-1524, -2241, 45)),
    }
    short = {
        2700: (-1392, -560), 3300: (-1392, -944), 3650: (-1392, -848), 3900: (-1488, -848),
        4340: (-1488, -944), 4460: (-1488, -1040), 4550: (-1488, -1136), 4700: (-1488, -1232),
        5000: (-1584, -1232), 5320: (-1584, -1328),
    }
    tall = {
        6120: (-1200, -560), 6850: (-1200, -848), 7180: (-1200, -848), 7290: (-1328, -848),
        7460: (-1488, -848), 7850: (-1488, -1027), 8200: (-1488, -1232), 8450: (-1392, -1232),
        8660: (-1392, -1384),
    }
    boss = {
        1800: "CutTalking", 2700: "stateShootHarry", 3300: "stateShootBlock",
        3650: "stateShootHarry", 4460: "stateShootBlock", 4910: "stateShootHarry",
        5350: "stateShootHarry", 7180: "stateShootHarry", 8000: "stateShootBlock",
        8330: "stateShootHarry", 8900: "stateShootHarry", 9500: "CutMovingTo",
        9570: "CutTalking", 10100: "CutIdle",
    }
    targets = [None if n == "-" else f"GridMover{n}"
               for n in "-5-555-5-5--55-55-5-5-5-----44-444-4-44---4444-4-4-4--"]
    work, saved, records = final_book(
        binary, root, files, route, positions, 3, 10684, targets=targets, keys=keys,
        extra=short.keys() | tall.keys() | boss.keys() | {5470, 8790})
    for step, actors in records.items():
        if step in boss and actors["save0.BossQuirrelFlip0"]["state"] != boss[step]:
            raise RuntimeError(f"Unexpected Quirrell action at {step} in {work}")
        for index, moves, end, final_xy in (
            (5, short, 5470, (-1584, -1424)), (4, tall, 8790, (-1392, -1424))
        ):
            expected = final_xy if step >= end else moves.get(step)
            if expected and xyz(actors[f"save0.GridMover{index}"])[:2] != expected:
                raise RuntimeError(f"Wrong block {index} at {step} in {work}")
        if step >= 10100:
            frogs = {i for i in range(6) if f"save0.ChocolateFrog{i}" in actors}
            expected = {1, 3, 5} | ({4} if step < 10444 else set()) | ({2} if step <= 10524 else set())
            if frogs != expected:
                raise RuntimeError(f"Unexpected recovery items at {step} in {work}")
    if (records[6100]["save0.ChocolateFrog0"]["state"] != "PickingUp"
            or "save0.ChocolateFrog0" in records[6120]
            or records[10428]["save0.ChocolateFrog4"]["state"] != "PickingUp"
            or records[10524]["save0.ChocolateFrog2"]["state"] != "PickingUp"):
        raise RuntimeError(f"Failed to recover health in the block chamber in {work}")
    return saved
