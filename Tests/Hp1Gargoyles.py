"""Follow the original HP1 campaign slot across the Lumos platforms."""

import sys
from pathlib import Path

from Hp1Campaign import checkpoints, select_first_slot
from Hp1Flipendo import from_menu
from Hp1Menu import run
from Hp1Lumos import lumos


def check_stars(work, count):
    from smoke_maps import _read_package
    from spell_interaction_audit import active_exports, overrides

    path, = (work / "Home").rglob("Save/Save0.usa")
    raw, package = _read_package(path, path.name, hp1=True)
    player, = (e for e in active_exports(raw, package, path.name)
               if e["class_path"].casefold() == "harrypotter.harry")
    values = overrides(raw, package, path.name, player, hp1_save=True)
    if (player["object_path"] != "Save0.Harry3" or values.get(("numStars", 0)) != count
            or values.get(("numHousePointsHarry", 0)) != 205):
        raise RuntimeError(f"Unexpected saved player or star total in {work}")


def advance(binary, root, files, route, steps, limit, targets, stars, *, same_info=False):
    offset = 2124
    ticks = [offset + step for step in sorted(steps)]
    work, saved, samples = from_menu(
        binary, root, files, route, ticks, ticks, offset + limit, targets,
        (0, stars, 205, -1), same_info=same_info, pawn="Harry save0.Harry3",
        map_metadata=b"\x0bLEV3_LUMOS\0")
    check_stars(work, stars)
    return work, saved, {tick - offset: row for tick, row in samples.items()}


def check_crossing(work, step, actors, positions, states, gargoyles, stars, book, consumed):
    if step in positions or step in states:
        player = actors["save0.Harry3"]
        xyz = tuple(round(v / 1024) for v in player["location"])
        if (player["state"] != states.get(step, "PlayerWalking")
                or (step in positions and xyz != positions[step])):
            raise RuntimeError(f"Unexpected platform crossing at {step} in {work}")
    for i, activation in gargoyles:
        if (actors[f"save0.gargoyle{i}"]["state"] == "Green") != (step >= activation):
            raise RuntimeError(f"Unexpected gargoyle {i} state at {step} in {work}")
    for i, pickup, gone in stars:
        star = actors.get(f"save0.Star{i}")
        if (star is None) != (step >= gone) or (step == pickup and star["state"] != "pickupstar"):
            raise RuntimeError(f"Wrong star {i} pickup at {step} in {work}")
    if ("save0.savepoint0" in actors) != (book == 0 and step < consumed):
        raise RuntimeError(f"Wrong first book lifetime at {step} in {work}")
    if book == 1 and ("save0.savepoint1" in actors) != (step < consumed):
        raise RuntimeError(f"Wrong second book lifetime at {step} in {work}")


def first_book(binary, root, files):
    # Light the first bridge. Open both passages, raise the center
    # platform from the west and then climb the four eastern platforms.
    hall = ("idle 1598\nhold Left 30\nidle 28\nhold LeftMouse 60\nidle 856\nhold Right 2\nidle 23\n"
            "hold Up 228\nidle 117\nhold Up 228\nidle 58\nhold Right 19\nidle 25\n"
            "hold LeftMouse 62\nidle 395\nhold Left 35\nidle 22\nhold LeftMouse 62\nidle 398\n"
            "hold Left 26\nidle 23\nhold Up 131\nidle 59\nhold Right 43\nidle 25\nhold Up 97\n"
            "idle 76\nhold Left 43\nidle 23\nhold LeftMouse 64\nidle 686\nhold Left 43\nidle 24\n"
            "hold Up 96\nidle 48\nhold Left 43\nidle 22\nhold Up 280\nidle 54\nhold Left 42\n"
            "idle 22\nhold Up 97\nidle 43\nhold Right 42\nidle 23\nhold Up 123\nidle 50\n"
            "hold LeftMouse 61\nidle 893\n")
    # Finish each ledge grab before turning. Cross back above the
    # switches and take the second star on the way to the book.
    crossing = ("hold Left 20\nidle 25\nhold Up 14\npress Ctrl\nhold Up 54\nidle 83\n"
                "hold Right 67\nidle 27\nhold Up 24\npress Ctrl\nhold Up 60\nidle 153\nhold Up 22\n"
                "idle 41\nhold Right 43\nidle 29\nhold Up 25\npress Ctrl\nhold Up 58\nidle 162\n"
                "hold Up 22\nidle 42\nhold Right 43\nidle 28\nhold Up 25\npress Ctrl\nhold Up 59\n"
                "idle 167\nhold Up 38\nidle 51\nhold Right 16\nidle 28\nhold Up 11\npress Ctrl\n"
                "hold Up 63\nidle 96\nhold Left 16\nidle 23\nhold Up 181\nidle 135\nhold Up 83\n"
                "press Ctrl\nhold Up 73\nidle 124\nhold Up 163\nidle 68\nhold Left 43\nidle 24\n"
                "hold Up 239\nidle 58\nhold Left 43\nidle 25\nhold Up 47\nidle 487\n")
    positions = {
        126: (-33, 2613, -84), 255: (9, 2285, -84), 1662: (-176, 1904, -84),
        1863: (-176, 1904, -84), 2097: (-10, 1760, -83), 2293: (32, 1724, -84),
        2734: (32, 1724, -84), 2935: (17, 1287, -84), 3048: (7, 982, -84),
        3412: (-19, 241, -84), 4686: (-438, 243, -84), 4929: (-437, -62, -84),
        5701: (-437, -62, -84), 6361: (482, 219, -84), 6567: (484, -86, -84),
        6807: (876, -95, -84), 7415: (1089, -42, -84), 7625: (1089, -42, -84),
        7963: (933, -166, -36), 8257: (1126, -169, 28), 8630: (1176, 22, 92),
        9032: (986, 72, 156), 9386: (703, -44, 196), 9723: (123, -44, 172),
        9916: (-382, -44, 205), 10461: (-902, 357, 173), 11319: (-760, 733, 173),
    }
    states = {126: "CutMovingTo", 255: "CutIdleing", 1863: "playeraiming",
              2097: "CutMovingTo", 2293: "CutIdleing", 7415: "CutAnimating"}
    states.update(dict.fromkeys((8146, 8523, 8898, 9608), "FallingMount"))
    states.update(dict.fromkeys((8161, 8536, 8937, 9635), "MountFinish"))
    platforms = {
        126: {5: -848, 4: -319}, 2131: {5: -144}, 5412: {4: 113},
        7002: {3: -177, 13: -177, 14: 912, 2: 912},
        7274: {3: -105, 13: -48, 14: 123, 2: 181},
        7290: {3: -97, 13: -33, 14: 32, 2: 96},
    }
    panels = {3648: (34, 47, 7), 3752: (34, 47, 196), 3806: (34, 47, 260),
              4156: (33, 46, 3), 4256: (33, 46, 175), 4342: (33, 46, 260)}
    steps = (positions.keys() | states.keys() | platforms.keys() | panels.keys()
             | {1963, 2983, 5118, 9882, 10742, 10754})
    targets = tuple(f"spellTrigger{i}" for i in (2, 3, 4, 5, 1))
    work, saved, samples = advance(binary, root, files, hall + crossing, steps, 11322, targets, 2)
    for step, actors in samples.items():
        check_crossing(work, step, actors, positions, states,
                       ((8, 1963), (4, 5118), (7, 7002)), ((7, 2935, 2983), (4, 9882, 9916)),
                       book=0, consumed=10754)
        for i, height in platforms.get(step, {}).items():
            if round(actors[f"save0.LumosPlatform{i}"]["location"][2] / 1024) != height:
                raise RuntimeError(f"Wrong platform {i} height at {step} in {work}")
        if step in panels:
            first, second, height = panels[step]
            for i in (first, second):
                if round(actors[f"save0.Mover{i}"]["location"][2] / 1024) != height:
                    raise RuntimeError(f"Wrong door {i} height at {step} in {work}")
    return saved


def second_book(binary, root, files):
    # Cross the first three platforms. Move the block across the room
    # onto its switch, activate the gargoyle and ride the moving lift.
    bridge = ("idle 46\nhold Right 85\nidle 21\nhold Up 42\nidle 48\nhold Left 42\nidle 28\n"
              "hold LeftMouse 60\nidle 680\nhold Left 43\nidle 23\nhold Up 63\npress Ctrl\n"
              "hold Up 78\nidle 123\nhold Up 50\npress Ctrl\nhold Up 78\nidle 132\nhold Up 53\n"
              "press Ctrl\nhold Up 78\nidle 184\naxis MouseY 13\nidle 6\nhold LeftMouse 61\n"
              "idle 275\nhold Up 50\nidle 54\nhold Right 43\nidle 24\nhold Up 18\npress Ctrl\n"
              "hold Up 64\nidle 189\nhold Up 95\nidle 98\nhold Left 43\nidle 23\nhold Up 277\n"
              "idle 66\nhold Right 43\nidle 22\nhold Up 265\nidle 123\n")
    weight = ("hold Left 17\nidle 22\naxis MouseY -5\nidle 28\nhold LeftMouse 168\nidle 230\n"
              "hold Right 114\nidle 201\npress LeftMouse\nidle 475\nhold Left 19\nidle 24\n"
              "hold Up 105\nidle 61\nhold LeftMouse 60\nidle 838\n")
    lift = ("hold Left 85\nidle 32\nhold Up 362\nidle 46\nhold Right 43\nidle 194\nhold Up 111\n"
            "idle 340\nhold Up 64\nidle 43\nhold Right 43\nidle 25\nhold Up 148\nidle 81\n")
    # Cross the gap from the west. The eastern switch opens the way
    # back to the high platform and the arch above the previous room.
    west = ("hold Up 59\nidle 43\nhold Right 43\nidle 25\nhold Up 300\nidle 45\nhold Left 43\n"
            "idle 24\nhold Up 119\nidle 49\nhold Right 43\nidle 27\nhold LeftMouse 62\nidle 857\n")
    east = ("hold Left 86\nidle 29\nhold Up 76\npress Ctrl\nhold Up 64\nidle 152\nhold Up 26\n"
            "press Ctrl\nhold Up 101\nidle 143\nhold LeftMouse 60\nidle 869\n")
    gate = ("hold Up 67\nidle 54\nhold Left 30\nidle 21\naxis MouseY 11\nidle 18\n"
            "hold LeftMouse 61\nidle 330\nhold Left 56\nidle 21\nhold Up 48\nidle 48\n"
            "hold Right 43\nidle 24\nhold Up 126\nidle 47\nhold Left 43\nidle 22\nhold Up 289\n"
            "idle 43\nhold Right 43\nidle 24\nhold Up 191\nidle 55\nhold Right 43\nidle 24\n"
            "hold Up 21\npress Ctrl\nhold Up 79\nidle 260\n")
    arch = ("hold Up 76\nidle 55\nhold Left 43\nidle 25\nhold Up 25\npress Ctrl\nhold Up 75\n"
            "idle 155\nhold Up 61\nidle 58\nhold Right 43\nidle 23\nhold Up 94\nidle 64\n"
            "hold Left 32\nidle 24\nhold Up 145\nidle 54\nhold Right 32\nidle 23\nhold Up 48\n"
            "idle 485\n")
    route = bridge + weight + lift + west + east + gate + arch
    positions = {
        126: (-777, 733, 173), 523: (-898, 737, 173), 678: (-898, 737, 172),
        1400: (-657, 733, 227), 1675: (-241, 730, 220), 1950: (181, 730, 202),
        2131: (296, 730, 173), 2734: (443, 848, 230), 2970: (442, 990, 172),
        4064: (1338, 2143, 172), 5644: (1351, 2474, 172), 6937: (1329, 1286, 172),
        7305: (1680, 1283, 182), 7472: (1680, 1283, 309), 7612: (1683, 1282, 422),
        7850: (1876, 1464, 428), 9021: (896, 2306, 428), 10091: (1349, 2301, 428),
        10266: (1621, 2298, 428), 10724: (1759, 2297, 428), 11497: (1964, 2295, 428),
        12300: (1818, 2015, 428), 13253: (1089, 1301, 354), 13355: (1110, 1301, 428),
        13765: (1344, 1207, 474), 13806: (1343, 1068, 434), 14677: (1891, 367, 428),
        15264: (1956, 367, 428),
    }
    states = {523: "playeraiming", 678: "CutIdleing", 2222: "playeraiming",
              4140: "playeraiming", 4402: "wingspell", 4684: "wingspell",
              4811: "PlayerWalking", 5644: "CutIdleing", 8850: "playeraiming",
              9021: "CutIdleing", 10455: "playeraiming", 10724: "CutIdleing",
              11578: "playeraiming", 13253: "FallingMount"}
    states.update(dict.fromkeys((1458, 1713, 1980, 13298), "MountFinish"))
    block = {4064: (1566, 2473, 153), 4402: (1555, 2457, 253), 4585: (1325, 2436, 253),
             4684: (1136, 2416, 253), 4840: (1166, 2479, 186), 4875: (1166, 2479, 171)}
    heights = {
        126: {"Mover26": 272, "Mover19": 256, "Mover32": 144, "Mover20": 1312,
              "Mover24": 1296, "Mover25": 512, "LumosPlatform9": 1322, "LumosPlatform10": 1297},
        649: {f"LumosPlatform{i}": -319 for i in (6, 7, 8)},
        858: {f"LumosPlatform{i}": 113 for i in (6, 7, 8)},
        2508: {"Mover26": 392}, 2559: {"Mover26": 464},
        4840: {"Mover32": 136}, 4875: {"Mover32": 120}, 4951: {"Mover19": 417},
        5012: {"Mover19": 496}, 7305: {"LoopMover3": 122}, 7472: {"LoopMover3": 248},
        7612: {"LoopMover3": 361}, 9300: {"Mover20": 359, "LumosPlatform9": 369},
        10908: {"Mover24": 368, "LumosPlatform10": 369},
        11745: {"Mover25": 567}, 11846: {"Mover25": 768},
    }
    steps = (positions.keys() | states.keys() | block.keys() | heights.keys()
             | {2767, 10640, 13826, 14689})
    targets = ("spellTrigger6", "spellTrigger18", "WingardiumBlock13", *([None] * 24),
               "spellTrigger8", "spellTrigger17", "spellTrigger10", "spellTrigger11")
    work, saved, samples = advance(binary, root, files, route, steps, 15267, targets, 4)
    for step, actors in samples.items():
        def location(name):
            return tuple(round(v / 1024) for v in actors[f"save0.{name}"]["location"])

        check_crossing(work, step, actors, positions, states,
                       ((3, 649), (9, 5644), (6, 9021), (5, 10640)),
                       ((6, 2734, 2767), (8, 13806, 13826)), book=1, consumed=14689)
        if step in block and location("WingardiumBlock13") != block[step]:
            raise RuntimeError(f"Wrong levitation at {step} in {work}")
        for name, height in heights.get(step, {}).items():
            if location(name)[2] != height:
                raise RuntimeError(f"Wrong {name} height at {step} in {work}")
    return saved


def encounter_loss(binary, root, files):
    # Take the star, then stay in the room. Death must restore the
    # same occupied slot automatically, including the uncollected star.
    offset = 2124
    states = {126: "PlayerWalking", 497: "PlayerWalking", 523: "CutIdleing",
              635: "Hit", 715: "PlayerWalking", 858: "PlayerWalking", 883: "Hit",
              1863: "PlayerWalking", 1940: "Hit", 1980: "Hit", 2180: "PlayerWalking",
              2220: "stateDead", 2300: "stateDead", 2380: "stateDead",
              2420: "PlayerWalking", 3136: "PlayerWalking", 4587: "PlayerWalking"}
    ticks = [offset + step for step in states]
    route = "idle 59\nhold Up 247\nidle 4180\n"
    work, text = run(binary, root, "startup", select_first_slot() + route, offset + 4590,
                     audio=True, size=(640, 480), render_rate=60, checkpoints=ticks,
                     slot_files=files, progress_frames=6, capture=ticks, timeout=1000)
    if (text.count("ChangePage Transient.FESlotPage") != 1
            or text.count("Browse: save0.usa") != 2 or text.count("LoadMap: save0.usa") != 2
            or text.count("Possessed PlayerPawn: Harry save0.Harry3") != 2
            or "Saving game... filename:" in text or "ChangePage Transient.FEStoryBookPage" in text
            or "The Target is " in text):
        raise RuntimeError(f"Death failed to restore the selected Lumos book in {work}")
    check_stars(work, 4)
    for point in checkpoints(work, ticks):
        step = point["tick"] - offset
        actors = {a["id"]: a for a in point["actors"]["value"]}
        player = actors["save0.Harry3"]
        restored = step >= 2420
        if step == 126:
            origin = player["location"]
        if player["state"] != states[step] or (restored and player["location"] != origin):
            raise RuntimeError(f"Wrong encounter respawn at {step} in {work}")
        if (("save0.Star10" in actors) != (step <= 523 or restored)
                or (step == 523 and actors["save0.Star10"]["state"] != "pickupstar")
                or any(f"save0.{name}" in actors for name in
                       ("Star4", "Star6", "Star7", "Star8", "savepoint0", "savepoint1"))):
            raise RuntimeError(f"Incorrect pickup restoration at {step} in {work}")
        if (actors["save0.tut3peeves2"]["state"] == "waitforTriggerLumos") != (step < 523 or restored):
            raise RuntimeError(f"Wrong encounter reset at {step} in {work}")
        # The four doors close over 2, 0.5, 2 and 1 seconds respectively.
        height = 816 if step < 635 or restored else 392
        heights = {635: (808, 706, 808, 785), 715: (458, 392, 458, 392)}
        expected = heights.get(step, (height,) * 4)
        for i, z in zip((41, 42, 43, 48), expected, strict=True):
            if round(actors[f"save0.Mover{i}"]["location"][2] / 1024) != z:
                raise RuntimeError(f"Wrong encounter door {i} at {step} in {work}")
    return files


def third_book(binary, root, files):
    # Enter at the center of the arch. Track Peeves as he changes
    # stations and align onto his final station to land the fourth hit.
    duel = ("idle 37\nhold Left 1\nidle 24\nhold Up 30\nidle 42\nhold Right 1\nidle 21\n"
            "hold Up 224\nidle 600\naxis MouseY -6\nidle 13\nhold LeftMouse 65\nidle 279\n"
            "axis MouseY -6\nidle 13\nhold LeftMouse 65\nidle 200\naxis MouseY -7\nidle 13\n"
            "hold LeftMouse 53\nidle 205\nhold Right 16\nidle 32\naxis MouseY -6\nidle 13\n"
            "hold LeftMouse 53\nidle 258\naxis MouseY -5\nidle 13\nhold LeftMouse 52\nidle 245\n"
            "axis MouseY -6\nidle 13\nhold LeftMouse 54\nidle 130\nhold Right 75\nidle 40\n"
            "axis MouseY -6\nidle 13\nhold LeftMouse 54\nidle 480\n")
    exit_hall = "hold Up 108\nidle 25\nhold Right 22\nidle 25\nhold Up 270\nidle 565\n"
    hits = (2240, 2900, 3200)
    enemy = {126: "waitforTriggerLumos", 579: "patrol", 858: "attackHarry",
             1854: "attackHarry", 2220: "throwing", 2300: "patrol",
             2800: "attackHarry", 3150: "attackHarry", 3250: "dieing",
             3280: "dieing", 3320: "dieing", 3480: "patrol",
             **dict.fromkeys(hits, "shot")}
    states = {126: "PlayerWalking", 579: "CutIdleing", 718: "Hit", 858: "PlayerWalking",
              1854: "playeraiming", 2143: "PlayerWalking", 2180: "playeraiming",
              2240: "playeraiming", 2800: "playeraiming", 2850: "playeraiming",
              3150: "playeraiming", 3200: "playeraiming", 3280: "CutIdleing",
              3440: "CutIdleing", 3480: "PlayerWalking", 3750: "PlayerWalking",
              3980: "PlayerWalking", 4100: "PlayerWalking", 4630: "PlayerWalking"}
    open_doors = (816,) * 4
    doors = {126: open_doors, 702: (815, 804, 815, 813), 718: (787, 521, 787, 715),
             858: (392,) * 4, 3250: (392,) * 4, 3360: (395, 436, 395, 404),
             3400: (531, 816, 531, 758), 3440: (733, 816, 733, 816), 3480: open_doors}
    exit_yaw = {3920: 49152, 3950: 50365, 3980: 61288, 4050: 0}
    steps = (enemy.keys() | states.keys() | doors.keys() | exit_yaw.keys()
             | {605, 3750, 4085, 4100})
    targets = ("Target0", "spellpeevesthrow2", "tut3peeves2", "tut3peeves2",
               "Target4", "tut3peeves2", "tut3peeves2")
    work, saved, samples = advance(binary, root, files, duel + exit_hall, steps, 4633, targets, 5)
    for step, actors in samples.items():
        player = actors["save0.Harry3"]
        if step in states and player["state"] != states[step]:
            raise RuntimeError(f"Unexpected encounter state at {step} in {work}")
        if step in enemy and actors["save0.tut3peeves2"]["state"] != enemy[step]:
            raise RuntimeError(f"Wrong Peeves state at {step} in {work}")
        if ("save0.tut3peeves2" in actors) != (step < 3750):
            raise RuntimeError(f"Wrong Peeves lifetime at {step} in {work}")
        if step == 2850 and actors["save0.spellFlip2"]["state"] != "Flying":
            raise RuntimeError(f"Missing projectile at {step} in {work}")
        if step in doors:
            heights = tuple(round(actors[f"save0.Mover{i}"]["location"][2] / 1024)
                            for i in (41, 42, 43, 48))
            if heights != doors[step]:
                raise RuntimeError(f"Wrong encounter doors at {step} in {work}")
        if step in exit_yaw and actors["save0.Mover30"]["rotation"][1] % 65536 != exit_yaw[step]:
            raise RuntimeError(f"Wrong exit door angle at {step} in {work}")
        if (("save0.Star10" in actors) != (step < 605)
                or (step == 579 and actors["save0.Star10"]["state"] != "pickupstar")
                or "save0.savepoint1" in actors or ("save0.savepoint5" in actors) != (step < 4100)):
            raise RuntimeError(f"Wrong star or third book at {step} in {work}")
        if step == 4630 and tuple(round(v / 1024) for v in player["location"]) != (3929, 342, 428):
            raise RuntimeError(f"Wrong exit from the encounter at {step} in {work}")
    return saved


def gargoyles(binary, root):
    first = first_book(binary, root, lumos(binary, root))
    second = second_book(binary, root, first)
    return third_book(binary, root, encounter_loss(binary, root, second))


if __name__ == "__main__":
    gargoyles(*map(Path, sys.argv[1:]))
