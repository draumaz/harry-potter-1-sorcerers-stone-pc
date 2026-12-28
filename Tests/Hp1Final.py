"""Play the final chambers through the original occupied slot."""

from Hp1Flipendo import from_menu
from Hp1FlyKeys import check_chess_save
from Hp1Potions import xyz


def final_book(binary, root, files, route, positions, book, collected, *,
               targets=(), extra=(), drag=(), keys=None, confirm_delay=160):
    offset = 2124
    ticks = [offset + step for step in sorted(positions.keys() | set(extra))]
    work, saved, samples = from_menu(
        binary, root, files, route, ticks, ticks, ticks[-1] + 10, targets, (49, 3, 217, -1),
        pawn="Harry save0.Harry1", map_metadata=b"\x0bLEV5_FINAL\0", same_info=True, drag=drag,
        keys=keys, confirm_delay=confirm_delay)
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
    # Aim past the front bottles from the right on rounds one and two.
    # Return to the middle for three and four, then go farther right to
    # keep the last projectile clear of the decoy in front of the potion.
    back_row = "axis MouseY 6\nidle 16\nhold LeftMouse 115\n"
    route = (
        "hold Left 51\nidle 25\nhold Up 93\nidle 25\nhold Right 9\nidle 25\n"
        "hold Up 198\nidle 1530\nhold Right 43\nidle 9\nhold Up 31\nidle 13\n"
        "hold Left 56\nidle 23\n" + back_row
        + "idle 1044\nhold Right 14\nidle 16\n" + back_row
        + "idle 1207\nhold Left 44\nidle 14\nhold Up 35\nidle 20\n"
        "hold Right 27\nidle 13\nhold LeftMouse 66\n"
        "idle 1123\nhold Right 28\nidle 11\n" + back_row
        + "idle 1148\nhold Right 31\nidle 9\nhold Up 63\nidle 13\n"
        "hold Left 57\nidle 14\n" + back_row
        + "idle 1300\nhold Right 43\nidle 18\nhold Up 60\nidle 20\n"
        "hold Left 43\nidle 18\nhold Up 111\nidle 18\nhold Left 43\nidle 18\n"
        "hold Up 60\nidle 18\nhold Right 43\nidle 18\nhold Up 177\nidle 18\n"
        "hold Left 43\nidle 18\nhold Up 199\nidle 800\n"
        "hold Left 84\nidle 20\nhold Up 83\nidle 20\nhold Right 23\nidle 18\n"
        "hold Up 67\nidle 18\nhold Right 4\nidle 18\nhold Up 88\nidle 230\n"
    )
    # The press consumes one tick. Sweep vertically on four casts, delaying
    # the second sweep by 15 ticks. Keep the cursor still for the front row.
    sweep = [(0, 1)] * 32 + [(0, -2)] * 45
    early = sweep + [(0, 0)] * 37
    late = [(0, 0)] * 15 + sweep + [(0, 0)] * 22
    drag = early + late + [(0, 0)] * 65 + early + early
    shuffles = (1440, 2490, 3720, 5120, 6450)
    aim = {
        2426: ((-1039, 1753, -2), (-1037, 1756, -4)),
        3640: ((-930, 1736, -1), (-930, 1740, -4)),
        5060: ((-1097, 1849, -2), (-1095, 1852, -4)),
        6370: ((-930, 1726, -9), (-932, 1730, -12)),
        7862: ((-925, 1794, -2), (-923, 1798, -4)),
    }
    positions = {
        570: ("CutMovingTo", (-976, 2069, -6)),
        2100: ("PlayerWalking", (-1023, 1941, -20)),
        3480: ("PlayerWalking", (-938, 1942, -20)),
        4770: ("PlayerWalking", (-938, 1942, -20)),
        6220: ("PlayerWalking", (-1036, 1942, -20)),
        7550: ("PlayerWalking", (-1036, 1942, -20)),
        7890: ("CutIdleing", (-845, 1945, -20)),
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
    # A correct lock can still send the spell into a nearer bottle.
    text = (work / "menu.log").read_text(encoding="utf-8", errors="replace")
    impacts = [line.removeprefix("Spell ProcessTouch:") for line in text.splitlines()
               if line.startswith("Spell ProcessTouch:")]
    if impacts != ["save0.MagicPotionBottle0"] * 5:
        raise RuntimeError(f"Unexpected potion impacts {impacts} in {work}")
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
    for tick in (2439, 2638, 2858, 3056, 6159, 7436, 7558, 7664, 7722, 7825, 11024, 11231, 11449):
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
        "hold Up 90\nidle 12\nhold Left 43\nidle 20\nhold LeftMouse 24\nidle 6\n"
        "hold Left 16\nidle 10\nhold Up 84\nidle 24\nhold Right 59\nidle 229\n"
        + (cast + "hold Up 19\nidle 23\n") * 4
        + "hold Right 15\nidle 8\nhold Up 90\nidle 6\nhold Left 58\nidle 6\n"
        "hold LeftMouse 30\nidle 28\nhold Left 15\nidle 108\nhold Up 87\nidle 8\n"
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
        "hold Left 10\nidle 4\nhold Up 93\nidle 27\nhold Right 53\nidle 16\n" + cast * 3
        + "hold LeftMouse 24\nidle 18\nhold Left 5\nidle 5\nhold Up 176\nidle 10\n"
        "hold Right 48\nidle 10\nhold LeftMouse 24\nidle 88\n"
        + "hold Right 13\nidle 8\nhold Up 81\nidle 10\nhold Left 56\nidle 10\n" + cast * 2
    )
    # Mount both blocks and the ledge, then collect the two frogs
    # along the left wall before walking through the last book.
    climb = (
        "hold Left 43\nidle 14\nhold Up 62\nidle 14\nhold Right 43\nidle 13\n"
        "hold Up 125\nidle 72\nhold Right 38\nidle 2\nhold Up 97\nidle 70\n"
        "hold Left 43\nhold Up 245\nidle 550\nhold Up 215\nidle 197\n"
        "hold Right 63\nidle 16\nhold Up 98\nidle 232\n"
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
        3670: ("PlayerWalking", (-1305, -849, -228)),
        3930: ("PlayerWalking", (-1496, -801, -212)),
        4048: ("PlayerWalking", (-1497, -801, -173)),
        4352: ("Hit", (-1497, -853, -228)),
        4380: ("Hit", (-1497, -841, -228)),
        5350: ("PlayerWalking", (-1594, -1089, -158)),
        5470: ("PlayerWalking", (-1594, -1089, -156)),
        5560: ("PlayerWalking", (-1594, -1203, -176)),
        5612: ("MountFinish", (-1594, -1359, -228)),
        5730: ("MountFinish", (-1581, -1374, -157)),
        5810: ("PlayerWalking", (-1594, -1388, -132)),
        5910: ("PlayerWalking", (-1594, -1388, -132)),
        6100: ("PlayerWalking", (-1217, -1015, -212)),
        6120: ("PlayerWalking", (-1169, -968, -212)),
        6796: ("Hit", (-1225, -403, -212)),
        6812: ("Hit", (-1225, -392, -212)),
        7290: ("playeraiming", (-1117, -808, -212)),
        8960: ("Mounting", (-1553, -1361, -214)),
        8980: ("MountFinish", (-1553, -1362, -186)),
        9080: ("PlayerWalking", (-1553, -1382, -132)),
        9210: ("MountFinish", (-1449, -1434, -69)),
        9270: ("PlayerWalking", (-1434, -1438, -36)),
        9420: ("MountFinish", (-1385, -1557, -13)),
        9490: ("MountFinish", (-1385, -1573, 32)),
        9500: ("PlayerWalking", (-1385, -1577, 32)),
        10100: ("PlayerWalking", (-1385, -1746, 44)),
        10260: ("PlayerWalking", (-1758, -2054, 44)),
        10269: ("PlayerWalking", (-1781, -2073, 44)),
        10311: ("PlayerWalking", (-1809, -2157, 44)),
        10323: ("PlayerWalking", (-1818, -2176, 44)),
        10428: ("PlayerWalking", (-1822, -2182, 44)),
        10444: ("PlayerWalking", (-1822, -2182, 44)),
        10524: ("PlayerWalking", (-1822, -2182, 44)),
        10540: ("PlayerWalking", (-1822, -2182, 44)),
        10680: ("PlayerWalking", (-1585, -2215, 44)),
        10681: ("PlayerWalking", (-1581, -2215, 44)),
        10684: ("PlayerWalking", (-1572, -2217, 44)),
        10900: ("PlayerWalking", (-1517, -2224, 44)),
    }
    short = {
        2700: (-1392, -560), 2912: (-1392, -656), 3170: (-1392, -752), 3300: (-1392, -848),
        3440: (-1392, -944), 3650: (-1392, -944), 3810: (-1430, -944), 3900: (-1488, -944),
        4340: (-1488, -1040), 4460: (-1488, -1040), 4550: (-1488, -1136), 4700: (-1488, -1232),
        5000: (-1584, -1232), 5320: (-1584, -1328),
    }
    tall = {
        6120: (-1200, -560), 6656: (-1200, -669), 6850: (-1200, -848), 7180: (-1200, -848),
        7290: (-1330, -848), 7336: (-1392, -848), 7460: (-1488, -848), 7850: (-1488, -1027),
        8200: (-1488, -1232), 8280: (-1435, -1232), 8450: (-1392, -1232), 8660: (-1392, -1374),
        8700: (-1392, -1424),
    }
    boss = {
        1800: "CutTalking", 2700: "statePause", 2970: "stateShootBlock", 3300: "statePause",
        3440: "stateShootHarry", 3650: "stateShootHarry", 4352: "stateShootHarry",
        4460: "statePause", 4910: "stateShootHarry", 5350: "statePause", 5470: "stateShootHarry",
        6970: "stateShootHarry", 7180: "statePause", 7460: "stateShootBlock",
        7850: "stateShootBlock", 8000: "stateShootHarry", 8330: "stateShootHarry",
        8660: "stateShootBlock", 8900: "stateShootHarry", 9500: "CutMovingTo",
        9570: "CutTalking", 10100: "CutIdle",
    }
    # Check the reticle on each block four steps after pressing the button.
    # Two attacks interrupt the cast after lock-on but before release.
    locks = {
        2819: (-1392, -537, -232), 2940: (-1392, -632, -224), 3061: (-1392, -632, -224),
        3182: (-1392, -728, -224), 3303: (-1392, -824, -224), 3769: (-1368, -944, -229),
        4225: (-1488, -920, -229), 4346: (-1488, -1016, -224), 4467: (-1488, -1016, -224),
        4588: (-1488, -1112, -224), 4895: (-1464, -1232, -228), 5236: (-1584, -1208, -224),
        5380: (-1584, -1304, -226), 6524: (-1201, -536, -181), 6602: (-1201, -619, -182),
        6680: (-1201, -699, -182), 6758: (-1201, -774, -182), 6836: (-1201, -824, -176),
        7152: (-1177, -849, -183), 7230: (-1266, -849, -183), 7308: (-1348, -849, -183),
        7684: (-1488, -824, -181), 7762: (-1488, -904, -181), 7840: (-1488, -983, -181),
        7918: (-1488, -1060, -181), 8218: (-1512, -1232, -177), 8512: (-1392, -1208, -181),
        8590: (-1392, -1289, -181),
    }
    targets = [None if n == "-" else f"GridMover{n}"
               for n in "5-5555--5------5-5-5--5-----55--------44-44-444-44-44-4-44----"]
    # Confirm the occupied slot ten ticks earlier. The total menu time and
    # the four opening jumps stay fixed.
    work, saved, records = final_book(
        binary, root, files, route, positions, 3, 10681, targets=targets, keys=keys,
        confirm_delay=150, extra=short.keys() | tall.keys() | boss.keys() | locks.keys() | {8790})
    for index, (step, target) in enumerate(locks.items()):
        actors = records[step]
        if (actors["save0.Harry1"]["state"] != "playeraiming"
                or xyz(actors[f"save0.Target{index}"]) != target):
            raise RuntimeError(f"Wrong block lock at {step} in {work}")
    sounds = (work / "menu.log").read_text(encoding="utf-8", errors="replace").splitlines()
    for sound, count in (("spell_targetloop", 28), ("flipendo_block_move", 28), ("pickup_frog", 3)):
        if sounds.count(f"Playing sound {sound}") != count:
            raise RuntimeError(f"Unexpected {sound} count in {work}")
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
            expected = {1, 3, 5} | ({4} if step < 10269 else set()) | ({2} if step <= 10311 else set())
            if frogs != expected:
                raise RuntimeError(f"Unexpected recovery items at {step} in {work}")
    if (records[6100]["save0.ChocolateFrog0"]["state"] != "PickingUp"
            or "save0.ChocolateFrog0" in records[6120]
            or records[10260]["save0.ChocolateFrog4"]["state"] != "PickingUp"
            or records[10311]["save0.ChocolateFrog2"]["state"] != "PickingUp"):
        raise RuntimeError(f"Failed to recover health in the block chamber in {work}")
    return saved
