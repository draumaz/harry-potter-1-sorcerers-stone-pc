"""HP1 broom and Quidditch replays using the unmodified US control bindings."""

import json
import re
import sys
from pathlib import Path

from Hp1Display import RATES
from Hp1Menu import run


def pursuit_keys():
    # Chords of held keys sampled every seven 60 Hz input frames. U/D
    # pitch, L/R turn, A boosts and Z brakes. A dash releases the keys.
    # The two catch attempts use the Jump alias (Ctrl) without steering.
    first = """
        ADL ALU ADL ALU AD AU AD AU AD A AD A AD A AD AL
        AD AU AD A AD A AD A AD A AD A AD AL AD A
        AD A AD AD A AD AL AD AU A AD A AD AR AL LUZ
        LU DL LU DL LU DL ALU AD A ALU A AU A AU AD A
        ADL A D A AD A AD A ADL AU A ARU A ALU ALU AU
        AL ALU L ARU AD A AU A AU A AU ADR - AU AL ARU
        AD AD A AD D ADL AD AU AD AU AD ALU A D A
    """
    second = "AD A AD A AD AR AD AU - - AR AR AR ARU ADR AU ADR AU AD - A"
    keys = {"U": "Up", "D": "Down", "L": "Left", "R": "Right", "A": "A", "Z": "Z"}
    changes = {}
    for start, course in ((705, first), (2084, second)):
        for interval, chord in enumerate(course.split()):
            changes[start + 7 * interval] = {keys[k] for k in chord if k != "-"}
    changes.update({1481: set(), 1627: {"Ctrl"}, 1628: set(), 2080: {"A"},
                    2231: set(), 2351: {"Ctrl"}, 2352: set()})
    return changes


def play_match(binary, root, width, rate):
    # Whole multiples of 20 steps land on exact render frames even at 144
    # and 165 Hz. Keep the scores from *every* step, including 30 Hz catch-up.
    steps = [360, 600, 720, 960, 1200, 1380, 1460, 1480, 1540, 1640, 1820, 2060,
             2100, 2180, 2220, 2240, 2340, 2360, 2400, 2500, 2660, 2820, 3000]
    ticks = [step * rate // 60 for step in steps]
    captures = [step * rate // 60 for step in (1200, 1540, 2100, 2340, 2360, 2500, 2820)]
    work, text = run(binary, root, "Quid_HuffleA", "tick 0.016666667\nidle 3080\n",
                     51 * rate, audio=True, size=(width, 480), render_rate=rate,
                     held_keys=pursuit_keys(), checkpoints=ticks, capture=captures,
                     trace_match=True, trace_rng=True, timeout=900)
    scores = [(int(h), int(a), float(p)) for h, a, p in re.findall(
        r"^<HP1_MATCH> home=(-?\d+) away=(-?\d+) progress=(\S+)$", text, re.M)]
    if len(scores) != 3060:
        raise RuntimeError(f"Missing referee samples in {work}")
    for step, (home, away, progress) in enumerate(scores, 1):
        expected = (0, 0) if step < 2352 else (240, 70)
        catching = 1480 <= step < 2079 or 2230 <= step < 2352
        if ((home, away) != expected or (progress == 100) != catching
                or not 0 <= progress <= 100 or (step >= 2352 and progress != 75)):
            raise RuntimeError(f"Unexpected referee at step {step} in {work}: {scores[step - 1]}")
    points = json.loads((work / "flight.json").read_bytes())["checkpoints"]
    if [p["tick"] for p in points] != ticks:
        raise RuntimeError(f"Missing flight observations in {work}")
    states = {}
    for step, point in zip(steps, points, strict=True):
        actors = {a["id"]: a for a in point["actors"]["value"]}
        player = actors["Quid_HuffleA.BroomHarry0"]
        referee = actors["Quid_HuffleA.QuidditchReferee0"]
        expected = "GamePlay"
        if step <= 600:
            expected = "GameIntro3"
        elif scores[step - 1][2] == 100:
            expected = "GameCatch"
            index = int(step >= 2230)
            if (player["state"] != "Pursue"
                    or f"Quid_HuffleA.baseQHudGame{index}" not in actors):
                raise RuntimeError(f"Missing catch controls at step {step} in {work}")
        elif step >= 2360:
            expected = "GameWon"
            sequence, = [a["sequence"] for a in point["animation"]["value"]
                         if a["id"] == player["id"]]
            if (sequence != ("Catch" if step <= 2400 else "hold")
                    or player["state"] != ("Catching" if step < 2820 else "FlyingOnPath")):
                raise RuntimeError(f"Incorrect victory flight at step {step} in {work}")
        if referee["state"] != expected:
            raise RuntimeError(f"Unexpected match state at step {step} in {work}")
        states[step] = {key: point[key] for key in ("actors", "animation", "audio", "camera")}
    rng = json.loads((work / "rng.json").read_bytes())
    if not rng["enabled"] or len(rng["outputs"]) != 400 or rng["call_count"] <= 400:
        raise RuntimeError(f"Incomplete match random trace in {work}")
    return work, scores, states, (rng["seed"], rng["call_count"], rng["outputs"])


def match_contract(binary, root, cases):
    summary = []
    for width, rate in cases:
        work, scores, states, stream = play_match(binary, root, width, rate)
        if not summary:
            baseline = scores, states, stream
        else:
            if scores != baseline[0]:
                step = next(n for n, pair in enumerate(zip(baseline[0], scores), 1)
                            if pair[0] != pair[1])
                raise RuntimeError(f"Score or pursuit divergence at step {step} in {work}")
            for step, expected in baseline[1].items():
                changes = [key for key, value in expected.items() if states[step][key] != value]
                if changes:
                    raise RuntimeError(f"{changes} diverged at step {step} in {work}")
            if stream != baseline[2]:
                raise RuntimeError(f"Match RNG divergence in {work}")
        summary.append(dict(rate=rate, width=width, steps=len(scores), samples=len(states),
                            score=scores[-1][:2], rng_calls=stream[1], directory=work.name))
        print(summary[-1], flush=True)
        (work.parent / "match-outcome.json").write_text(json.dumps(summary, indent=2) + "\n")


def wide_effects(binary, root):
    # Each sample carries the native consumer, object and call site. Comparing
    # only raw values cannot catch an emitter spending another actor's draws.
    script = "tick 0.016666667\nidle 90\n"
    summary = []
    previews = {}
    baseline = None
    for width, rate in ((640, 60), (1120, 60), (1706, 60), (1120, 240), (1706, 30)):
        steps = list(range(2 if rate == 30 else 1, 60, 2 if rate == 30 else 1))
        ticks = [step * rate // 60 for step in steps]
        work, text = run(binary, root, "Quid_HuffleA", script, rate,
                         size=(width, 480), checkpoints=ticks, render_rate=rate,
                         capture=[s * rate // 60 for s in (4, 20, 40, 58)],
                         trace_rng="effects")
        rng = json.loads((work / "rng.json").read_bytes())
        samples = rng["samples"]
        if (not rng["enabled"] or rng["truncated"] or rng["seed"] != 1
                or len(samples) != rng["call_count"] or len(samples) != len(rng["outputs"])
                or not any((entry["consumer"] or {}).get("native") == "Render/ParticleFX"
                           for entry in samples)):
            raise RuntimeError(f"Incomplete effect random trace in {work}")
        for i, (entry, raw) in enumerate(zip(samples, rng["outputs"], strict=True)):
            if entry["ordinal"] != i or raw != {"ordinal": i, "raw": entry["raw"]}:
                raise RuntimeError(f"Inconsistent effect sample {i} in {work}")
            # The outer frame index differs at 30 and 240 Hz.
            del entry["tick"]
        points = json.loads((work / "flight.json").read_bytes())["checkpoints"]
        if [p["tick"] for p in points] != ticks:
            raise RuntimeError(f"Incomplete effect observations in {work}")
        states = {step: {k: point[k] for k in ("actors", "animation", "audio", "camera")}
                  for step, point in zip(steps, points, strict=True)}
        if baseline is None:
            baseline = samples, states
        else:
            if len(samples) != len(baseline[0]):
                raise RuntimeError(f"Draw count changed to {len(samples)} in {work}")
            for i, (entry, original) in enumerate(zip(samples, baseline[0], strict=True)):
                if entry != original:
                    raise RuntimeError(f"Random consumer changed at draw {i} in {work}")
            for step, actual in states.items():
                if actual != baseline[1][step]:
                    raise RuntimeError(f"Effect state diverged at step {step} in {work}")
        updates = re.findall(r"^<HP1_EFFECT> actor=(\d+) start=(\S+) end=(\S+) particles=(\d+)$",
                             text, re.M)
        if width == 640:
            if updates:
                raise RuntimeError(f"Unexpected display copy at 4:3 in {work}")
        elif (not any(int(n) > 0 and float(end) > float(start) for _, start, end, n in updates)
              or previews.setdefault(width, updates) != updates):
            raise RuntimeError(f"Missing or rate-dependent wide particles in {work}")
        summary.append(dict(width=width, rate=rate, calls=len(samples), points=len(points),
                            display_updates=len(updates), directory=work.name))
        print(summary[-1], flush=True)
        (work.parent / "effects.json").write_text(json.dumps(summary, indent=2) + "\n")


def match_outcome(binary, root):
    match_contract(binary, root, [(640, rate) for rate in (60, *(r for r in RATES if r != 60))])


def match_aspect(binary, root):
    match_contract(binary, root, [(width, 60) for width in (640, 1120, 854, 768, 1706)])


if __name__ == "__main__":
    checks = {"match_outcome": match_outcome, "match_aspect": match_aspect,
              "wide_effects": wide_effects}
    checks[sys.argv[3]](Path(sys.argv[1]), Path(sys.argv[2]))
