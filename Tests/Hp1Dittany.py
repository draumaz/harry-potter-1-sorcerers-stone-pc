"""Carry all four HP1 dungeon ingredients back to class and into the troll chase."""

import sys
from pathlib import Path

from Hp1Bark import check_ingredients
from Hp1Flipendo import from_menu
from Hp1Gallery import gallery
from Hp1Potions import player_at, xyz


def fourth_ingredient(binary, root, files):
    # Leave the upper corridor before the patrol reaches the gate.
    escape = ("idle 47\nhold Up 112\nidle 99\nhold Left 43\nidle 19\nhold Up 225\n"
              "hold Right 43\nidle 16\nhold Up 212\nidle 161\n")
    # Circle the block and move it one grid step.
    block = ("hold Left 43\nidle 22\nhold Up 48\nidle 79\nhold Left 43\nidle 22\nhold Up 128\n"
             "idle 71\nhold Left 43\nidle 19\nhold Up 38\nidle 83\nhold Left 43\nidle 29\n"
             "hold LeftMouse 68\nidle 280\n")
    # Climb the block, the pedestal and the upper ledge.
    mount = ("hold Up 30\npress Ctrl\nhold Up 75\nidle 136\nhold Up 34\npress Ctrl\nhold Up 65\n"
             "idle 221\nhold Up 25\npress Ctrl\nhold Up 73\nidle 155\n")
    # Collect Dittany and return to the classroom.
    take = ("hold Up 209\nidle 249\nhold Up 53\nidle 300\nhold Right 43\nidle 24\nhold Up 205\n"
            "idle 572\nhold Up 133\nidle 4710\n")
    offset = 2124
    positions = {
        126: (-2244, 2362, 925), 387: (-2244, 2007, 925), 698: (-2817, 2012, 925),
        793: (-2976, 2013, 925), 854: (-2976, 1873, 925), 952: (-2976, 1547, 811),
        1048: (-2976, 1337, 652), 1599: (-3111, 1742, 669), 1742: (-3010, 1740, 669),
        2024: (-3002, 1739, 669), 2295: (-3007, 1616, 709), 2348: (-3011, 1613, 696),
        2440: (-3011, 1594, 748), 2542: (-3011, 1450, 802), 2594: (-3011, 1328, 781),
        2707: (-3011, 1305, 844), 2905: (-3011, 1199, 853), 3020: (-3011, 1178, 909),
        3310: (-3011, 500, 924), 3565: (-3011, 414, 949), 3577: (-3011, 374, 949),
        3625: (-3011, 345, 949), 4082: (-2608, 348, 925), 4772: (-2236, 351, 925),
        4788: (-2196, 352, 924), 4874: (-2106, 352, 941), 4921: (-1985, 353, 940),
        6454: (-1927, 272, 940),
    }
    states = {1930: "playeraiming", 2295: "FallingMount", 2348: "MountFinish",
              2594: "MountFinish", 2905: "MountFinish", 4788: "CutIdleing",
              4874: "CutMovingTo", 4921: "CutIdleing", 6454: "CutMovingTo"}
    ghost = {126: ("Idle", -3487), 570: ("patrol", -3544), 793: ("patrol", -3072),
             854: ("patrol", -2911), 952: ("patrol", -2650)}
    gate = {126: 944, 698: 952, 793: 1128, 854: 1102, 952: 944}
    slide = {1930: 1648, 1986: 1629, 2001: 1595, 2024: 1554, 2069: 1552}
    exit_door = {3565: 944, 3577: 946, 3598: 972, 3625: 1036, 3723: 1160}
    teacher = {4788: "patrol", 4921: "CutMovingTo", 4969: "CutTalking",
               6310: "CutIdle", 6454: "CutMovingTo"}
    hall = {6532: ("CutIdleing", -811), 6581: ("CutMovingTo", -737),
            6632: ("CutIdleing", -579), 7435: ("PlayerWalking", -579),
            9513: ("PlayerWalking", -579)}
    steps = (positions.keys() | states.keys() | ghost.keys() | gate.keys() | slide.keys()
             | exit_door.keys() | teacher.keys() | hall.keys())
    ticks = [offset + step for step in sorted(steps)]
    work, saved, samples = from_menu(
        binary, root, files, escape + block + mount + take, ticks, ticks, offset + 9661,
        ("GridMover0",), (0, 3, 217, -1), pawn="Harry Lev3_PreTroll.Harry1",
        map_metadata=b"\x0eLEV3_PRETROLL\0", progress_frames=6)
    check_ingredients(work, 3, mucus=True, dittany=True, pawn="Harry1", points=217)
    for tick, actors in samples.items():
        step = tick - offset
        if step in hall:
            player = actors["Lev3_PreTroll.Harry1"]
            if "save0.Harry0" in actors or (player["state"], xyz(player)[0]) != hall[step]:
                raise RuntimeError(f"Unexpected entrance hall at {step} in {work}")
            continue
        player_at(work, step, actors, positions, states, pawn="Harry0")
        if ("save0.Dittany1" in actors) != (step < 3577):
            raise RuntimeError(f"Unexpected last ingredient at {step} in {work}")
        if step in ghost:
            patrol = actors["save0.BloodyBaron0"]
            if (patrol["state"], xyz(patrol)[0]) != ghost[step]:
                raise RuntimeError(f"Unexpected patrol at {step} in {work}")
        for name, axis, expected in (("Mover10", 2, gate), ("GridMover0", 1, slide),
                                     ("Mover18", 2, exit_door)):
            if step in expected and xyz(actors[f"save0.{name}"])[axis] != expected[step]:
                raise RuntimeError(f"Wrong {name} position at {step} in {work}")
        if step in teacher and actors["save0.CutSnape0"]["state"] != teacher[step]:
            raise RuntimeError(f"Unexpected classroom scene at {step} in {work}")
    return saved


def enter_chase(binary, root, files):
    route = ("idle 931\nhold Up 48\nidle 65\nhold Left 43\nidle 22\nhold Up 294\nidle 253\n"
             "hold Left 43\nidle 23\nhold Up 309\nidle 822\nhold Right 43\nidle 22\n"
             "hold Up 297\nidle 1246\n")
    offset = 2124
    positions = {
        126: (-811, -1126, -228), 189: (-801, -1126, -227), 262: (-579, -1123, -228),
        912: (-579, -1123, -228), 1212: (-437, -1119, -228), 1420: (-431, -1459, -162),
        1637: (-422, -2040, 29), 2190: (-1288, -2047, 29), 2423: (-1433, -2049, 29),
        3166: (-1431, -2172, 50), 3289: (-1426, -2447, 157), 3432: (-1410, -2796, 157),
        3509: (-1557, -2880, 157), 3590: (-1826, -2896, 157),
    }
    states = {126: "CutIdleing", 189: "CutMovingTo", 262: "CutIdleing",
              3432: "CutMovingTo", 3509: "CutMovingTo", 3590: "CutMovingTo"}
    chase = {
        3612: ("PlayerWalking", -3019, "stateIdle", -3384),
        3713: ("CutMovingTo", -2962, "stateIdle", -3384),
        3843: ("None", -2597, "stateIdle", -3384),
        4163: ("CutAnimating", -2597, "CutMovingTo", -3336),
        4233: ("None", -2597, "CutAnimating", -3317),
        4441: ("None", -2597, "CutMovingTo", -3129),
        4686: ("CutTurningTo", -2597, "CutAnimating", -3069),
        4702: ("PlayerWalking", -2597, "stateDoRoar", -3069),
        4742: ("PlayerWalking", -2597, "stateDoRoar", -3069),
    }
    ticks = [offset + step for step in sorted(positions.keys() | chase.keys())]
    work, saved, samples = from_menu(
        binary, root, files, route, ticks, ticks, offset + 4751, (), (0, 3, 217, -1),
        pawn="Harry Lev3_Troll.Harry1", map_metadata=b"\x0bLEV3_TROLL\0", progress_frames=6)
    check_ingredients(work, 3, mucus=True, dittany=True, pawn="Harry1", points=217)
    for tick, actors in samples.items():
        step = tick - offset
        if step in positions:
            player_at(work, step, actors, positions, states)
        else:
            player = actors["Lev3_Troll.Harry1"]
            enemy = actors["Lev3_Troll.BossTrollChase0"]
            sample = (player["state"], xyz(player)[0], enemy["state"], xyz(enemy)[0])
            if "save0.Harry1" in actors or sample != chase[step]:
                raise RuntimeError(f"Unexpected chase entrance at {step} in {work}")
    return saved


def dittany(binary, root):
    classroom = fourth_ingredient(binary, root, gallery(binary, root))
    return enter_chase(binary, root, classroom)


if __name__ == "__main__":
    dittany(*map(Path, sys.argv[1:]))
