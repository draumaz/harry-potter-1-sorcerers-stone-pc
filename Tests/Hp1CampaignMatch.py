"""Win the first HP1 campaign match from the occupied title-menu slot."""

import json
import sys
from pathlib import Path

from Hp1CaveReturn import cave_return
from Hp1Flipendo import from_menu


# Wait another third of a second on the title screen. The catch bar has
# random motion. This puts the Snitch in reach on the original Jump step
# relative to the slot load, without changing any of the flight controls.
TITLE_PAUSE = 20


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
    return {step + TITLE_PAUSE: keys for step, keys in held.items()}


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
        5028: ("GameCatch", "Pursue", (-1696, 916, -443)),
        5032: ("GameWon", "Catching", (-1675, 921, -453)),
        5079: ("GameWon", "Catching", (-1566, 930, -499)),
        5214: ("GameWon", "Catching", (-1479, 108, -454)),
        5722: ("GameWon", "FlyingOnPath", (69, 1569, 0)),
        6010: ("GameWon", "FlyingOnPath", (2063, -1163, 0)),
        # QuidCommentator's randomized GameWon clip durations and fGapTime
        # trigger CutScene1 ~0.6 s earlier on this RNG stream; keep exact checks.
        6656: ("GameWon", "CutIdleing", (752, 1420, 0)),
        7144: ("GameWon", "CutIdleing", (-1409, -1184, 0)),
    }
    snitch = {4902: (-2228, 673, -226), 4991: (-1793, 888, -400),
              5028: (-1599, 935, -485), 5032: (-1583, 938, -492), 5214: (-1463, 129, -380)}
    arrival = {7558: "CutMovingTo", 7644: "CutIdleing", 8341: "CutIdleing",
               8935: "PlayerWalking", 11028: "PlayerWalking"}
    offset = 2124 + TITLE_PAUSE
    ticks = [offset + step for step in sorted(flight.keys() | arrival.keys())]
    work, saved, samples = from_menu(
        binary, root, files, "idle 12030\n", ticks, ticks, offset + 11030, (),
        (0, 0, 155, -1), keys=chase_keys(), progress_frames=3, pawn="Harry Lev3_Intro.Harry0",
        map_metadata=b"\x0bLEV3_INTRO\0", title_pause=TITLE_PAUSE)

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
            xyz = (-618, -812, -292) if step == 7558 else (-595, -852, -292)
            if (any(name.startswith("save0.") for name in actors)
                    or player["state"] != arrival[step] or position(player) != xyz):
                raise RuntimeError(f"Incorrect arrival after campaign match at {step} in {work}")
    return saved


def campaign_match(binary, root):
    return win_match(binary, root, cave_return(binary, root))


def compare_matches(binary, root, files):
    from Hp1BroomSchool import check_flight_images
    from Hp1Campaign import checkpoints
    from Hp1Display import RATES

    steps = (2260, 2600, 4700, 5960, 6220, 6540, 6680, 6720, 6840, 6900, 7000, 7100, 7120,
             7140, 7160, 7180, 7260, 7580, 7800, 8120, 8760, 9240, 9740, 9860, 11040, 13140)
    captures = (2260, 5960, 6540, 6720, 6900, 7100, 7140, 7180, 7260, 7800, 8760, 9240)
    steps = tuple(n + TITLE_PAUSE for n in steps)
    captures = tuple(n + TITLE_PAUSE for n in captures)
    total = 13160 + TITLE_PAUSE
    cases = [(640, 60), *((640, rate) for rate in RATES if rate != 60)]
    cases.extend((width, 60) for width in (854, 768, 1120, 1706))
    reference = None
    images = {}
    results = []
    for width, rate in cases:
        # Keep controls in 60 Hz simulation steps. Compare the same completed
        # steps at every render rate. At 30 Hz the slot loads between blits.
        if any(n * rate % 60 for n in (*steps, *captures, total)):
            raise ValueError(f"Nonintegral match checkpoint at {rate} Hz")
        ticks = [n * rate // 60 for n in steps]
        indices = [n * rate // 60 - 1 + int(rate == 30) for n in captures]
        work, saved, actors = from_menu(
            binary, root, files, "idle 12030\n", ticks, indices, total * rate // 60, (),
            (0, 0, 155, -1), keys=chase_keys(), map_metadata=b"\x0bLEV3_INTRO\0",
            pawn="Harry Lev3_Intro.Harry0", progress_frames=3, rate=rate, width=width, trace_rng=True,
            title_pause=TITLE_PAUSE)
        for n, state in ((7140, "GameCatch"), (7260, "GameWon")):
            if actors[(n + TITLE_PAUSE) * rate // 60]["save0.QuidditchReferee0"]["state"] != state:
                raise RuntimeError(f"Expected {state} at {n} in {work}")
        if actors[ticks[-1]]["Lev3_Intro.Harry0"]["state"] != "PlayerWalking":
            raise RuntimeError(f"Missing control after the match in {work}")
        rng = json.loads((work / "rng.json").read_bytes())
        if not rng["enabled"] or rng["call_count"] <= 400 or len(rng["outputs"]) != 400:
            raise RuntimeError(f"Missing campaign match RNG trace in {work}")
        trace = rng["seed"], rng["call_count"], rng["outputs"]
        records = checkpoints(work, ticks)
        if reference is None:
            reference = records, trace, saved
        else:
            baseline, trace_60, slot_60 = reference
            for n, left, right in zip(steps, baseline, records, strict=True):
                for field in ("actors", "audio", "animation", "camera"):
                    if left[field] != right[field]:
                        raise RuntimeError(f"{field} diverged at match step {n} in {work}")
            if trace != trace_60 or saved != slot_60:
                raise RuntimeError(f"Match RNG trace or save mismatch in {work}")
        result = dict(rate=rate, width=width, directory=work.name, checkpoints=len(steps),
                      simulation_steps=total, rng_calls=rng["call_count"],
                      capture_indices=dict(zip(captures, indices, strict=True)))
        if width == 640:
            result["channel_errors"] = check_flight_images(images, work, width, rate, captures, indices)
        results.append(result)
        (work.parent / "campaign-timing.json").write_text(json.dumps(results, indent=2) + "\n")


if __name__ == "__main__":
    binary, root = map(Path, sys.argv[1:3])
    if sys.argv[3:] == ["--timing"]:
        compare_matches(binary, root, cave_return(binary, root))
    elif len(sys.argv) == 3:
        campaign_match(binary, root)
    else:
        raise SystemExit("Expected a player, data root and optional --timing")
