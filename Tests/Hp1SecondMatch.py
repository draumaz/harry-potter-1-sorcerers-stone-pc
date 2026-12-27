"""Win the second HP1 campaign match and enter the first stealth map."""

import sys
from pathlib import Path

from Hp1Bathroom import bathroom
from Hp1Flipendo import from_menu
from Hp1Potions import xyz


def match_keys():
    # Boost with A, steer with arrows and use Ctrl to try each catch.
    # Resume the seven-step steering cadence when the catch window closes.
    first = """
        A AR ADR ADR ADR ADR ADR ADR ADR ADR ADR ADR ADR ADR ADR ADR
        ARU AR AD A AD AD ARU ADL AU AL AD AL AD A AR A
        A A A A A A A A AL A A AU AD ARU AL AU
        AR ALU A AU U DL A ALU ALU ALU ALU ALU ADL A U ADR
        A A A A A L - A AL A AL AD ADL AD AL ADL
        ADL ALU L ADR AR AR - AD AR ADR ADR ADR ADR ARU ADR AR
        DR AL ADL AL ADL LU AL AL
    """
    second = "AD AL AD AD AU A AD - D AU AU A AU AU LU AD A ALU AD"
    third = """
        AR A AR AR A ADR ARU ADR AR DR ARU ADR ARU ADR ARU AR
        A A AR A A A A A AD LU - - A A A A AL A
    """
    keys = {"U": "Up", "D": "Down", "L": "Left", "R": "Right", "A": "A"}
    held = {5476: set(), 6075: {"A"}, 7046: set()}
    for start, course in ((4750, first), (6080, second), (6808, third)):
        for interval, chord in enumerate(course.split()):
            held[start + 7 * interval] = {keys[k] for k in chord if k != "-"}
    for tick in (5487, 6209, 6537, 7216, 7292):
        held[tick] = {"Ctrl"}
        held[tick + 1] = set()
    return held


def second_win(binary, root, files):
    # Reacquire the Snitch twice and win in the third catch window.
    flight = {
        126: ("GameIntro", "CutIdleing", (478, -1590, -1108)),
        1793: ("GameIntro2", "CutAnimating", (479, -1583, -1108)),
        2064: ("GameIntro3", "FlyingOnPath", (505, -1321, -1074)),
        2734: ("GamePlay", "PlayerWalking", (2100, -128, 206)),
        3352: ("GameCatch", "Pursue", (-2019, -865, -633)),
        3365: ("GameCatch", "Pursue", (-2069, -819, -681)),
        3951: ("GamePlay", "PlayerWalking", (-314, 1605, -400)),
        4085: ("GameCatch", "Pursue", (569, 1556, -466)),
        4087: ("GameCatch", "Pursue", (580, 1552, -460)),
        4744: ("GamePlay", "PlayerWalking", (745, -986, -671)),
        4922: ("GameCatch", "Pursue", (1914, -847, -745)),
        4924: ("GameCatch", "Pursue", (1928, -843, -745)),
        5168: ("GameCatch", "Pursue", (2609, 248, -857)),
        5170: ("GameWon", "Catching", (2602, 253, -861)),
        5211: ("GameWon", "Catching", (2453, 373, -879)),
        5615: ("GameWon", "FlyingOnPath", (1030, -1660, -128)),
        6132: ("GameWon", "CutIdleing", (45, 1573, -154)),
        9166: ("GameWon", "CutIdleing", (770, -1653, -128)),
        9970: ("GameWon", "CutIdleing", (1867, -1379, -128)),
    }
    snitch = {3365: (-2099, -706, -675), 3951: (-172, 1621, -447), 4087: (670, 1490, -422),
              4924: (2014, -824, -752), 5170: (2504, 300, -867)}
    arrival = {
        10037: ("CutIdleing", (-513, 129, -84), "Dormant", -162),
        10171: ("CutAnimating", (-513, 129, -84), "Dormant", -162),
        10498: ("CutIdleing", (-513, 129, -84), "Dormant", -162),
        10640: ("CutMovingTo", (-446, 129, -84), "CutMovingTo", -145),
        10774: ("CutAnimating", (-204, 131, -84), "CutIdle", -73),
        10953: ("CutAnimating", (-204, 131, -84), "CutAnimating", -73),
        11100: ("PlayerWalking", (-204, 131, -84), "patrol", -31),
    }
    offset = 2124
    ticks = [offset + k for k in sorted(flight.keys() | arrival.keys())]
    work, saved, samples = from_menu(
        binary, root, files, "idle 11636\n", ticks, ticks, offset + 11136, (),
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
