"""Collect HP1 Fire Seeds and check the inventory in the actual campaign saves."""

import sys
from pathlib import Path

from Hp1FireCaves import fire_caves
from Hp1Flipendo import from_menu


def check_seeds(work, expected):
    # Inspect the player's own counter as well as the pickup and gate actors.
    from smoke_maps import _read_package
    from spell_interaction_audit import active_exports, overrides

    path, = (work / "Home").rglob("Save/Save0.usa")
    raw, package = _read_package(path, path.name, hp1=True)
    players = [e for e in active_exports(raw, package, path.name)
               if e["class_path"].casefold() == "harrypotter.harry"]
    if len(players) != 1 or players[0]["object_path"] != "Save0.Harry1":
        raise RuntimeError(f"Unexpected saved campaign player in {work}")
    values = overrides(raw, package, path.name, players[0], hp1_save=True)
    count = values.get(("iFireSeedCount", 0))
    if type(count) is not int or count != expected:
        raise RuntimeError(f"Saved {count} Fire Seeds, expected {expected} in {work}")


def advance(binary, root, files, actions, steps, limit, targets, count):
    offset = 2124
    ticks = [offset + step for step in sorted(steps)]
    work, saved, samples = from_menu(
        binary, root, files, actions, ticks, ticks, offset + limit, targets,
        (0, 0, 155, -1), same_info=True, pawn="Harry save0.Harry1",
        map_metadata=b"\x0bLEV2_FIRE1\0")
    check_seeds(work, count)
    return work, saved, {tick - offset: row for tick, row in samples.items()}


def check_pickups(actors, expected, step, work):
    seeds = {name for name in actors if name.startswith("save0.FireSeeds")}
    if (seeds != {f"save0.FireSeeds{i}" for i in expected}
            or any(actors[name]["state"] != "landedstate" for name in seeds)):
        raise RuntimeError(f"Unexpected seeds {sorted(seeds)} at {step} in {work}")


def third_book(binary, root, files):
    # Clear the three boulders, then wait for control after the first plant appears.
    tunnel = ("idle 41\nhold Left 5\nidle 23\nhold Up 264\nidle 45\nhold LeftMouse 62\nidle 287\n"
              "idle 47\nhold Right 2\nidle 23\nhold Up 163\nidle 43\nhold Right 42\nidle 26\n"
              "hold LeftMouse 61\nidle 321\nidle 38\nhold Up 130\nidle 46\nhold Left 43\nidle 25\n"
              "hold LeftMouse 64\nidle 315\nhold Up 207\nidle 147\n")
    plant = ("idle 44\nhold Up 32\nidle 31\nhold Right 43\nidle 23\nhold Up 192\nidle 714\n"
             "idle 38\nhold Up 136\nidle 40\nhold Right 19\nidle 24\nhold LeftMouse 60\nidle 586\n")
    # Wait for the seeds to land. Collect all three to raise the gate.
    collect = ("idle 44\nhold Left 9\nidle 21\nhold Up 112\nidle 38\nhold Right 31\nidle 23\n"
               "hold Up 62\nidle 30\nhold Right 42\nidle 22\nhold Up 78\nidle 249\n")
    # Repel the Doxie and cross behind the waterfall.
    waterfall = ("idle 44\nhold Left 83\nidle 21\nhold Up 86\nidle 35\nhold Left 18\nidle 22\n"
                 "hold Up 65\nidle 36\nhold Right 18\nidle 22\nhold Up 179\nidle 208\nidle 41\n"
                 "hold Right 17\nidle 20\naxis MouseY 1\nidle 12\nhold LeftMouse 56\nidle 139\n"
                 "idle 48\nhold Left 5\nidle 22\nhold Up 141\nidle 47\nhold Right 29\nidle 21\n"
                 "hold Up 79\nidle 155\nidle 46\nhold Left 41\nidle 21\nhold Up 25\npress Ctrl\n"
                 "hold Up 84\nidle 186\nidle 42\nhold Left 43\nidle 23\nhold Up 256\nidle 304\n")
    rocks = {
        # Step, boulder, movement axis, position, state.
        480: (3, 0, 1928, "waitforspell"), 736: (3, 0, 2145, "patrol"),
        816: (3, 0, 2326, "waitforspell"), 1448: (4, 1, -5180, "patrol"),
        1661: (4, 1, -5043, "justwaitforever"), 2169: (2, 0, 2836, "patrol"),
        2268: (2, 0, 3098, "justwaitforever"),
    }
    positions = {
        2551: (2796, -5239, -20), 3550: (2888, -4874, -20), 4491: (2891, -4439, -20),
        4876: (2766, -4107, -20), 5009: (2589, -4094, -20), 5217: (2554, -4333, -20),
        5845: (2679, -3910, -20), 6999: (2248, -2891, -19), 7339: (2251, -2547, -20),
        7870: (3021, -2553, -20), 7901: (3084, -2554, -20),
    }
    gate = {5217: 32, 5296: 74, 5345: 188, 5513: 228}
    doxie = {5845: "patrol", 6002: "MoveToScowl", 6080: "Backoff", 6486: "knockback"}
    picks = {4491: (0, 1, 2), 4876: (1, 2), 5009: (1,), 5217: ()}
    steps = rocks.keys() | positions.keys() | gate.keys() | doxie.keys() | {3250, 4117, 5194, 6739}
    targets = ("boulder3", "boulder4", "boulder2", "FireSeedPlant8", "Doxie1")
    work, saved, samples = advance(binary, root, files, tunnel + plant + collect + waterfall,
                                   steps, 8279, targets, 3)
    for step, actors in samples.items():
        player = actors["save0.Harry1"]
        if step in rocks:
            index, axis, coord, state = rocks[step]
            rock = actors[f"save0.boulder{index}"]
            if rock["state"] != state or round(rock["location"][axis] / 1024) != coord:
                raise RuntimeError(f"Unexpected boulder {index} at {step} in {work}")
        if step in positions:
            xyz = tuple(round(v / 1024) for v in player["location"])
            if player["state"] != "PlayerWalking" or xyz != positions[step]:
                raise RuntimeError(f"Unexpected player position {xyz} at {step} in {work}")
        if step == 3250 and player["state"] != "CutIdleing":
            raise RuntimeError(f"Missed the Fire Seed introduction in {work}")
        if step == 4117 and (actors["save0.FireSeedPlant8"]["state"] != "ExplodingState"
                             or any(actors[f"save0.FireSeeds{i}"]["state"] != "Flying"
                                    for i in range(3))):
            raise RuntimeError(f"First plant failed to release seeds in {work}")
        if step in picks:
            check_pickups(actors, picks[step], step, work)
        if step == 5194 and actors["save0.FireSeeds1"]["state"] != "pickupSeed":
            raise RuntimeError(f"Expected the third seed to be rising in {work}")
        if step in gate and round(actors["save0.Mover17"]["location"][2] / 1024) != gate[step]:
            raise RuntimeError(f"Gate height mismatch at {step} in {work}")
        if step in doxie and actors["save0.Doxie1"]["state"] != doxie[step]:
            raise RuntimeError(f"Unexpected Doxie state at {step} in {work}")
        if step == 6739 and "save0.Doxie1" in actors:
            raise RuntimeError(f"Doxie survived the encounter in {work}")
        if "save0.savepoint1" in actors or ("save0.savepoint2" in actors) != (step < 7901):
            raise RuntimeError(f"Unexpected waterfall book lifetime at {step} in {work}")
    return saved


def fourth_book(binary, root, files):
    # Harvest both river ledges and the high room, then open the crab passage.
    rocks = ("idle 41\nhold Right 4\nidle 24\nhold Up 64\npress Ctrl\nhold Up 81\nidle 154\n"
             "idle 42\nhold Right 7\nidle 22\nhold Up 21\npress Ctrl\nhold Up 55\nidle 153\n"
             "hold Right 33\nidle 21\nhold Up 30\npress Ctrl\nhold Up 110\nidle 156\nidle 45\n"
             "hold Right 13\nidle 22\nhold LeftMouse 66\nidle 479\n")
    climb = ("idle 47\nhold Right 14\nidle 23\nhold Up 96\nidle 44\nhold Left 21\nidle 22\n"
             "hold Up 78\nidle 37\nhold Left 58\nidle 26\nhold Up 97\nidle 135\nidle 43\n"
             "hold Left 32\nidle 22\nhold Up 181\npress Ctrl\nhold Up 67\nidle 141\nidle 42\n"
             "hold Right 9\nidle 22\nhold Up 23\npress Ctrl\nhold Up 76\nidle 131\nhold Left 10\n"
             "idle 21\nhold Up 26\npress Ctrl\nhold Up 63\nidle 154\nidle 41\nhold Right 46\n"
             "idle 18\nhold Up 33\npress Ctrl\nhold Up 111\nidle 153\npress Ctrl\nhold Up 139\n"
             "idle 191\n")
    falls = ("idle 45\nhold Left 3\nidle 24\nhold Up 91\nidle 171\nidle 41\nhold Left 31\nidle 21\n"
             "hold Up 84\npress Ctrl\nhold Up 86\nidle 181\nidle 49\nhold Right 35\nidle 22\n"
             "hold Up 32\npress Ctrl\nhold Up 132\nidle 43\nhold Left 4\nidle 23\n"
             "hold LeftMouse 61\nidle 495\n")
    return_trip = ("idle 52\nhold Left 32\nidle 21\nhold Up 52\nidle 31\nhold Right 64\nidle 24\n"
                   "hold Up 67\nidle 38\nhold Left 34\nidle 24\nhold Up 38\nidle 151\nidle 46\n"
                   "hold Left 79\nidle 24\nhold Up 155\npress Ctrl\nhold Up 81\nidle 188\nidle 46\n"
                   "hold Right 44\nidle 24\nhold Up 35\npress Ctrl\nhold Up 143\nidle 172\n"
                   "idle 41\nhold Up 43\nidle 38\nhold Left 46\nidle 24\nhold Up 243\nidle 95\n"
                   "press Ctrl\nhold Up 152\nidle 184\nidle 47\nhold Right 16\nidle 18\n"
                   "hold LeftMouse 62\nidle 436\n")
    harvest = ("idle 48\nhold Left 56\nidle 21\nhold Up 33\nidle 35\nhold Right 38\nidle 21\n"
               "hold Up 70\nidle 41\nhold Right 45\nidle 21\nhold Up 91\nidle 157\n")
    gate = ("idle 46\nhold Right 43\nidle 24\nhold Up 87\nidle 32\nhold Right 18\nidle 25\n"
            "hold Up 102\nidle 39\nhold Left 19\nidle 22\nhold Up 244\nidle 68\nhold LeftMouse 61\n"
            "idle 424\n")
    crab = ("idle 41\nhold Right 1\nidle 23\nhold Up 343\nidle 24\nhold LeftMouse 63\nidle 114\n"
            "hold LeftMouse 61\nidle 218\nidle 44\nhold Right 30\nidle 22\nhold Up 88\npress Ctrl\n"
            "hold Up 148\nidle 156\nidle 43\nhold Left 25\nidle 24\npress Ctrl\nhold Up 70\n"
            "idle 323\n")
    positions = {
        515: (3494, -2492, -20), 1145: (3698, -1950, -20), 2897: (3723, -2374, -20),
        3612: (3868, -2991, -20), 3861: (3970, -2939, 1), 4182: (4141, -2947, 66),
        4309: (4162, -2945, 140), 5084: (4649, -3396, 140), 6170: (5179, -3338, 140),
        7106: (4641, -3383, 140), 7661: (4741, -3954, 140), 8145: (4248, -4107, 129),
        8473: (3769, -4107, 236), 9759: (3548, -4285, 236), 10563: (4684, -4074, 140),
        11741: (5865, -4058, -107), 12330: (6039, -3719, -25), 12410: (6052, -3705, 1),
        12665: (6113, -3660, 43), 12683: (6161, -3625, 52), 13011: (6197, -3598, 53),
    }
    picks = {
        1746: (0, 1, 2), 2060: (0, 2), 2248: (0,), 2531: (),
        6170: (3, 4, 5), 6274: (3, 5), 6479: (3,), 6624: (),
        9215: (6, 7, 8), 9417: (7, 8), 9586: (7,), 9759: (),
    }
    boulder = {10563: (5216, "waitforspell"), 10811: (5391, "patrol"), 10903: (5690, "patrol")}
    enemy = {11579: "patrol", 11676: "stateHitBySpell", 11984: "DoFlip", 12273: "PatrolForHarry"}
    steps = positions.keys() | picks.keys() | boulder.keys() | enemy.keys() | {11055}
    actions = rocks + climb + falls + return_trip + harvest + gate + crab
    targets = ("FireSeedPlant3", "FireSeedPlant2", "FireSeedPlant4", "boulder0",
               "FireCrab2", "FireCrab2", None, None)
    work, saved, samples = advance(binary, root, files, actions, steps, 13105, targets, 12)
    for step, actors in samples.items():
        if step in positions:
            player = actors["save0.Harry1"]
            xyz = tuple(round(v / 1024) for v in player["location"])
            state = "MountFinish" if step in (3861, 4182, 8145, 12330) else "PlayerWalking"
            if xyz != positions[step] or player["state"] != state:
                raise RuntimeError(f"Unexpected crossing {xyz} at {step} in {work}")
        if step in picks:
            check_pickups(actors, picks[step], step, work)
        if step in boulder:
            rock = actors["save0.boulder0"]
            if (round(rock["location"][0] / 1024), rock["state"]) != boulder[step]:
                raise RuntimeError(f"Unexpected passage boulder at {step} in {work}")
        if step in (10903, 11055):
            door = round(actors["save0.Mover3"]["location"][1] / 1024)
            blocked = step == 11055 and "save0.boulder0" in actors
            if door != (-4080 if step == 10903 else -4272) or blocked:
                raise RuntimeError(f"Unexpected passage door at {step} in {work}")
        if step in enemy and actors["save0.FireCrab2"]["state"] != enemy[step]:
            raise RuntimeError(f"Unexpected crab state at {step} in {work}")
        if "save0.savepoint2" in actors or ("save0.savepoint3" in actors) != (step < 12683):
            raise RuntimeError(f"Unexpected fourth book lifetime at {step} in {work}")
    return saved


def fire_seeds(binary, root):
    return fourth_book(binary, root, third_book(binary, root, fire_caves(binary, root)))


if __name__ == "__main__":
    fire_seeds(*map(Path, sys.argv[1:]))
