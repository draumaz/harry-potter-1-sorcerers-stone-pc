"""Play the final chambers through the original occupied slot."""

from Hp1Flipendo import from_menu
from Hp1FlyKeys import check_chess_save
from Hp1Potions import xyz


def final_book(binary, root, files, route, positions, book, collected, *, targets=(), extra=(), drag=()):
    offset = 2124
    ticks = [offset + step for step in sorted(positions.keys() | set(extra))]
    work, saved, samples = from_menu(
        binary, root, files, route, ticks, ticks, ticks[-1] + 10, targets, (49, 3, 217, -1),
        pawn="Harry save0.Harry1", map_metadata=b"\x0bLEV5_FINAL\0", same_info=True, drag=drag)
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
    # Step to the left for a clear line past the decoys, then cross to the
    # right for the final two back-row casts. A lock alone cannot verify a hit.
    back_row = "axis MouseY 6\nidle 16\nhold LeftMouse 115\n"
    route = (
        "hold Left 51\nidle 25\nhold Up 93\nidle 25\nhold Right 9\nidle 25\n"
        "hold Up 198\nidle 1550\nhold Left 43\nidle 14\nhold Up 21\nidle 18\n"
        "hold Right 43\nidle 16\n"
        + back_row + "idle 1100\n" + back_row
        + "idle 1160\nhold Right 8\nidle 18\nhold LeftMouse 66\nidle 1210\n"
        "hold Right 34\nidle 14\nhold Up 44\nidle 18\nhold Left 42\nidle 16\n"
        + back_row + "idle 1270\n" + back_row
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
    drag = sweep * 2 + [(0, 0)] * 65 + sweep * 2
    shuffles = (1440, 2483, 3716, 4969, 6505)
    aim = {
        2426: ((-1070, 1767, -2), (-1070, 1771, -4)),
        3660: ((-1070, 1769, -2), (-1070, 1773, -4)),
        4890: ((-1034, 1818, -2), (-1036, 1822, -4)),
        6428: ((-946, 1768, -2), (-946, 1772, -4)),
        7830: ((-947, 1768, -2), (-947, 1772, -4)),
    }
    positions = {
        570: ("CutMovingTo", (-976, 2069, -6)),
        2100: ("PlayerWalking", (-1023, 1941, -20)),
        3480: ("PlayerWalking", (-1072, 1941, -20)),
        4770: ("PlayerWalking", (-1072, 1941, -20)),
        6060: ("PlayerWalking", (-1072, 1941, -20)),
        7630: ("PlayerWalking", (-944, 1938, -20)),
        7890: ("CutIdleing", (-944, 1938, -20)),
        9150: ("PlayerWalking", (-1023, 1941, -20)),
        9500: ("PlayerWalking", (-843, 1600, -20)),
        9850: ("PlayerWalking", (-1026, 1169, 45)),
        10100: ("CutIdleing", (-1433, 1035, 29)),
        10800: ("PlayerWalking", (-1637, 908, -20)),
        11150: ("PlayerWalking", (-1680, 1134, -34)),
        11250: ("PlayerWalking", (-1754, 1205, -49)),
        11390: ("PlayerWalking", (-2025, 1338, -115)),
        11410: ("PlayerWalking", (-2086, 1363, -115)),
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
