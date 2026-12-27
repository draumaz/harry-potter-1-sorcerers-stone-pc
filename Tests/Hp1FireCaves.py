"""Follow the HP1 campaign slot from the forest exit through the Fire Seeds caves."""

import sys
from pathlib import Path

from Hp1Bridges import bridges
from Hp1Flipendo import from_menu


def first_book(binary, root, files):
    # Wait through the introduction and turn back to face the first Doxie.
    path = ("idle 4750\nidle 47\nhold Right 7\nidle 23\nhold Up 449\nidle 39\nhold Left 47\n"
            "idle 274\naxis MouseY -1\nidle 14\nhold LeftMouse 49\nidle 133\nhold Right 4\n"
            "idle 24\nhold Up 534\nidle 172\nidle 50\nhold Left 21\nidle 23\nhold Up 159\nidle 17\n"
            "hold Right 18\nidle 21\naxis MouseY -2\nidle 21\nhold LeftMouse 56\nidle 191\n"
            "hold Up 308\nidle 194\nidle 41\nhold Up 102\nidle 35\nhold Right 45\nidle 22\n"
            "hold Up 315\nidle 64\nhold Right 15\nidle 22\nhold Up 186\nidle 135\n")
    # Clear the second Doxie, climb into the cave and line up with the arch.
    climb = ("idle 42\nhold Left 9\nidle 21\nhold Up 249\nidle 19\nhold Left 17\nidle 14\n"
             "axis MouseY -1\nidle 15\nhold LeftMouse 53\nidle 151\nhold Right 12\nidle 23\n"
             "hold Up 213\nidle 163\nidle 39\nhold Up 46\nidle 44\nhold Left 44\nidle 23\n"
             "press Ctrl\nhold Up 91\nidle 256\nhold Up 60\npress Ctrl\nhold Up 148\nidle 219\n"
             "hold Up 193\nidle 186\nidle 53\nhold Right 43\nidle 24\nhold Up 27\nidle 23\n"
             "hold Left 43\nidle 24\nhold Up 248\nidle 338\n")
    # Pass between the two patrols and jump across the pillars to the book.
    cave = ("idle 37\nhold Right 15\nidle 34\nhold Up 199\nidle 58\nhold Right 17\nidle 27\n"
            "hold Up 122\nidle 142\nidle 36\nhold Left 16\nidle 22\nhold Up 90\nidle 42\n"
            "hold Right 27\nidle 23\nhold Up 164\nidle 129\nidle 41\nhold Left 5\nidle 26\n"
            "hold Up 70\npress Ctrl\nhold Up 85\nidle 159\nidle 43\nhold Right 11\nidle 21\n"
            "hold Up 23\npress Ctrl\nhold Up 56\nidle 171\nhold Up 30\npress Ctrl\nhold Up 142\n"
            "idle 158\nhold Right 5\nidle 22\nhold Up 34\nidle 321\n")
    offset = 2124
    scene = {
        610: ("CutTurningTo", "CutMovingTo"), 1560: ("CutMovingTo", "CutTurningTo"),
        2780: ("CutIdleing", "CutTalking"), 4447: ("CutIdleing", "CutIdle"),
        4708: ("PlayerWalking", "CutIdle"),
    }
    patrols = {
        5534: ("Doxie2", "Backoff"), 5940: ("Doxie2", "knockback"),
        6198: ("Doxie2", None), 7528: ("Snail4", "stateStunned"),
        7891: ("Snail4", "patrol"), 9133: ("Doxie0", "MoveToScowl"),
        9460: ("Doxie0", None),
    }
    positions = {
        4708: (6735, 3078, -324), 6744: (5016, 1564, -324), 7528: (4157, 1952, -324),
        8841: (3866, 734, -324), 9904: (3981, -599, -324), 10728: (3453, -590, -196),
        11723: (2601, -649, -196), 12206: (2383, -779, -196), 12392: (2047, -980, -196),
        12922: (1657, -1489, -196), 13167: (1654, -2018, -196), 13417: (1597, -2321, -139),
        13566: (1561, -2512, -196), 13748: (1581, -2605, -145), 13797: (1612, -2747, -196),
        14016: (1644, -2893, -138), 14073: (1671, -3010, -189), 14261: (1671, -3032, -132),
        14343: (1676, -3062, -132), 14766: (1687, -3125, -132),
    }
    steps = sorted(scene.keys() | patrols.keys() | positions.keys())
    ticks = [offset + step for step in steps]
    work, saved, samples = from_menu(
        binary, root, files, path + climb + cave, ticks, ticks, offset + 14769,
        ("Doxie2", "Snail4", "Doxie0"), (0, 0, 155, -1), same_info=True,
        pawn="Harry save0.Harry1", map_metadata=b"\x0bLEV2_FIRE1\0")
    for tick, actors in samples.items():
        step = tick - offset
        player = actors["save0.Harry1"]
        if step in scene:
            states = player["state"], actors["save0.H2Hagrid0"]["state"]
            if states != scene[step]:
                raise RuntimeError(f"Unexpected introduction {states} at {tick} in {work}")
        if step in patrols:
            name, state = patrols[step]
            actor = actors.get(f"save0.{name}")
            if (actor is None) != (state is None) or (actor and actor["state"] != state):
                raise RuntimeError(f"Unexpected {name} state at {tick} in {work}")
        if step in positions:
            xyz = tuple(round(x / 1024) for x in player["location"])
            expected = "MountFinish" if step == 14073 else "PlayerWalking"
            if player["state"] != expected or xyz != positions[step]:
                raise RuntimeError(f"Unexpected cave crossing {xyz} at {tick} in {work}")
        if ("save0.savepoint0" in actors) != (step < 14343):
            raise RuntimeError(f"Unexpected first book lifetime at {tick} in {work}")
    return saved


def second_book(binary, root, files):
    # Raise the gate and turn toward the river.
    gate = ("idle 37\nhold Left 5\nidle 22\nhold Up 126\nidle 35\nhold LeftMouse 54\nidle 238\n"
            "idle 38\nhold Left 44\nidle 23\nhold Up 354\nidle 58\nhold Right 45\nidle 26\n"
            "hold Up 118\nidle 167\n")
    # Jump across the three ledges and climb back into the rock passage.
    ledges = ("idle 45\nhold Right 30\nidle 23\nhold Up 22\npress Ctrl\nhold Up 118\nidle 153\n"
              "idle 43\nhold Left 26\nidle 23\nhold Up 50\npress Ctrl\nhold Up 80\nidle 151\n"
              "idle 45\nhold Left 20\nidle 19\nhold Up 22\npress Ctrl\nhold Up 85\nidle 172\n"
              "idle 42\nhold Right 6\nidle 23\npress Ctrl\nhold Up 148\nidle 167\n")
    # Topple the tree, jump onto the trunk and clear the gap by the waterfall.
    bridge = ("idle 45\nhold Right 10\nidle 24\nhold Up 175\nidle 151\nidle 42\nhold Up 40\n"
              "idle 39\nhold Left 31\nidle 25\nhold LeftMouse 62\nidle 381\nidle 48\nhold Up 79\n"
              "idle 54\nhold Right 29\nidle 25\npress Ctrl\nhold Up 145\nidle 152\nidle 43\n"
              "hold Right 46\nidle 22\nhold Up 62\npress Ctrl\nhold Up 94\nidle 331\n")
    offset = 2124
    door = {622: -80, 707: 37, 810: 128}
    roll = {3723: 0, 3804: -893, 3859: -10616, 3925: -16384, 4462: -16384}
    positions = {
        190: (1673, -3044, -132), 998: (1109, -3414, -132), 1521: (518, -3754, -132),
        1796: (683, -3824, -121), 1922: (700, -3835, -68), 2271: (676, -4205, -68),
        2546: (574, -4319, -36), 2668: (527, -4375, -68), 2891: (477, -4471, -28),
        2987: (472, -4487, 12), 3476: (540, -5024, 13), 4296: (330, -5225, -20),
        4421: (329, -5258, 38), 4462: (331, -5382, 4), 4623: (334, -5661, -20),
        4894: (604, -5626, 39), 4938: (751, -5607, -113), 5345: (833, -5596, -132),
    }
    steps = sorted(door.keys() | roll.keys() | positions.keys())
    ticks = [offset + step for step in steps]
    work, saved, samples = from_menu(
        binary, root, files, gate + ledges + bridge, ticks, ticks, offset + 5382,
        ("spellTrigger0", "spellTrigger13"), (0, 0, 155, -1), same_info=True,
        pawn="Harry save0.Harry1", map_metadata=b"\x0bLEV2_FIRE1\0")
    for tick, actors in samples.items():
        step = tick - offset
        if step in door and round(actors["save0.Mover31"]["location"][2] / 1024) != door[step]:
            raise RuntimeError(f"Unexpected gate height at {tick} in {work}")
        if step in roll and actors["save0.Mover13"]["rotation"][2] != roll[step]:
            raise RuntimeError(f"Unexpected bridge angle at {tick} in {work}")
        if step in positions:
            player = actors["save0.Harry1"]
            xyz = tuple(round(x / 1024) for x in player["location"])
            expected = "MountFinish" if step in (1796, 2891) else "PlayerWalking"
            if player["state"] != expected or xyz != positions[step]:
                raise RuntimeError(f"Unexpected river crossing {xyz} at {tick} in {work}")
        if "save0.savepoint0" in actors or ("save0.savepoint1" in actors) != (step < 4938):
            raise RuntimeError(f"Unexpected river book lifetime at {tick} in {work}")
    return saved


def fire_caves(binary, root):
    return second_book(binary, root, first_book(binary, root, bridges(binary, root)))


if __name__ == "__main__":
    fire_caves(*map(Path, sys.argv[1:]))
