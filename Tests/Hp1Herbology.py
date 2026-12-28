"""Check spell use and saved progress beyond the Incendio classroom."""

import sys
from pathlib import Path

from Hp1Flipendo import from_menu
from Hp1Incendio import incendio


def star_book(binary, root, files):
    # Confirm the book 25 steps earlier so the first gnome finishes its
    # attack before the turn. The third stun opens both panels. A second
    # pair respond to the plant switch.
    gnomes = ("idle 48\nhold Left 85\nidle 18\naxis MouseY -4\nidle 19\nhold LeftMouse 49\nidle 81\n"
              "hold Right 6\nidle 11\naxis MouseY -4\nidle 12\nhold LeftMouse 36\nidle 157\n"
              "hold Left 6\nidle 13\nhold Up 132\nidle 2\nhold Right 38\nidle 2\naxis MouseY -8\n"
              "idle 2\nhold LeftMouse 20\nidle 311\n")
    plants = ("hold Right 49\nidle 6\nhold Up 235\nidle 524\nhold Left 15\nidle 20\naxis MouseY 4\n"
              "idle 21\nhold LeftMouse 76\nidle 386\n")
    # Wait out the thorn hit, cross the star, climb the ramp and round the tree.
    tree = ("hold Left 32\nidle 20\nhold Up 110\nidle 131\nhold Left 3\nidle 5\nhold Up 257\nidle 229\n"
            "hold Left 15\nidle 23\nhold Up 84\nidle 20\nhold Right 15\nidle 20\nhold Up 126\nidle 23\n"
            "hold Right 18\nidle 24\nhold Up 67\nidle 20\nhold Left 11\nidle 23\nhold Up 53\nidle 390\n")
    offset = 2124
    targets = ("Tut1Gnome0", "tut1gnome2", "tut1gnome1")
    hits = {432: 0, 580: 1, 963: 2}
    stuns = {613: 0, 702: 1, 1126: 2}
    doors = {126: (16384, 49152), 1066: (16384, 49152), 1126: (1214, 64322),
             1143: (0, 0), 1633: (12136, 53400), 1660: (16384, 49152)}
    plant_doors = {2130: (0, 0), 2320: (7782, 57754), 2400: (16384, 49152)}
    states = {126: "PlayerWalking", 175: "Hit", 412: "playeraiming", 561: "playeraiming",
              942: "playeraiming", 1520: "CutMovingTo", 1633: "CutIdleing", 2065: "PlayerWalking",
              2130: "playeraiming", 2290: "CutIdleing", 2600: "PlayerWalking", 2810: "Hit",
              2950: "PlayerWalking", 3010: "PlayerWalking", 3377: "PlayerWalking",
              3684: "PlayerWalking", 3873: "PlayerWalking", 3910: "PlayerWalking"}
    steps = sorted(hits.keys() | stuns.keys() | doors.keys() | plant_doors.keys() | states.keys())
    work, saved, samples = from_menu(
        binary, root, files, gnomes + plants + tree, [offset + t for t in steps],
        [offset + t for t in (126, 432, 580, 963, 1143, 1633, 2130, 2290, 2400,
                              2950, 3010, 3377, 3684, 3873, 3910)],
        offset + 4410, (*targets, "spellTrigger0"), (0, 1, 145, -1),
        pawn="Harry save0.Harry3", map_metadata=b"\x0bLEV2_INC_A\0", confirm_delay=135)
    for tick, actors in samples.items():
        step = tick - offset
        if step in states and actors["save0.Harry3"]["state"] != states[step]:
            raise RuntimeError(f"Unexpected greenhouse movement at {tick} in {work}")
        if step in hits or step in stuns:
            name = targets[hits[step] if step in hits else stuns[step]]
            expected = "knockback" if step in hits else "stunned"
            if actors[f"save0.{name}"]["state"] != expected:
                raise RuntimeError(f"Expected {name} in {expected} at {tick} in {work}")
        for pair, expected in (((17, 36), doors), ((18, 31), plant_doors)):
            if step in expected:
                angles = tuple(actors[f"save0.Mover{i}"]["rotation"][1] % 65536 for i in pair)
                if angles != expected[step]:
                    raise RuntimeError(f"Unexpected door angles {angles} at {tick} in {work}")
        if step >= 2290 and any(actors[f"save0.VenomousTent{i}"]["state"] != "stateWiltAndComeBack"
                                for i in (28, 47)):
            raise RuntimeError(f"Unexpected plant state after cast at {tick} in {work}")
        if ("save0.Star1" in actors) != (step < 3010) or ("save0.savepoint0" in actors) != (step < 3910):
            raise RuntimeError(f"Unexpected star or book lifetime at {tick} in {work}")
    return saved


def flying_pests(binary, root, files):
    # Unlock the two gates in sequence. Cast at the Doxies as they approach,
    # then turn onto the side path leading to the next book.
    route = ("idle 22\naxis MouseY 5\nidle 20\nhold LeftMouse 65\nidle 378\nhold Left 5\nidle 20\n"
             "hold Up 99\nidle 43\nhold Left 45\nidle 18\nhold Up 51\nidle 45\naxis MouseY 10\nidle 25\n"
             "hold LeftMouse 68\nidle 131\naxis MouseY -5\nidle 19\nhold LeftMouse 48\nidle 158\n"
             "axis MouseY 2\nidle 19\nhold LeftMouse 48\nidle 164\nhold Up 243\nidle 18\nhold Right 43\n"
             "idle 17\nhold Up 109\nidle 361\n")
    offset = 2124
    gates = {(3, 4): {126: (0, 0), 418: (8192, 57344), 499: (16384, 49152)},
             (73, 74): {126: (49152, 16384), 1180: (56934, 8602), 1228: (0, 0)}}
    casts = (256, 1041, 1280, 1500)
    recoveries = (418, 1180, 1350, 1590, 2040, 2250)
    enemies = {126: ("patrol", "patrol"), 1228: ("MoveToScowl", "MoveToScowl"),
               1350: ("knockback", "MoveToScowl"), 1460: (None, "MoveToScowl"),
               1590: (None, "knockback"), 1675: (None, "KillDoxie")}
    steps = (126, 256, 337, 418, 499, 892, 1041, 1180, 1228, 1280, 1350, 1460, 1500,
             1590, 1675, 1693, 1937, 2040, 2080, 2110, 2250)
    work, saved, samples = from_menu(
        binary, root, files, route, [offset + t for t in steps],
        [offset + t for t in (126, 256, 418, 499, 1041, 1180, 1228, 1350, 1460, 1590, 1693, 2040, 2110)],
        offset + 2580, ("spellTrigger4", "spellTrigger6", "Doxie1", "Doxie2"), (0, 1, 145, -1),
        pawn="Harry save0.Harry3", map_metadata=b"\x0bLEV2_INC_A\0", same_info=True)
    for tick, actors in samples.items():
        step = tick - offset
        for pair, expected in gates.items():
            if step in expected:
                angles = tuple(actors[f"save0.Mover{i}"]["rotation"][1] % 65536 for i in pair)
                if angles != expected[step]:
                    raise RuntimeError(f"Unexpected gate angles {angles} at {tick} in {work}")
        if step in casts or step in recoveries:
            expected = "playeraiming" if step in casts else "PlayerWalking"
            if actors["save0.Harry3"]["state"] != expected:
                raise RuntimeError(f"Expected {expected} at {tick} in {work}")
        if step in enemies or step >= 1693:
            for i, expected in enumerate(enemies.get(step, (None, None)), 1):
                name = f"save0.Doxie{i}"
                if ((name in actors) != (expected is not None)
                        or (expected is not None and actors[name]["state"] != expected)):
                    raise RuntimeError(f"Unexpected {name} state at {tick} in {work}")
        if ("save0.savepoint1" in actors) != (step < 2110):
            raise RuntimeError(f"Unexpected third book lifetime at {tick} in {work}")
    return saved


def herbology(binary, root):
    return flying_pests(binary, root, star_book(binary, root, incendio(binary, root)))


if __name__ == "__main__":
    herbology(*map(Path, sys.argv[1:]))
