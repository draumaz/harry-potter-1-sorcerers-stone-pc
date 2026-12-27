"""Defend the levitation and follow the HP1 campaign into the second match."""

import sys
from pathlib import Path

from Hp1Flipendo import from_menu
from Hp1Potions import player_at, xyz
from Hp1Troll import troll


def check_broom(work):
    from smoke_maps import _read_package
    from spell_interaction_audit import active_exports, overrides

    path, = (work / "Home").rglob("Save/Save0.usa")
    raw, package = _read_package(path, path.name, hp1=True)
    player, = (e for e in active_exports(raw, package, path.name)
               if e["class_path"].casefold() == "harrypotter.broomharry")
    values = overrides(raw, package, path.name, player, hp1_save=True)
    expected = {"numHousePointsHarry": 217, "numHousePointsGryffindor": 217,
                "numStars": 3, "numBeans": 64, "Health": 100}
    if (player["object_path"] != "Save0.BroomHarry0"
            or any(values.get((k, 0)) != v for k, v in expected.items())
            or any(values.get(("bHas" + k, 0)) is not True
                   for k in ("Moly", "Bark", "Mucus", "Dittany"))):
        raise RuntimeError(f"Wrong saved broom inventory in {work}")


def bathroom_fight(binary, root, files):
    # Leave the book before the pursuer catches up. Short casts intercept
    # incoming objects while the club rises and moves over the troll.
    approach = "idle 9\nhold Up 470\nidle 1712\n"
    cover = "hold LeftMouse 5\nidle 19\n" * 240
    offset = 2124
    positions = {
        126: (13532, -2150, -468), 518: (15072, -2150, -468), 586: (15402, -2143, -475),
        620: (15440, -2075, -476), 836: (15330, -2143, -467), 1016: (14539, -2138, -468),
        1461: (15458, -2133, -475), 1584: (15663, -2102, -474), 2354: (15663, -2102, -474),
        6991: (15663, -2102, -474), 7103: (15749, -2153, -453), 7304: (15890, -2138, -476),
        7688: (15724, -2104, -473), 7783: (15663, -2102, -474),
    }
    states = {586: "CutMovingTo", 620: "CutTurningTo", 836: "CutMovingTo",
              1016: "CutAnimating", 1461: "CutMovingTo", 1584: "None", 2354: "None",
              6991: "CutIdleing", 7103: "CutMovingTo", 7304: "None",
              7688: "CutMovingTo", 7783: "CutIdleing"}
    club = {
        2366: (15701, -2140, -515), 2396: (15701, -2140, -515), 3181: (15701, -2140, -398),
        3404: (15701, -2140, -362), 3471: (15701, -2140, -360), 3940: (15701, -2140, -286),
        4007: (15701, -2140, -282), 4064: (15701, -2140, -272), 4342: (15702, -2140, -225),
        4702: (15758, -2119, -220), 5456: (15877, -2076, -205), 6284: (16007, -2029, -184),
        6754: (16079, -2003, -183), 6780: (16081, -2005, -230), 6936: (16372, -2211, -481),
    }
    shots = {2396: 0, 3471: 43, 4342: 78}
    match = {
        7826: ("GameIntro", "CutIdleing", (478, -1590, -1108)),
        9022: ("GameIntro", "CutIdleing", (478, -1590, -1108)),
        9625: ("GameIntro2", "CutAnimating", (479, -1583, -1108)),
        9769: ("GameIntro3", "FlyingOnPath", (564, -1189, -1056)),
        10104: ("GameIntro3", "FlyingOnPath", (3498, -192, 210)),
        10439: ("GamePlay", "PlayerWalking", (2101, -128, 207)),
        10774: ("GamePlay", "PlayerWalking", (57, -131, 207)),
        11109: ("GamePlay", "PlayerWalking", (-2177, -134, 207)),
    }
    ticks = [offset + step for step in sorted(positions.keys() | club.keys() | match.keys())]
    work, saved, samples = from_menu(
        binary, root, files, approach + cover + "idle 3940\n", ticks, ticks, offset + 11130,
        (), (64, 3, 217, -1), pawn="BroomHarry Lev3_Quid2.BroomHarry0",
        map_metadata=b"\x0bLEV3_QUID2\0", progress_frames=3)
    check_broom(work)
    for tick, actors in samples.items():
        step = tick - offset
        if step in match:
            player = actors["Lev3_Quid2.BroomHarry0"]
            referee = actors["Lev3_Quid2.QuidditchReferee0"]
            if (any(k.startswith("save0.") for k in actors)
                    or (referee["state"], player["state"], xyz(player)) != match[step]):
                raise RuntimeError(f"Unexpected second match arrival at {step} in {work}")
            continue
        enemy = actors["save0.BathroomTroll0"]
        if step in positions:
            player_at(work, step, actors, positions, states)
            if step >= 6991 and enemy["state"] != "Concussed":
                raise RuntimeError(f"Missing troll victory at {step} in {work}")
            continue
        weapon = actors["save0.BathroomClub0"]
        motion = "Levitating" if step < 4342 else "MovingState" if step < 6754 else "FallingState"
        ally = "stateHurt" if step in (3404, 3940) else "casting" if step < 6754 else "EndCast"
        if (xyz(weapon) != club[step] or weapon["state"] != motion
                or actors["save0.BathroomRon0"]["state"] != ally
                or enemy["state"] != ("Combat" if step < 6780 else "Concussed")
                or (step in shots and f"save0.spellFastFlip{shots[step]}" not in actors)):
            raise RuntimeError(f"Wrong bathroom combat at {step} in {work}")
    return saved


def bathroom(binary, root):
    return bathroom_fight(binary, root, troll(binary, root))


if __name__ == "__main__":
    bathroom(*map(Path, sys.argv[1:]))
