"""Continue the HP1 campaign from the grounds to the broom chase."""

import sys
from pathlib import Path

from Hp1Flipendo import from_menu
from Hp1Fountain import fountain


def takeoff(binary, root, files):
    # Walk past the gardener. Wait for control, face the arch and
    # enter the group scene that starts the chase.
    route = ("idle 36\nhold Up 152\nidle 24\nhold Left 44\nidle 27\nhold Up 382\nidle 938\n"
             "hold Right 19\nidle 32\nhold Up 260\nidle 2817\n")
    offset = 2124
    movement = {126: "PlayerWalking", 563: "CutMovingTo", 624: "None", 1112: "None",
                1661: "PlayerWalking", 1905: "PlayerWalking", 2088: "CutMovingTo",
                2210: "None", 2637: "CutMovingTo", 2820: "None", 4040: "CutMovingTo",
                4074: "PlayerWalking"}
    cast = {126: {"CutHagridClippers0": "patrol", "Tut1Ron0": "patrol",
                  "H2Neville0": "patrol", "Tut3Malfoy0": "patrol"},
            1112: {"CutHagridClippers0": "Emoting"},
            1661: {"CutHagridClippers0": "patrol"},
            2210: {"Tut1Ron0": "CutMovingTo"},
            2820: {"Tut1Ron0": "CutIdle", "H2Neville0": "CutIdle", "Tut3Malfoy0": "CutTalking"},
            4040: {"Tut3Malfoy0": "CutMovingTo"}}
    arrival = {4101: ("GameIntro", "Idle", "CutIdleing", -12046),
               4677: ("GameIntro2", "Fly", "CutIdleing", -12046),
               4744: ("GamePlay", "Fly", "PlayerWalking", -11990),
               4800: ("GamePlay", "Fly", "PlayerWalking", -11758),
               5016: ("GamePlay", "Fly", "PlayerWalking", -10564)}
    ticks = [offset + step for step in sorted(movement.keys() | cast.keys() | arrival.keys())]
    work, saved, samples = from_menu(
        binary, root, files, route, ticks, ticks, offset + 5019, (), (0, 0, 155, -1),
        progress_frames=6, map_metadata=b"\x0eLEV2_REMCHASE\0")
    for tick, actors in samples.items():
        step = tick - offset
        if step in movement and actors["save0.Harry0"]["state"] != movement[step]:
            raise RuntimeError(f"Unexpected control state on the grounds at {tick} in {work}")
        for name, state in cast.get(step, {}).items():
            if actors[f"save0.{name}"]["state"] != state:
                raise RuntimeError(f"Expected {state} for {name} at {tick} in {work}")
        if step in arrival:
            if any(key.startswith("save0.") for key in actors):
                raise RuntimeError(f"Actors from the grounds survived travel at {tick} in {work}")
            chase = ("RemembrallReferee0", "BroomDraco0", "BroomHarry0")
            states = tuple(actors[f"Lev2_RemChase.{name}"]["state"] for name in chase)
            x = round(actors["Lev2_RemChase.BroomHarry0"]["location"][0] / 1024)
            if (*states, x) != arrival[step]:
                raise RuntimeError(f"Unexpected takeoff {states}, x={x} at {tick} in {work}")
    return saved


def chase_win(binary, root, files):
    # Hold acceleration through the turns. Trim the approach with two
    # opposite taps, then turn right after the close pass to line up
    # the bump. The final Ctrl press lands in the referee's window.
    offset = 2124
    steering = {
        615: {"A"}, 786: {"A", "Left"}, 799: {"A"}, 838: {"A", "Up"}, 846: {"A"},
        939: {"A", "Right"}, 964: {"A"}, 1044: {"A", "Left"}, 1054: {"A"},
        1134: {"A", "Right"}, 1135: {"A"}, 1137: {"A", "Right"}, 1179: {"A"},
        1250: {"A", "Right"}, 1251: {"A"}, 1254: {"A", "Left"}, 1255: {"A"},
        1352: {"A", "Right"}, 1355: {"A"}, 1490: {"A", "Up", "Left"}, 1503: {"A"},
        1557: {"A", "Left"}, 1571: {"A"}, 1698: {"A", "Ctrl"}, 1710: {"A"}, 1732: set(),
    }
    keys = {offset + step: held for step, held in steering.items()}
    flight = {
        126: ("GameIntro", "Idle", "CutIdleing"),
        670: ("GameIntro2", "Fly", "CutIdleing"),
        767: ("GamePlay", "Fly", "PlayerWalking"),
        1310: ("GamePlay", "Fly", "PlayerWalking"),
        1452: ("GamePlay", "Fly", "PlayerWalking"),
        1570: ("GameBump", "Fly", "Pursue"),
        1697: ("GameBump", "Fly", "Pursue"),
        1700: ("GameBump", "SpinOut", "Pursue"),
        1777: ("GameBump", "SpinOut", "Pursue"),
        1810: ("GameWon", "Idle", "PlayerWalking"),
        2460: ("GameWon", "CutAnimating", "CutIdleing"),
        2520: ("GameWon", "CutIdle", "CutAnimating"),
        2590: ("GameWon", "CutIdle", "CutIdleing"),
    }
    grounds = {2660: ("CutMovingTo", "CutMovingTo"), 2980: ("CutMovingTo", "CutIdle"),
               3115: ("None", "CutTalking"), 3415: ("CutAnimating", "CutTalking"),
               3618: ("None", "CutTalking")}
    ticks = [offset + step for step in sorted(flight.keys() | grounds.keys())]
    work, saved, samples = from_menu(
        binary, root, files, "idle 3338\n", ticks, ticks, offset + 3621, (), (0, 0, 155, -1),
        keys=keys, progress_frames=3, pawn="BroomHarry save0.BroomHarry0",
        map_metadata=b"\x10LEV2_HOGFRONT_3\0")
    for tick, actors in samples.items():
        step = tick - offset
        if step in flight:
            chase = ("RemembrallReferee0", "BroomDraco0", "BroomHarry0")
            states = tuple(actors[f"save0.{name}"]["state"] for name in chase)
            if states != flight[step]:
                raise RuntimeError(f"Unexpected chase {states} at {tick} in {work}")
            if step in (1310, 2590):
                other = "BroomDraco0" if step == 1310 else "ThrownRemembrall0"
                player = actors["save0.BroomHarry0"]["location"]
                target = actors[f"save0.{other}"]["location"]
                separation = tuple(round((a - b) / 1024) for a, b in zip(player, target, strict=True))
                if separation != ((-1, 0, -1) if step == 1310 else (4, 1, -32)):
                    raise RuntimeError(f"Unexpected separation {separation} at {tick} in {work}")
        else:
            if any(key.startswith("save0.") for key in actors):
                raise RuntimeError(f"Chase actors survived travel at {tick} in {work}")
            states = tuple(actors[f"Lev2_HogFront_3.{name}"]["state"]
                           for name in ("Harry0", "H2Neville0"))
            if states != grounds[step]:
                raise RuntimeError(f"Unexpected return {states} at {tick} in {work}")
    return saved


def chase(binary, root):
    return chase_win(binary, root, takeoff(binary, root, fountain(binary, root)))


if __name__ == "__main__":
    chase(*map(Path, sys.argv[1:]))
