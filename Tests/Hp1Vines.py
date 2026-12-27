"""Check the second half of the Incendio challenge in the retail campaign."""

import sys
from pathlib import Path

from Hp1Flipendo import from_menu
from Hp1Rain import rain


def vine_book(binary, root, files):
    # Hit both wall switches and stun the two gnomes they release.
    # Stun the plant on each pass around the pot, with the exit switch
    # on the far wall. Return along the greenhouse path to the fourth star.
    route = ("idle 41\nhold Up 72\nidle 101\nhold Left 41\nidle 12\nhold LeftMouse 73\nidle 295\n"
             "hold LeftMouse 48\nidle 141\nhold Right 80\nidle 24\nhold LeftMouse 65\nidle 99\n"
             "hold Right 17\nidle 265\nhold LeftMouse 45\nidle 210\nhold Left 56\nidle 23\nhold Up 248\n"
             "idle 28\nhold Right 43\nidle 33\nhold Up 62\nidle 32\naxis MouseY -2\nidle 28\n"
             "hold LeftMouse 87\nidle 69\nhold Up 20\nidle 8\nhold Right 24\nidle 8\nhold Up 114\n"
             "idle 8\nhold Left 24\nidle 8\nhold Up 75\nidle 8\nhold Left 43\nidle 8\nhold Up 92\n"
             "idle 8\nhold Right 43\nidle 28\nhold Up 50\nidle 25\nhold LeftMouse 73\nidle 293\n"
             "hold Right 86\nidle 21\nhold Up 42\nidle 30\nhold LeftMouse 67\nidle 89\nhold Left 43\n"
             "idle 11\nhold Up 88\nidle 12\nhold Right 43\nidle 9\nhold Up 130\nidle 9\nhold Right 43\n"
             "idle 12\nhold Up 87\nidle 13\nhold Left 43\nidle 23\nhold Up 173\nidle 427\n")
    offset = 2124
    gnomes = {920: ("Tut1Gnome0", "knockback"), 1018: ("Tut1Gnome0", "stunned"),
              1644: ("tut1gnome1", "knockback"), 1758: ("tut1gnome1", "stunned")}
    doors = {126: (0, 32768, 16384, 49152), 624: (63128, 35176, 16384, 32768),
             720: (49152, 49152, 16384, 16384), 1316: (49152, 49152, 49152, 16384)}
    heights = {27: {126: 192, 1260: 197, 1316: 358, 1380: 488},
               18: {3300: 192, 3400: 262, 3438: 398, 3480: 488}}
    switch = {2356: 16384, 3270: 12436, 3300: 55553, 3333: 49152}
    limbs = {2493: "stateStunRetract", 2619: "stateStunned", 3219: "stateStunGoBackOut",
             3300: "stateLunge", 3780: "stateStunRetract", 3905: "stateStunned",
             4500: "stateStunGoBackOut", 4570: "stateLunge"}
    wilted = {2493, 2619, 3780, 3905}
    movement = {3150: "playeraiming", 3333: "CutIdleing", 3480: "PlayerWalking",
                3720: "playeraiming", 4570: "PlayerWalking", 5114: "PlayerWalking"}
    steps = sorted(gnomes.keys() | doors.keys() | heights[27].keys() | heights[18].keys()
                   | switch.keys() | limbs.keys() | movement.keys() | {2913, 4190, 4597})
    work, saved, samples = from_menu(
        binary, root, files, route, [offset + t for t in steps],
        [offset + t for t in (126, 624, 920, 1316, 1644, 2356, 2493, 2913, 3150, 3333,
                              3480, 3780, 4190, 4500, 4570, 4597, 5114)],
        offset + 5117, ("spellTrigger4", "Tut1Gnome0", "spellTrigger3", "tut1gnome1",
                        "VenomousTent1", "spellTrigger2", "VenomousTent1"), (0, 4, 145, -1),
        map_metadata=b"\x0bLEV2_INC_B\0")
    for tick, actors in samples.items():
        step = tick - offset
        if step in gnomes:
            name, expected = gnomes[step]
            if actors[f"save0.{name}"]["state"] != expected:
                raise RuntimeError(f"Expected {name} in {expected} at {tick} in {work}")
        if step in doors:
            angles = tuple(actors[f"save0.Mover{i}"]["rotation"][1] % 65536 for i in (24, 25, 38, 39))
            if angles != doors[step]:
                raise RuntimeError(f"Unexpected gnome door or switch angles {angles} at {tick} in {work}")
        for gate, positions in heights.items():
            if step in positions and round(actors[f"save0.Mover{gate}"]["location"][2] / 1024) != positions[step]:
                raise RuntimeError(f"Unexpected gate {gate} height at {tick} in {work}")
        if step in switch and actors["save0.Mover26"]["rotation"][1] % 65536 != switch[step]:
            raise RuntimeError(f"Missed the plant switch at {tick} in {work}")
        if step in limbs:
            for i in (2, 3, 4, 5, 6, 10):
                if actors[f"save0.VenomousTent{i}"]["state"] != limbs[step]:
                    raise RuntimeError(f"Expected limb {i} in {limbs[step]} at {tick} in {work}")
        if step in wilted or step in (2913, 4190):
            state = "stateWiltAndComeBack" if step in wilted else "patrol"
            if actors["save0.VenomousTent1"]["state"] != state:
                raise RuntimeError(f"Expected plant in {state} at {tick} in {work}")
        if step in movement and actors["save0.Harry0"]["state"] != movement[step]:
            raise RuntimeError(f"Expected {movement[step]} at {tick} in {work}")
        if step == 4570 and actors["save0.Star1"]["state"] != "pickupstar":
            raise RuntimeError(f"Missed the fourth star at {tick} in {work}")
        for name in ("Star1", "savepoint2"):
            if (f"save0.{name}" in actors) != (step < 4597):
                raise RuntimeError(f"Unexpected {name} lifetime at {tick} in {work}")
    return saved


# The blocks must slide sideways before either wall switch can be struck.
BUSH_ORDER = (2, 1, 0, 5, 4, 3)
BUSH_TARGETS = (*(f"SpikyBush{i}" for i in BUSH_ORDER), "GridMover2", "spellTrigger1",
                "GridMover3", "spellTrigger0")
BUSH_ROUTE = ("idle 43\nhold Up 16\nidle 22\nhold Right 42\nidle 18\nhold Up 120\nidle 24\n"
              "hold Left 25\nidle 16\nhold LeftMouse 61\nidle 137\nhold LeftMouse 63\nidle 135\n"
              "hold Right 14\nidle 18\nhold LeftMouse 68\nidle 164\nhold Right 35\nidle 22\n"
              "hold LeftMouse 68\nidle 147\nhold LeftMouse 64\nidle 139\nhold Left 12\nidle 18\n"
              "hold LeftMouse 66\nidle 160\nhold Left 12\nidle 23\nhold Up 47\nidle 21\nhold Left 42\n"
              "idle 29\nhold Up 104\nidle 33\nhold Right 41\nidle 19\nhold LeftMouse 61\nidle 125\n"
              "hold Left 16\nidle 19\nhold LeftMouse 71\nidle 371\nhold Right 60\nidle 25\nhold Up 206\n"
              "idle 34\nhold Left 39\nidle 21\naxis MouseY -4\nidle 29\nhold LeftMouse 67\nidle 182\n"
              "hold Right 13\nidle 27\nhold LeftMouse 70\nidle 447\nhold Left 59\nidle 24\nhold Up 106\n"
              "idle 25\nhold Right 43\nidle 25\nhold Up 232\nidle 38\nhold Right 42\nidle 27\n")
BUSH_STEPS = (126, 530, 610, 760, 820, 996, 1070, 1311, 1401, 1523, 1610, 1750, 1890,
              2004, 2068, 2305, 2400, 2440, 2591, 2700, 2800, 2870, 3420, 3510, 3700,
              3850, 3910, 3970, 4095, 4750, 5010, 5140)


def check_bush_room(samples, work, offset):
    positions = {}
    switches = {126: (49152, 16384), 2700: (16384, 16384), 3850: (16384, 49152)}
    doors = {(29, 30): {126: (16384, 49152), 2004: (9010, 56526), 2068: (0, 0)},
             (31, 32): {2700: (0, 0), 2800: (54920, 10616), 2870: (49152, 16384),
                        5010: (55715, 9821), 5140: (0, 0)}, (5, 6): switches}
    blocks = {126: (-1504, -1504), 2400: (-1568, -1504), 2440: (-1632, -1504),
              3510: (-1632, -1623), 3700: (-1632, -1632)}
    bars = {3700: 192, 3850: 238, 3910: 442, 3970: 488}
    for step in BUSH_STEPS:
        tick = offset + step
        actors = samples[tick]
        player = actors["save0.Harry0"]["state"]
        if step in (530, 760, 996, 1311, 1523, 1750, 2305, 2591, 3420, 3700):
            if player != "playeraiming":
                raise RuntimeError(f"Failed to aim in the bush room at {tick} in {work}")
        if step in (2700, 3850) and player != "CutIdleing":
            raise RuntimeError(f"Missed the switch cutaway at {tick} in {work}")
        if step in (2870, 4095, 4750, 5140) and player != "PlayerWalking":
            raise RuntimeError(f"Expected control after the switch at {tick} in {work}")
        for index, when in enumerate((610, 820, 1070, 1401, 1610, 1890)):
            old = f"save0.SpikyBush{BUSH_ORDER[index]}"
            new = f"save0.SpikyBushNoThorns{index}"
            if step == 126:
                positions[old] = actors[old]["location"]
            if step < when:
                if old not in actors or new in actors:
                    raise RuntimeError(f"Unexpected early wilt of {old} at {tick} in {work}")
            elif (old in actors or actors[new]["state"] != "Wilted"
                  or actors[new]["location"] != positions[old]):
                raise RuntimeError(f"Unexpected replacement of {old} at {tick} in {work}")
        if step in blocks:
            x = tuple(round(actors[f"save0.GridMover{i}"]["location"][0] / 1024) for i in (2, 3))
            if x != blocks[step]:
                raise RuntimeError(f"Unexpected block positions {x} at {tick} in {work}")
        for pair, angles in doors.items():
            if step in angles:
                turns = tuple(actors[f"save0.Mover{i}"]["rotation"][1] % 65536 for i in pair)
                if turns != angles[step]:
                    raise RuntimeError(f"Unexpected angles {turns} for {pair} at {tick} in {work}")
        if step in bars and round(actors["save0.Mover7"]["location"][2] / 1024) != bars[step]:
            raise RuntimeError(f"Unexpected exit height at {tick} in {work}")


def upper_book(binary, root, files):
    # Stun the plant beside the stairs. Climb the lower ledges, then
    # alternate sides of the shaft to reach the exit switch and star.
    stairs = ("hold Up 275\nidle 25\nhold Right 24\nidle 24\naxis MouseY 4\nidle 17\nhold LeftMouse 69\n"
              "idle 126\nhold Left 24\nidle 18\nhold Up 235\nidle 47\nhold Right 43\nidle 24\n"
              "hold Up 435\nidle 261\nidle 30\nhold Right 43\nidle 14\nhold Up 40\nidle 20\n"
              "hold Left 43\nidle 22\nhold Up 182\nidle 32\nhold Left 43\nidle 21\nhold Up 206\n"
              "idle 43\nhold Right 43\nidle 21\nhold Up 545\nidle 55\n")
    jumps = ("idle 24\nhold Left 86\nidle 30\nhold Up 185\nidle 103\nhold Right 86\nidle 32\n"
             "hold Up 177\nidle 53\nhold Left 43\nidle 19\nhold Up 19\nidle 17\nhold Left 43\nidle 20\n"
             "hold Up 165\nidle 112\nhold Up 43\nidle 75\nhold LeftMouse 72\nidle 505\nhold Right 86\n"
             "idle 31\nhold Up 176\nidle 141\nhold Up 52\nidle 92\nhold Left 86\nidle 26\nhold Up 60\n"
             "idle 82\n")
    # Drop back through the shaft and stun the plant by the open doors.
    descent = ("idle 32\nhold Down 58\nidle 57\nhold Up 264\nidle 29\nhold Right 60\nidle 21\n"
               "hold LeftMouse 72\nidle 91\nhold Left 17\nidle 15\nhold Up 282\nidle 25\nhold Left 43\n"
               "idle 28\nhold Up 125\nidle 322\n")
    offset = 2124
    keys = {}
    for jump in (8046, 8456, 8842, 9957):
        keys[offset + jump] = {"Ctrl"}
        keys[offset + jump + 12] = set()
    mounts = {5830, 6710, 7050, 7440, 7680, 8094, 8518, 8950, 10047}
    ledges = {6130: 109, 6880: 204, 7190: 300, 7820: 620, 8230: 748,
              8710: 876, 9190: 941, 10236: 1068}
    turns = {8758: (16384, 16384, 0), 9333: (16384, 16384, 63109),
             9384: (16384, 16384, 32768), 9526: (6564, 26204, 32768),
             9588: (0, 32768, 32768)}
    plants = {20: {5140: "patrol", 5300: "stateStunRetract", 5422: "stateStunned",
                   5600: "stateStunGoBackOut", 5740: "patrol"},
              0: {11080: "patrol", 11289: "stateStunRetract", 11424: "stateStunned",
                  11586: "stateStunGoBackOut", 11710: "patrol"}}
    movement = {5200: "playeraiming", 8086: "FallingMount", 8496: "FallingMount",
                8898: "FallingMount", 9231: "playeraiming", 9430: "CutIdleing",
                9622: "PlayerWalking", 11181: "playeraiming", 11532: "PlayerWalking",
                12276: "PlayerWalking"}
    pickups = (10271, 10298, 11640, 11666, 11856, 11864, 12276)
    steps = sorted(set(BUSH_STEPS) | mounts | ledges.keys() | turns.keys()
                   | plants[20].keys() | plants[0].keys() | movement.keys() | set(pickups))
    targets = BUSH_TARGETS + ("VenomousTent20", "spellTrigger9", "VenomousTent0")
    work, saved, samples = from_menu(
        binary, root, files, BUSH_ROUTE + stairs + jumps + descent, [offset + t for t in steps],
        [offset + t for t in (126, 610, 1890, 2068, 2440, 2800, 3510, 3910, 4750, 5140,
                              5300, 5830, 6880, 7190, 7820, 8230, 8710, 8950, 9231,
                              9384, 9526, 9588, 10047, 10236, *pickups)],
        offset + 12279, targets, (0, 5, 145, -1), keys=keys, map_metadata=b"\x0bLEV2_INC_B\0")
    check_bush_room(samples, work, offset)
    for tick, actors in samples.items():
        step = tick - offset
        player = actors["save0.Harry0"]
        state = player["state"]
        if step in mounts and state != "MountFinish":
            raise RuntimeError(f"Expected a climb at {tick} in {work}")
        if step in ledges:
            height = round(player["location"][2] / 1024)
            if state != "PlayerWalking" or height != ledges[step]:
                raise RuntimeError(f"Unexpected ledge {height} with state {state} at {tick} in {work}")
        if step in movement and state != movement[step]:
            raise RuntimeError(f"Unexpected player state {state} at {tick} in {work}")
        for index, states in plants.items():
            if step in states and actors[f"save0.VenomousTent{index}"]["state"] != states[step]:
                raise RuntimeError(f"Unexpected plant {index} at {tick} in {work}")
        if step in turns:
            angles = tuple(actors[f"save0.Mover{i}"]["rotation"][1] % 65536 for i in (40, 41, 42))
            if angles != turns[step]:
                raise RuntimeError(f"Unexpected switch or door angles {angles} at {tick} in {work}")
        if step == 10271 and actors["save0.Star0"]["state"] != "pickupstar":
            raise RuntimeError(f"Missed fifth star at {tick} in {work}")
        if step == 11640 and actors["save0.ChocolateFrog5"]["state"] != "PickingUp":
            raise RuntimeError(f"Missed the frog at {tick} in {work}")
        for name, gone in (("Star0", 10298), ("ChocolateFrog5", 11666), ("savepoint0", 11864)):
            if (f"save0.{name}" in actors) != (step < gone):
                raise RuntimeError(f"Unexpected {name} lifetime at {tick} in {work}")
    return saved


def vines(binary, root):
    return upper_book(binary, root, vine_book(binary, root, rain(binary, root)))


if __name__ == "__main__":
    vines(*map(Path, sys.argv[1:]))
