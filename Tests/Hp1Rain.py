"""Continue through the tree platforms and the greenhouse courtyard."""

import sys
from pathlib import Path

from Hp1Flipendo import from_menu
from Hp1Herbology import herbology


def tree_book(binary, root, files):
    # Climb onto the bridge, round the sign and follow the spiral stairs.
    # Carry the second gap by pressing Jump during the forward run.
    route = ("idle 36\naxis MouseX -7\nhold Up 237\nidle 39\nhold Right 43\nidle 21\nhold Up 73\n"
             "idle 29\nhold Left 27\nidle 22\nhold Up 65\nidle 30\nhold Left 18\nidle 23\n"
             "hold Up 72\nidle 30\nhold Left 19\nidle 19\nhold Up 114\nidle 41\nhold Left 43\n"
             "idle 26\nhold Up 135\nidle 24\nhold Up 18\nidle 21\nhold Left 40\nidle 24\n"
             "hold Up 115\nidle 33\nhold Right 40\nidle 3\nhold Up 2\nidle 15\nhold Up 178\n"
             "idle 433\n")
    offset = 2124
    doors = {126: (16384, 49152), 661: (6564, 58972), 700: (0, 0)}
    heights = {126: 76, 418: 42, 491: 69, 661: 110, 788: 213, 977: 168, 1053: 212,
               1147: 212, 1334: 149, 1377: 157, 1578: 155, 1642: 92, 1750: 92,
               1780: 151, 1800: 122, 1805: 106, 1830: 123, 1868: 163, 1873: 168,
               1900: 185, 2300: 186}
    steps = sorted(doors.keys() | heights.keys())
    work, saved, samples = from_menu(
        binary, root, files, route, [offset + t for t in steps],
        [offset + t for t in (126, 418, 661, 788, 977, 1147, 1377, 1642, 1750, 1780, 1805, 1830, 1873)],
        offset + 2409, (), (0, 2, 145, -1), keys={offset + 1750: {"Ctrl"}, offset + 1764: set()},
        pawn="Harry save0.Harry3", map_metadata=b"\x0bLEV2_INC_A\0")
    for tick, actors in samples.items():
        step = tick - offset
        player = actors["save0.Harry3"]
        state = "MountFinish" if step in (418, 977) else "PlayerWalking"
        if player["state"] != state:
            raise RuntimeError(f"Expected {state} on the tree route at {tick} in {work}")
        if step in heights and round(player["location"][2] / 1024) != heights[step]:
            raise RuntimeError(f"Missed tree platform at {tick} in {work}")
        if step in doors:
            angles = tuple(actors[f"save0.Mover{i}"]["rotation"][1] % 65536 for i in (23, 24))
            if angles != doors[step]:
                raise RuntimeError(f"Unexpected entrance rotation {angles} at {tick} in {work}")
        if step == 1805 and actors["save0.Star5"]["state"] != "pickupstar":
            raise RuntimeError(f"Missed the second star at {tick} in {work}")
        if ("save0.Star5" in actors) != (step < 1830) or ("save0.savepoint2" in actors) != (step < 1873):
            raise RuntimeError(f"Unexpected star or fourth book lifetime at {tick} in {work}")
    return saved


def courtyard(binary, root, files):
    # Clear the four gnomes. Lift, walk and release each block in turn,
    # then return to the wall switch and leave through the paired doors.
    route = ("idle 32\nhold Up 154\nidle 21\nhold Left 42\nidle 21\nhold LeftMouse 74\nidle 61\n"
             "hold Right 29\nidle 17\nhold LeftMouse 51\nidle 23\nhold Left 24\nidle 8\n"
             "axis MouseY -3\nidle 11\nhold LeftMouse 38\nidle 61\nhold Left 10\nidle 11\n"
             "axis MouseY -5\nidle 11\nhold LeftMouse 42\nidle 264\nhold Right 47\nidle 27\n"
             "axis MouseX -0.4\nhold Up 302\nidle 65\naxis MouseY -8\nidle 16\nhold LeftMouse 164\n"
             "idle 185\nhold Up 62\nidle 52\npress LeftMouse\nidle 194\nhold Left 17\nidle 21\n"
             "axis MouseY -6\nidle 23\nhold LeftMouse 164\nidle 185\nhold Right 15\nidle 24\n"
             "hold Up 70\nidle 39\npress LeftMouse\nidle 233\nhold Left 33\nidle 24\n"
             "axis MouseX -3.8\nhold Up 46\nidle 35\nhold Right 33\nidle 21\naxis MouseY -7\n"
             "idle 24\nhold LeftMouse 173\nidle 191\nhold Right 8\nidle 15\nhold Up 77\nidle 59\n"
             "press LeftMouse\nidle 577\nhold Right 49\nidle 21\nhold Up 49\nidle 24\nhold Right 43\n"
             "idle 18\nhold Up 162\nidle 28\nhold Right 42\nidle 23\nhold Up 152\nidle 29\n"
             "hold Right 43\nidle 16\naxis MouseY 8\nidle 19\nhold LeftMouse 69\nidle 1375\n"
             "hold Left 43\nidle 21\nhold Up 168\nidle 28\nhold Right 43\nidle 22\nhold Up 243\n"
             "idle 528\n")
    offset = 2124
    strikes = {610: 5, 788: 8, 840: 7, 955: 6}
    stunned = {729: 5, 866: 8, 955: 7, 1071: 6}
    gate = {1071: 416, 1117: 522, 1170: 705, 1210: 728}
    raised = {1975: 7, 2753: 6, 3663: 3}
    pistons = {2173: (306, 320, 320), 3003: (319, 315, 320), 4193: (314, 299, 297)}
    barrier = {3873: 448, 3993: 370, 4193: 272}
    exit_doors = {5239: (49152, 49152, 16384), 5409: (16384, 49152, 16384),
                  5799: (16384, 33982, 31554), 5848: (16384, 32768, 32768)}
    final = {5239: "playeraiming", 5289: "CutIdleing", 5848: "CutIdleing",
             5924: "PlayerWalking", 7019: "CutIdleing", 7069: "CutMovingTo", 7149: "CutMovingTo"}
    arrival = (7195, 7369, 7813)
    steps = sorted(strikes.keys() | stunned.keys() | gate.keys() | raised.keys() | pistons.keys()
                   | barrier.keys() | exit_doors.keys() | final.keys() | set(arrival))
    targets = ("Tut1Gnome5", "Tut1Gnome8", "Tut1Gnome7", "Tut1Gnome6",
               "WingardiumBlock7", *([None] * 14), "WingardiumBlock6", *([None] * 16),
               "WingardiumBlock3", *([None] * 17), "spellTrigger3")
    work, saved, samples = from_menu(
        binary, root, files, route, [offset + t for t in steps],
        [offset + t for t in (610, 1071, 1210, 1975, 2173, 2753, 3003, 3663, 4193, 5239,
                              5409, 5848, 7019, 7149, 7195, 7813)],
        offset + 7816, targets, (0, 3, 145, -1), pawn="Harry save0.Harry3",
        progress_frames=6, confirm_delay=130, map_metadata=b"\x0bLEV2_INC_B\0")
    for tick, actors in samples.items():
        step = tick - offset
        if step in arrival:
            if (any(key.startswith("save0.") for key in actors)
                    or actors["Lev2_Inc_B.Harry0"]["state"] != "PlayerWalking"):
                raise RuntimeError(f"Unexpected arrival in Lev2_Inc_B at {tick} in {work}")
            continue

        def height(name):
            return round(actors[f"save0.{name}"]["location"][2] / 1024)

        for events, state in ((strikes, "knockback"), (stunned, "stunned")):
            if step in events and actors[f"save0.Tut1Gnome{events[step]}"]["state"] != state:
                raise RuntimeError(f"Expected gnome {events[step]} in {state} at {tick} in {work}")
        if step in gate and height("Mover60") != gate[step]:
            raise RuntimeError(f"Unexpected gnome gate height at {tick} in {work}")
        if step in raised and height(f"WingardiumBlock{raised[step]}") != 373:
            raise RuntimeError(f"Missed block {raised[step]} at {tick} in {work}")
        if step in pistons:
            levels = tuple(height(f"LoopMover{i}") for i in (3, 4, 5))
            if levels != pistons[step]:
                raise RuntimeError(f"Unexpected pistons {levels} at {tick} in {work}")
        if step == 4193:
            for block, x, y in ((7, -2255, 1766), (6, -2144, 1768), (3, -2032, 1779)):
                position = actors[f"save0.WingardiumBlock{block}"]["location"]
                if tuple(round(v / 1024) for v in position[:2]) != (x, y):
                    raise RuntimeError(f"Block {block} missed its piston at {tick} in {work}")
        if step in barrier and height("Mover52") != barrier[step]:
            raise RuntimeError(f"Unexpected barrier height at {tick} in {work}")
        if step in exit_doors:
            angles = tuple(actors[f"save0.Mover{i}"]["rotation"][1] % 65536 for i in (43, 53, 54))
            if angles != exit_doors[step]:
                raise RuntimeError(f"Unexpected switch and exit angles {angles} at {tick} in {work}")
        if step in final and actors["save0.Harry3"]["state"] != final[step]:
            raise RuntimeError(f"Expected {final[step]} at {tick} in {work}")
        if step == 7019 and actors["save0.Star9"]["state"] != "pickupstar":
            raise RuntimeError(f"Missed the third star at {tick} in {work}")
        if ("save0.Star9" in actors) != (step < 7069):
            raise RuntimeError(f"Unexpected third star lifetime at {tick} in {work}")
    return saved


def rain(binary, root):
    return courtyard(binary, root, tree_book(binary, root, herbology(binary, root)))


if __name__ == "__main__":
    rain(*map(Path, sys.argv[1:]))
