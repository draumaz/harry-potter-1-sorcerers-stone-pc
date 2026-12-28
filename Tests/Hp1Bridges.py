"""Advance the same HP1 slot across the forest bridges and stumps."""

import sys
from pathlib import Path

from Hp1Flipendo import from_menu
from Hp1Forest import forest


def second_book(binary, root, files):
    # Drop the first tree. Step aside to face the three approaching Doxies.
    attack = ("idle 18\naxis MouseX 4.4\nidle 15\nhold Right 77\nidle 21\nhold Up 97\nidle 29\n"
              "hold Left 59\nidle 24\naxis MouseY 4\nidle 17\nhold LeftMouse 65\nidle 54\n"
              "hold Left 42\nidle 15\nhold Up 56\nidle 16\nhold Right 43\nidle 11\naxis MouseY -3\n"
              "idle 11\nhold LeftMouse 44\nidle 87\naxis MouseY -2\nidle 18\nhold LeftMouse 42\n"
              "idle 123\naxis MouseY 1\nidle 22\nhold LeftMouse 54\nidle 203\nhold Right 43\n"
              "idle 21\nhold Up 48\nidle 25\nhold Left 43\nidle 15\naxis MouseX -2.2\nidle 10\n"
              "hold Up 187\nidle 206\nhold Up 267\nidle 145\n")
    # Pass the snail and hit the second tree from the side.
    tree = ("idle 32\naxis MouseY -1\nidle 21\nhold LeftMouse 57\nidle 212\nhold Left 6\nidle 24\n"
            "hold Up 192\nidle 27\nhold Right 17\nidle 22\naxis MouseY 2\nidle 21\n"
            "hold LeftMouse 66\nidle 351\nhold Up 109\nidle 24\nhold Right 32\nidle 23\n"
            "hold Up 203\nidle 178\n")
    # Jump off the fallen tree, across the posts and onto the far bank.
    jump = ("idle 37\npress Ctrl\nhold Up 149\nidle 136\nidle 45\nhold Right 22\nidle 20\n"
            "hold Up 26\npress Ctrl\nhold Up 70\nidle 148\nhold Left 10\nidle 22\nhold Up 22\n"
            "press Ctrl\nhold Up 69\nidle 145\nidle 45\nhold Left 28\nidle 20\nhold Up 8\n"
            "press Ctrl\nhold Up 53\nidle 153\nhold Right 27\nidle 23\nhold Up 11\npress Ctrl\n"
            "hold Up 67\nidle 118\nidle 46\nhold Right 9\nidle 21\nhold Up 18\npress Ctrl\n"
            "hold Up 65\nidle 151\nhold Right 2\nidle 21\nhold Up 18\npress Ctrl\nhold Up 75\n"
            "idle 167\nhold Up 80\nidle 243\n")
    offset = 2124
    targets = ("spellTrigger0", "Doxie4", "Doxie0", "Doxie1", "Target4", "spellTrigger2")
    falls = {121: (0, 0), 657: (-1837, 0), 779: (-16384, 0),
             3270: (-16384, -7157), 3404: (-16384, -18432)}
    incoming = "MoveToScowl"
    doxies = {
        121: ("patrol",) * 3,
        779: (incoming,) * 3,
        957: ("knockback", incoming, incoming),
        1059: ("KillDoxie", incoming, incoming),
        1100: (None, "knockback", incoming),
        1188: (None, "KillDoxie", incoming),
        1327: (None, None, "knockback"),
        1461: (None, None, None),
    }
    mounts = {1729: "MountFinish", 2131: "MountFinish", 3739: "Mounting", 3806: "MountFinish"}
    positions = {
        121: (240, -2536, 557), 1997: (204, -2305, 653), 2399: (861, -2305, 556),
        4038: (1785, -2193, 652), 4190: (1785, -2138, 702), 4320: (1785, -1757, 589),
        4744: (1568, -1548, 541), 5030: (1448, -1293, 492), 5347: (1576, -1102, 380),
        5530: (1490, -900, 332), 5923: (1324, -716, 300), 6110: (1118, -518, 300),
        6292: (956, -364, 300), 6300: (944, -352, 300), 6540: (938, -346, 300),
    }
    steps = sorted(falls.keys() | doxies.keys() | mounts.keys() | positions.keys())
    ticks = [offset + step for step in steps]
    work, saved, samples = from_menu(
        binary, root, files, attack + tree + jump, ticks, ticks, offset + 6628, targets,
        (0, 0, 155, -1), same_info=True, map_metadata=b"\x0bLEV2_FIRE2\0")
    for tick, actors in samples.items():
        step = tick - offset
        if step in falls:
            pitch = tuple(actors[f"save0.Mover{i}"]["rotation"][0] for i in (7, 64))
            if pitch != falls[step]:
                raise RuntimeError(f"Unexpected trunk angles {pitch} at {tick} in {work}")
        if step in doxies:
            states = tuple(actors.get(f"save0.Doxie{i}", {}).get("state") for i in (4, 0, 1))
            if states != doxies[step]:
                raise RuntimeError(f"Unexpected Doxie states {states} at {tick} in {work}")
        player = actors["save0.Harry0"]
        if step in mounts and player["state"] != mounts[step]:
            raise RuntimeError(f"Failed to mount log at {tick} in {work}")
        if step in positions:
            xyz = tuple(round(x / 1024) for x in player["location"])
            if player["state"] != "PlayerWalking" or xyz != positions[step]:
                raise RuntimeError(f"Unexpected player position {xyz} at {tick} in {work}")
        if "save0.savepoint0" in actors or ("save0.savepoint1" in actors) != (step < 6300):
            raise RuntimeError(f"Unexpected book lifetime at {tick} in {work}")
    return saved


def forest_exit(binary, root, files):
    # Clear the switch, rotate the hollow trunk and jump onto its top.
    rotate = ("idle 51\nhold Left 24\nidle 27\naxis MouseY -2\nidle 25\nhold LeftMouse 62\n"
              "idle 136\nhold LeftMouse 64\nidle 219\naxis MouseY -3\nidle 21\nhold LeftMouse 62\n"
              "idle 338\nhold Left 13\nidle 19\nhold LeftMouse 62\nidle 293\nhold Right 15\n"
              "idle 88\naxis MouseX 0.08\nidle 57\naxis MouseX -0.04\nidle 19\nhold Right 43\n"
              "idle 24\nhold Up 48\npress Ctrl\n"
              "hold Up 221\nidle 192\n")
    # Clear the far bank and pass the two plants before they recover.
    bank = ("idle 49\nhold Up 165\nidle 40\nhold Left 5\nidle 23\naxis MouseY -1\nidle 22\n"
            "hold LeftMouse 64\nidle 168\nhold Right 9\nidle 21\nhold LeftMouse 54\nidle 206\n"
            "hold Left 4\nidle 28\nhold Up 32\npress Ctrl\nhold Up 113\nidle 180\nhold Left 10\n"
            "idle 79\nidle 46\nhold Up 45\nidle 21\nhold Left 6\nidle 23\naxis MouseY -2\nidle 22\n"
            "hold LeftMouse 47\nidle 60\nhold Right 13\nidle 15\nhold LeftMouse 47\nidle 55\n"
            "hold Left 8\nidle 14\nhold Up 118\nidle 21\nhold Left 30\nidle 16\nhold Up 131\n"
            "idle 96\n")
    # Drop into the valley, pass the snails and follow the path up to the gate.
    gate = ("idle 39\nhold Right 42\nidle 18\nhold Up 54\npress Ctrl\nhold Up 167\nidle 136\n"
            "idle 44\nhold Up 296\nidle 52\nhold Right 40\nidle 136\naxis MouseX 8\nidle 9\n"
            "axis MouseX -21\nidle 10\naxis MouseX -8\nidle 39\naxis MouseX 20.4\nidle 14\n"
            "axis MouseX 1.07\nidle 107\naxis MouseX -1.05\nidle 562\n")
    offset = 2124
    # Steer while running towards the trunk and around the valley wall.
    keys = {offset + 1653: {"Up"}, offset + 1765: set(),
            offset + 5372: {"Up"}, offset + 5908: set()}
    targets = ("SpikyBush9", "SpikyBush11", "spellTrigger1", "SpikyBush8",
               "SpikyBush6", "SpikyBush5", "VenomousTent3", "VenomousTent0")
    cleared = {9: 456, 11: 657, 8: 1394, 6: 2801, 5: 3002}
    rotation = {121: (-16384, 0), 992: (15966, 0), 1059: (16384, -1756),
                1193: (16384, -11767), 1321: (16384, -16384)}
    positions = {
        121: (948, -356, 300), 1930: (777, -3, 346), 1997: (557, -4, 300),
        2166: (66, -8, 300), 3002: (-466, -13, 300), 3404: (-774, -15, 301),
        4457: (-1272, 642, 172), 4744: (-1619, 630, 104), 5347: (-2183, 628, 45),
        5500: (-2345, 386, 44), 5700: (-2565, -145, 72), 5883: (-2692, -731, 173),
    }
    plants = {3873: (True, False), 4019: (True, True), 4342: (False, True), 4457: (False, False)}
    states = {3337: "MountFinish", 4610: "Hit", 4811: "Hit", 4945: "Hit", 5079: "Hit",
              5213: "Hit", 5907: "CutIdleing", 5950: "CutMovingTo"}
    arrival = {6017: ("CutMovingTo", "patrol"), 6084: ("None", "Emoting"),
               6235: ("CutMovingTo", "CutIdle"), 6325: ("None", "CutTalking")}
    steps = (set(cleared.values()) | rotation.keys() | positions.keys()
             | plants.keys() | states.keys() | arrival.keys())
    ticks = [offset + step for step in sorted(steps)]
    work, saved, samples = from_menu(
        binary, root, files, rotate + bank + gate, ticks, ticks, offset + 6328, targets,
        (0, 0, 155, -1), progress_frames=6, map_metadata=b"\x0bLEV2_FIRE1\0", keys=keys)
    for tick, actors in samples.items():
        step = tick - offset
        if step in arrival:
            actual = tuple(actors[f"Lev2_fire1.{name}"]["state"] for name in ("Harry1", "H2Hagrid0"))
            if actual != arrival[step] or any(key.startswith("save0.") for key in actors):
                raise RuntimeError(f"Unexpected arrival {actual} at {tick} in {work}")
            continue
        for index, when in cleared.items():
            if (f"save0.SpikyBush{index}" in actors) != (step < when):
                raise RuntimeError(f"Unexpected bush {index} lifetime at {tick} in {work}")
        if step in rotation:
            yaw = tuple(actors[f"save0.Mover{i}"]["rotation"][1] for i in (2, 6))
            if yaw != rotation[step]:
                raise RuntimeError(f"Unexpected switch or log angle {yaw} at {tick} in {work}")
        if step in plants:
            wilted = tuple(actors[f"save0.VenomousTent{i}"]["state"] == "stateWiltAndComeBack"
                           for i in (3, 0))
            if wilted != plants[step]:
                raise RuntimeError(f"Unexpected plant recovery at {tick} in {work}")
        player = actors["save0.Harry0"]
        if step in positions:
            xyz = tuple(round(x / 1024) for x in player["location"])
            if player["state"] != "PlayerWalking" or xyz != positions[step]:
                raise RuntimeError(f"Unexpected crossing {xyz} at {tick} in {work}")
        if step in states and player["state"] != states[step]:
            raise RuntimeError(f"Unexpected player state at {tick} in {work}")
        if step == 5213 and actors["save0.Snail4"]["state"] != "stateStunned":
            raise RuntimeError(f"Missing snail contact at {tick} in {work}")
        if step == 5950 and actors["save0.Mover8"]["rotation"][1] != -37693:
            raise RuntimeError(f"Unexpected gate angle at {tick} in {work}")
    return saved


def bridges(binary, root):
    return forest_exit(binary, root, second_book(binary, root, forest(binary, root)))


if __name__ == "__main__":
    bridges(*map(Path, sys.argv[1:]))
