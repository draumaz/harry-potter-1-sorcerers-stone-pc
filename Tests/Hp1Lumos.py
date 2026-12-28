"""Follow the HP1 campaign from the first match to the Lumos lesson."""

import sys
from pathlib import Path

from Hp1CampaignMatch import campaign_match
from Hp1Flipendo import from_menu
from Hp1SchoolBooks import check_grades


def stair_book(binary, root, files):
    # Climb both sides of the main staircase and wait for the upper hall.
    hall = ("idle 1123\nhold Left 16\nidle 21\nhold Up 361\nidle 42\nhold Right 44\n"
            "idle 25\nhold Up 275\nidle 52\nhold Left 42\nidle 21\nhold Up 270\nidle 53\n"
            "hold Left 43\nidle 22\nhold Up 276\nidle 50\nhold Right 43\nidle 26\n"
            "hold Up 551\nidle 661\n")
    # Pass the vases on the far side and keep left of the oncoming student.
    passage = ("hold Up 527\nidle 53\nhold Right 43\nidle 24\nhold Up 229\nidle 45\n"
               "hold Right 43\nidle 24\nhold Up 110\nidle 42\nhold Left 42\nidle 24\n"
               "hold Up 117\nidle 42\nhold Right 31\nidle 23\nhold Up 33\nidle 432\n")
    positions = {
        126: (-690, -684, -292), 315: (-595, -852, -292), 1260: (-595, -852, -292),
        1574: (-643, -1531, -191), 1718: (-676, -1981, -35), 2153: (221, -2017, -35),
        2370: (223, -2459, 92), 2488: (223, -2853, 92), 2884: (-633, -2873, 221),
        3173: (-656, -3369, 348), 3437: (-654, -4229, 477), 3550: (-654, -4402, 476),
        4092: (-654, -4402, 476), 4167: (-654, -4402, 476), 4512: (-669, -5315, 476),
        4801: (-669, -6117, 476), 5096: (51, -6113, 476), 5476: (179, -5759, 476),
        5525: (339, -5752, 444), 5667: (448, -5719, 444), 5678: (462, -5685, 444),
        6200: (471, -5662, 444),
    }
    conversation = {126: "CutMovingTo", 315: "CutTalking", 1260: "CutMovingTo", 1574: "CutIdle"}
    offset = 2124
    ticks = [offset + step for step in sorted(positions)]
    work, saved, samples = from_menu(
        binary, root, files, hall + passage, ticks, ticks, offset + 6203, (),
        (0, 0, 155, -1), same_info=True, map_metadata=b"\x0bLEV3_INTRO\0")
    for tick, actors in samples.items():
        step = tick - offset
        player = actors["save0.Harry0"]
        xyz = tuple(round(v / 1024) for v in player["location"])
        expected = "CutIdleing" if step in (126, 315, 3550, 4092) else "PlayerWalking"
        if xyz != positions[step] or player["state"] != expected:
            raise RuntimeError(f"Unexpected staircase state at {step} in {work}")
        if step in conversation and actors["save0.Tut1Hermione1"]["state"] != conversation[step]:
            raise RuntimeError(f"Unexpected hall conversation at {step} in {work}")
        if step in (5476, 5525):
            student = actors["save0.gen_male_1"]
            if (player["location"][0] > student["location"][0]) != (step == 5525):
                raise RuntimeError(f"Unexpected student crossing at {step} in {work}")
        if ("save0.savepoint3" in actors) != (step < 5678):
            raise RuntimeError(f"Unexpected staircase book lifetime at {step} in {work}")
    return saved


def lumos_drag():
    # Relative mouse input for one crescent. Each segment is horizontal
    # and vertical travel in 640x480 pixels, then its duration at 60 Hz.
    stroke = [
        (-23, 2, 7), (-20, -2, 6), (-21, -6, 7), (-19, -12, 7), (-19, -17, 8), (-14, -25, 8),
        (-11, -25, 8), (-6, -28, 8), (-3, -26, 8), (2, -29, 9), (8, -30, 9), (14, -26, 9),
        (21, -21, 9), (23, -10, 7), (26, -5, 8), (31, -1, 9), (30, 3, 9), (26, 7, 8),
        (22, 10, 7), (17, 14, 7), (11, 10, 5), (-22, -3, 7), (-24, -4, 7), (-22, 1, 7),
        (-23, 1, 7), (-19, 7, 6), (-19, 18, 8), (-15, 19, 7), (-10, 25, 8), (-5, 25, 8),
        (-1, 27, 8), (4, 28, 8), (8, 25, 8), (16, 22, 8), (16, 16, 7), (20, 8, 6),
    ]
    return [(dx / (0.45 * steps), dy / (0.45 * steps))
            for dx, dy, steps in stroke for _ in range(steps)]


def class_route():
    # Two turns around the stairwell, then the long flight up to the hall.
    spiral = ("idle 45\nhold Right 10\nidle 23\nhold Up 53\nidle 36\nhold Right 43\nidle 23\n"
              "hold Up 34\nidle 46\nhold Left 43\nidle 22\nhold Up 75\nidle 47\nhold Left 43\n"
              "idle 24\nhold Up 74\nidle 46\nhold Left 42\nidle 22\nhold Up 73\nidle 46\n"
              "hold Left 43\nidle 22\nhold Up 73\nidle 42\nhold Left 43\nidle 23\nhold Up 73\n"
              "idle 42\nhold Left 43\nidle 24\nhold Up 74\nidle 42\nhold Left 43\nidle 22\n"
              "hold Up 74\nidle 42\nhold Right 43\nidle 24\nhold Up 96\nidle 57\nhold Right 43\n"
              "idle 23\nhold Up 303\nidle 67\nhold Left 43\nidle 24\nhold Up 144\n")
    # The door takes control on approach. The teacher starts each round.
    doorway = "idle 3966\nhold Left 40\nidle 23\nhold Up 135\n"
    drag = lumos_drag()
    lesson = "".join(f"idle {pause}\nhold LeftMouse {len(drag) + 1}\n"
                     for pause in (1457, 1483, 1483, 1483))
    return spiral + doorway + lesson, drag * 4


def learn_lumos(binary, root, files):
    positions = {
        190: (461, -5688, 444), 359: (464, -5530, 444), 507: (369, -5529, 444),
        696: (373, -5307, 509), 885: (593, -5313, 573), 1070: (594, -5536, 637),
        1252: (377, -5534, 700), 1435: (380, -5319, 765), 1620: (602, -5324, 834),
        1803: (595, -5552, 893), 2025: (897, -5559, 893), 2180: (900, -5318, 929),
        2250: (903, -5100, 1022), 2450: (910, -4608, 1149), 2601: (1093, -4612, 1178),
        2654: (1257, -4616, 1259), 2706: (1332, -4618, 1296), 2862: (1666, -4617, 1420),
        3246: (1680, -4786, 1420), 4130: (1680, -4786, 1420), 4700: (843, -4654, 1420),
        5668: (843, -4654, 1420), 6007: (925, -4824, 1421), 6351: (1704, -4896, 1420),
        6535: (1704, -4896, 1420), 6808: (1740, -5120, 1420), 6920: (1925, -5354, 1418),
        7157: (2154, -5254, 1324),
    }
    states = {2706: "CutMovingTo", 2862: "CutTurningTo", 3246: "None", 4130: "CutTurningTo",
              4700: "CutTurningTo", 5668: "None", 6007: "CutMovingTo", 6920: "CutMovingTo",
              7157: "CutIdleing"}
    visitors = {
        3246: ("CutSnape0", "CutAnimating"), 4130: ("Tut1Ron0", "CutTalking"),
        4700: ("Tut1Ron0", "CutTurningTo"), 5668: ("Tut1Hermione0", "CutTalking"),
        6007: ("Tut1Hermione0", "CutMovingTo"), 6535: ("Tut1Hermione0", "CutIdle"),
        7157: ("Tut1Quirrell0", "CutTalking"),
    }
    lesson = {
        7491: "Template", 8158: "Draw", 8427: "Draw", 8596: "Judge",
        9624: "Template", 9994: "Draw", 10185: "Draw", 10354: "Judge",
        11382: "Template", 11694: "Draw", 11943: "Draw", 12112: "Judge",
        # Quirrell's randomized round-3/4 praise clip durations shift round 4's
        # Template->Draw boundary and classroom exit; keep exact state/location checks.
        13383: "Template", 13701: "Draw", 13870: "Judge",
    }
    exit_states = {15200: "CutIdleing", 15302: "CutMovingTo"}
    arrival = {
        15614: ("CutMovingTo", (-31, 2600, -83)), 15682: ("CutMovingTo", (-3, 2375, -83)),
        15911: ("CutIdleing", (9, 2285, -84)),
        16516: ("CutIdleing", (-176, 1904, -84)), 17100: ("CutIdleing", (-176, 1904, -84)),
        17306: ("PlayerWalking", (-176, 1904, -84)), 17730: ("PlayerWalking", (-176, 1904, -84)),
    }
    offset = 2124
    steps = positions.keys() | lesson.keys() | exit_states.keys() | arrival.keys()
    ticks = [offset + step for step in sorted(steps)]
    route, drag = class_route()
    work, saved, samples = from_menu(
        binary, root, files, route + "idle 3791\n", ticks, ticks, offset + 17732, (),
        (0, 0, 205, -1), drag=drag, progress_frames=6, pawn="Harry Lev3_Lumos.Harry3",
        map_metadata=b"\x0bLEV3_LUMOS\0")
    check_grades(work, ["correct"] * 4)
    for tick, actors in samples.items():
        step = tick - offset
        if step in arrival:
            player = actors["Lev3_Lumos.Harry3"]
            xyz = tuple(round(v / 1024) for v in player["location"])
            if ((player["state"], xyz) != arrival[step]
                    or any(name.startswith("save0.") for name in actors)):
                raise RuntimeError(f"Unexpected Lumos arrival at {step} in {work}")
            continue
        if "save0.savepoint3" in actors:
            raise RuntimeError(f"Staircase book returned at {step} in {work}")
        player = actors["save0.Harry0"]
        if step in lesson:
            if (player["state"] != "SpellLearning"
                    or actors["save0.SpellLearnTrigger0"]["state"] != lesson[step]):
                raise RuntimeError(f"Unexpected Lumos round at {step} in {work}")
        elif step in positions:
            xyz = tuple(round(v / 1024) for v in player["location"])
            if xyz != positions[step] or player["state"] != states.get(step, "PlayerWalking"):
                raise RuntimeError(f"Unexpected classroom approach at {step} in {work}")
            if step in visitors:
                name, state = visitors[step]
                if actors[f"save0.{name}"]["state"] != state:
                    raise RuntimeError(f"Unexpected {name} state at {step} in {work}")
        elif player["state"] != exit_states[step] or "save0.SpellLearnTrigger0" in actors:
            raise RuntimeError(f"Unexpected classroom exit at {step} in {work}")
    return saved


def lumos(binary, root):
    return learn_lumos(binary, root, stair_book(binary, root, campaign_match(binary, root)))


if __name__ == "__main__":
    lumos(*map(Path, sys.argv[1:]))
