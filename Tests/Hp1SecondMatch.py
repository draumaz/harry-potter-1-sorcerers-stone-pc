"""Win the second HP1 campaign match and enter the first stealth map."""

import sys
from pathlib import Path

from Hp1Bathroom import bathroom
from Hp1Flipendo import from_menu
from Hp1Potions import xyz


def match_keys():
    # Boost with A, steer with arrows and use Ctrl to catch the Snitch in the first window.
    first = """
        A AR ADR ADR ADR ADR ADR ADR ADR ADR ADR ADR ADR ADR ADR ADR
        ARU AR AD A AD AD ARU ADL AU AL AD AL AD A AR A
        A A A A A A A A AL A A AU AD ARU AL AU
        AR ALU A AU U DL A ALU ALU ALU ALU ALU ADL A U ADR
        A A A A A L - A AL A AL AD ADL AD AL ADL
        ADL ALU L ADR AR AR - AD AR ADR ADR ADR ADR ARU ADR AR
        DR AL ADL AL ADL LU AL AL
    """
    keys = {"U": "Up", "D": "Down", "L": "Left", "R": "Right", "A": "A"}
    held = {5476: {"A"}, 5487: {"A", "Left"}, 5505: {"A", "Down", "Left"},
            5534: {"A", "Ctrl"}, 5535: set()}
    for interval, chord in enumerate(first.split()):
        held[4750 + 7 * interval] = {keys[k] for k in chord if k != "-"}
    return held


def second_win(binary, root, files):
    # Catch the Snitch in the first pursuit window, complete the victory lap and enter Lev4_Sneak.
    flight = {
        126: ("GameIntro", "CutIdleing", (478, -1590, -1108)),
        1793: ("GameIntro2", "CutAnimating", (479, -1583, -1108)),
        2064: ("GameIntro3", "FlyingOnPath", (505, -1321, -1074)),
        2734: ("GamePlay", "PlayerWalking", (2100, -128, 206)),
        3352: ("GamePlay", "PlayerWalking", (-1985, -825, -615)),
        3395: ("GameCatch", "Pursue", (-2132, -583, -693)),
        3405: ("GameCatch", "Pursue", (-2132, -517, -678)),
        3412: ("GameWon", "Catching", (-2131, -475, -656)),
        3460: ("GameWon", "Catching", (-2136, -243, -534)),
        3850: ("GameWon", "FlyingOnPath", (468, 1492, -128)),
        4400: ("GameWon", "CutIdleing", (-1920, -940, -128)),
        7400: ("GameWon", "CutIdleing", (706, 1433, -128)),
        8100: ("GameWon", "CutIdleing", (-1928, 1264, -128)),
    }
    snitch = {3352: (-2084, -786, -702), 3395: (-2116, -527, -592),
              3405: (-2130, -462, -577), 3412: (-2139, -423, -571)}
    arrival = {
        8200: ("CutIdleing", (-513, 129, -84), "Dormant", -162),
        8300: ("CutAnimating", (-513, 129, -84), "Dormant", -162),
        8700: ("CutIdleing", (-513, 129, -84), "Dormant", -162),
        8800: ("CutMovingTo", (-356, 130, -83), "CutMovingTo", -123),
        8900: ("CutIdleing", (-204, 131, -84), "CutIdle", -73),
        9100: ("CutAnimating", (-204, 131, -84), "CutAnimating", -73),
        9200: ("PlayerWalking", (-204, 131, -84), "patrol", -58),
    }
    offset = 2124
    ticks = [offset + k for k in sorted(flight.keys() | arrival.keys())]
    work, saved, samples = from_menu(
        binary, root, files, "idle 10000\n", ticks, ticks, offset + 9520, (),
        (64, 3, 217, -1), keys=match_keys(), progress_frames=3,
        pawn="InvisibleHarry Lev4_Sneak.InvisibleHarry0", map_metadata=b"\x0bLEV4_SNEAK\0")
    for tick, actors in samples.items():
        step = tick - offset
        if step in flight:
            referee = actors["save0.QuidditchReferee0"]
            player = actors["save0.BroomHarry0"]
            if (referee["state"], player["state"], xyz(player)) != flight[step]:
                raise RuntimeError(f"Wrong second match state at {step} in {work}")
            if step in snitch and xyz(actors["save0.Snitch1"]) != snitch[step]:
                raise RuntimeError(f"Wrong second match Snitch path at {step} in {work}")
        else:
            player = actors["Lev4_Sneak.InvisibleHarry0"]
            guard = actors["Lev4_Sneak.SneakFilch0"]
            sample = (player["state"], xyz(player), guard["state"], xyz(guard)[0])
            if any(k.startswith("save0.") for k in actors) or sample != arrival[step]:
                raise RuntimeError(f"Wrong stealth arrival at {step} in {work}")
    return saved


def second_match(binary, root):
    return second_win(binary, root, bathroom(binary, root))


if __name__ == "__main__":
    from Hp1Resume import save_checkpoint

    binary, root = map(Path, sys.argv[1:])
    save_checkpoint(binary, root, "second_match", second_match(binary, root))
