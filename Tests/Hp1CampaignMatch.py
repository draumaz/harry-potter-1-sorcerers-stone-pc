"""Win the first HP1 campaign match from the occupied title-menu slot."""

import sys
from pathlib import Path

from Hp1CaveReturn import cave_return
from Hp1Flipendo import from_menu


def chase_keys():
    # Each chord lasts seven steps except the last, released at the catch.
    # A boosts, L/R turn, U/D pitch. Jump (Ctrl) takes the catch.
    course = """
        AL AL A A A A A A A A AU AD AU ADL AU AD
        AU A AU A ALU A AU ALU LU D - ALU A AU D -
        AU AL AU D - - - A AD A ADL A AD AL ADL L
        DR - DL - AD AD AU DL AU AD A D U AD ALU
    """
    keys = {"A": "A", "L": "Left", "R": "Right", "U": "Up", "D": "Down"}
    held = {6674 + 7 * i: {keys[k] for k in chord if k != "-"}
            for i, chord in enumerate(course.split())}
    held.update({7114: set(), 7154: {"Ctrl"}, 7155: set()})
    return held


def win_match(binary, root, files):
    # This save begins in the campaign's opening sequence. Keep both the
    # referee and the broom pawn live through the end of the victory lap.
    flight = {
        126: ("GameIntro", "CutIdleing", (6400, 4096, -1097)),
        610: ("GameIntro2", "CutIdleing", (6400, 4096, -1097)),
        3806: ("GameIntro2", "CutAnimating", (-129, -640, -980)),
        4121: ("GameIntro3", "FlyingOnPath", (313, -640, -939)),
        4549: ("GamePlay", "PlayerWalking", (-624, -1087, -435)),
        4782: ("GamePlay", "PlayerWalking", (-2434, -174, -175)),
        4902: ("GamePlay", "PlayerWalking", (-2302, 612, -199)),
        4991: ("GameCatch", "Pursue", (-1887, 865, -355)),
        5079: ("GameWon", "Catching", (-1566, 930, -499)),
        5214: ("GameWon", "Catching", (-1479, 108, -454)),
        5722: ("GameWon", "FlyingOnPath", (69, 1569, 0)),
        6010: ("GameWon", "FlyingOnPath", (2063, -1163, 0)),
        6656: ("GameWon", "CutIdleing", (755, 1419, 0)),
        7144: ("GameWon", "CutIdleing", (-1412, -1183, 0)),
    }
    snitch = {4902: (-2228, 673, -226), 4991: (-1793, 888, -400), 5214: (-1463, 129, -380)}
    arrival = {7558: "CutMovingTo", 7644: "CutIdleing", 8341: "CutIdleing",
               8935: "PlayerWalking", 11028: "PlayerWalking"}
    offset = 2124
    ticks = [offset + step for step in sorted(flight.keys() | arrival.keys())]
    work, saved, samples = from_menu(
        binary, root, files, "idle 12030\n", ticks, ticks, offset + 11030, (),
        (0, 0, 155, -1), keys=chase_keys(), progress_frames=3, pawn="Harry Lev3_Intro.Harry0",
        map_metadata=b"\x0bLEV3_INTRO\0")

    def position(actor):
        return tuple(round(v / 1024) for v in actor["location"])

    for tick, actors in samples.items():
        step = tick - offset
        if step in flight:
            referee, state, xyz = flight[step]
            player = actors["save0.BroomHarry0"]
            if (actors["save0.QuidditchReferee0"]["state"] != referee
                    or player["state"] != state or position(player) != xyz):
                raise RuntimeError(f"Incorrect campaign match state at {step} in {work}")
            if step in snitch and position(actors["save0.Snitch1"]) != snitch[step]:
                raise RuntimeError(f"Incorrect Snitch path at {step} in {work}")
        else:
            player = actors["Lev3_Intro.Harry0"]
            xyz = (-666, -728, -291) if step == 7558 else (-595, -852, -292)
            if (any(name.startswith("save0.") for name in actors)
                    or player["state"] != arrival[step] or position(player) != xyz):
                raise RuntimeError(f"Incorrect arrival after campaign match at {step} in {work}")
    return saved


def campaign_match(binary, root):
    return win_match(binary, root, cave_return(binary, root))


if __name__ == "__main__":
    campaign_match(*map(Path, sys.argv[1:]))
