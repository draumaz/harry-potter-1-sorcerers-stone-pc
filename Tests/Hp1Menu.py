"""Exercise HP1 UI and level scripts through the shared native replay reader."""

import configparser
import json
import os
from pathlib import Path
import re
import struct
import subprocess
import sys
import tempfile

from InputScriptSmoke import (
    IST_AXIS, IST_HOLD, IST_PRESS, IST_RELEASE, KEY_IDS, apply_bindings, compile_replay,
    parse_fixture, validate_launch_safe_frames,
)


def overlay_keys(frames, changes):
    # Simultaneous steering and throttle use the same down/hold/up events as
    # the fixture parser. Index by replay frame, before presentation scaling.
    if not changes or min(changes) <= 0 or max(changes) >= len(frames) or changes[max(changes)]:
        raise ValueError("Held keys need an idle launch and a final release")
    previous = set()
    for index, frame in enumerate(frames):
        keys = changes.get(index, previous)
        for key in sorted(previous | keys):
            action = IST_RELEASE if key not in keys else IST_HOLD if key in previous else IST_PRESS
            frame.append((KEY_IDS[key], action))
        previous = keys


def run(binary, root, level, script, ticks, audio=False, checkpoints=(), *,
        slot_files=None, timeout=240, bindings=(), progress_frames=0, live_audio=False,
        drag=(), size=None, render_rate=None, capture=(), trace_rng=False, trace_match=False,
        held_keys=None, advance_slot=None, same_info=False):
    info_time = None
    if same_info and advance_slot is None:
        raise ValueError("An identical metadata rewrite requires a slot advance")
    if advance_slot is not None:
        replaced = {f"Save{advance_slot}.usa", f"GameSaveInfo{advance_slot}"}
        if not slot_files or not replaced.issubset(slot_files):
            raise ValueError("Advancing a save requires the initial world and its metadata")
        if same_info:
            # A book in the same map can preserve every menu field. Require
            # both a new world and a fresh write of those exact field bytes.
            replaced.remove(f"GameSaveInfo{advance_slot}")
    else:
        replaced = set()
    if any(t <= 0 or t >= ticks for t in checkpoints):
        raise ValueError("Fidelity checkpoints must be positive and precede the tick limit")
    tick, frames = parse_fixture(script)
    if held_keys is not None:
        overlay_keys(frames, held_keys)
    if drag:
        held = [frame for frame in frames if any(
            event[:2] == (KEY_IDS["LeftMouse"], IST_HOLD) for event in frame)]
        if len(drag) > len(held):
            raise ValueError("Mouse movement exceeds the held button interval")
        for frame, (dx, dy) in zip(held, drag):
            frame.extend(((KEY_IDS["MouseX"], IST_AXIS, dx), (KEY_IDS["MouseY"], IST_AXIS, dy)))
    validate_launch_safe_frames(frames)
    work = Path(tempfile.mkdtemp(prefix=f"{level}-", dir=os.environ["HP2_ARTIFACT_DIR"]))

    home = work / "Home"
    data = home / ".local/share"
    user = (home / "Library/Application Support/Harry Potter 1/User"
            if sys.platform == "darwin" else data / "harry-potter-1/User")
    user.mkdir(parents=True)
    if bindings or size:
        ini = (root / "System/Default.ini").read_bytes()
        if size:
            ini += (f"\r\n[SDLDrv.SDLClient]\r\nWindowedViewportX={size[0]}\r\n"
                    f"WindowedViewportY={size[1]}\r\n").encode()
        (user / "HP.ini").write_bytes(ini)
        defaults = (root / "System/DefUser.ini").read_text(encoding="latin1")
        (user / "User.ini").write_text(apply_bindings(defaults, bindings), encoding="latin1")
    if slot_files:
        (user / "Save").mkdir()
        for name, payload in slot_files.items():
            target = user / "Save" / name
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(payload)
            if same_info and name == f"GameSaveInfo{advance_slot}":
                info_time = target.stat().st_mtime_ns
    (user / "menu.rep").write_bytes(compile_replay(f"{level}.unr", tick, frames))
    env = dict(os.environ, HOME=str(home), XDG_DATA_HOME=str(data), TMPDIR=str(work),
               HP2_ARTIFACT_DIR=str(work), HP2_CRASH_LOG_DIR=str(work / "Logs"),
               HP2_BACKGROUND="1")
    if trace_match:
        env["HP1_MATCH_TRACE"] = "1"
    if trace_rng:
        env.update(HP2_RNG_TRACE=str(work / "rng.json"), HP2_RNG_TRACE_LIMIT="400")
        if trace_rng == "effects":
            env.update(HP2_RNG_TRACE_LIMIT="200000", HP2_RNG_TRACE_EXTENDED="1",
                       HP1_EFFECT_TRACE="1")
    if checkpoints:
        points = [{"id": f"tick:{n}", "position": "tick", "tick": n} for n in checkpoints]
        manifest = work / "points.json"
        manifest.write_text(json.dumps({"version": 1, "checkpoints": points}), encoding="utf-8")
        env.update(HP2_FIDELITY_REPORT=str(work / "flight.json"), HP2_FIDELITY_CHECKPOINTS=str(manifest))
    else:
        env.update(HP2_CAPTURE_FRAMES=str(work / "capture"), HP2_CAPTURE_FRAME_INDICES="315,399")
    if size and ticks > 620:
        env.update(HP2_CAPTURE_FRAMES=str(work / "capture"), HP2_CAPTURE_FRAME_INDICES="480,550,620")
    if capture:
        env.update(HP2_CAPTURE_FRAMES=str(work / "capture"),
                   HP2_CAPTURE_FRAME_INDICES=",".join(map(str, capture)))
    command = [str(binary), f"-datadir={root}", "-REPLAY=menu", "-window", "-nosound",
               f"-testticks={ticks}", "-log"]
    if render_rate:
        if slot_files:
            env["HP1_POSSESSION_TRACE"] = "1"
        command.extend(["-hp1-timeline", f"-fixed-dt={1/render_rate}"])
    elif size:
        # Offline audio owns the visual clock for this replay. Keep the same
        # fixed host interval to avoid idle throttling on offscreen surfaces.
        command.append(f"-fixed-dt={tick}")
    if progress_frames and audio:
        # LoadMap advances the fade by a fixed 1/30 second per draw.
        env.update(HP2_DETERMINISTIC_VERIFICATION="1", HP2_LOAD_FADE_SCALE="0.25")
    if audio or live_audio:
        command.remove("-nosound")
        env["HP2_VERIFY_AUDIO_STATS"] = "1"
        if live_audio:
            env.pop("HP2_DETERMINISTIC_VERIFICATION", None)
        else:
            env["HP2_DETERMINISTIC_VERIFICATION"] = "1"
    log = work / "menu.log"
    print(f"HP1 {level} replay {command!r} in {work}", flush=True)
    with log.open("wb") as stream:
        result = subprocess.run(command, cwd=work, env=env, stdout=stream,
                                stderr=subprocess.STDOUT, timeout=timeout)
    text = log.read_text(encoding="utf-8", errors="replace")
    if result.returncode or re.search(r"History:|execUndefined|no Rust binding|unrecognized core native", text, re.I):
        raise RuntimeError(f"HP1 replay process failed, see {log}")
    if "<HP1_SCRIPT_BACKEND> data-hp1 reference-interpreter" not in text:
        raise RuntimeError("Missing HP1 interpreter evidence")
    draws = ticks + progress_frames
    if render_rate:
        draws += max(0, ticks * 60 // render_rate - ticks)
    if f"WgpuDrv: frames presented=0 occluded={draws} outdated=0 other_failure=0" not in text:
        raise RuntimeError(f"Expected {draws} offscreen frames, see {log}")
    if slot_files:
        for name, payload in slot_files.items():
            changed = (user / "Save" / name).read_bytes() != payload
            if changed != (name in replaced):
                raise RuntimeError(f"Unexpected save change for {name} in {work}, changed={changed}")
        if advance_slot is not None:
            check_world_save(work, advance_slot)
            info = user / "Save" / f"GameSaveInfo{advance_slot}"
            if same_info and (info_time is None or info.stat().st_mtime_ns <= info_time):
                raise RuntimeError(f"Expected a new write of {info.name} in {work}")
    return work, text


def input_response(binary, root, level, pawn, key, rest, active):
    ticks = [10, 30, 60, 100, 119]
    for action, middle in (("idle 81", rest), (f"hold {key} 80", active)):
        work, text = run(binary, root, level, f"tick 0.05\nidle 20\n{action}\nidle 60\n", 120, checkpoints=ticks)
        if not re.search(r"Possessed PlayerPawn: \w+ " + re.escape(pawn) + r"\b", text):
            raise RuntimeError(f"Missing player pawn on {level}")
        points = json.loads((work / "flight.json").read_bytes())["checkpoints"]
        if [point["tick"] for point in points] != ticks:
            raise RuntimeError(f"Missing input observations in {work}")
        for point, expected in zip(points, [rest, middle, middle, middle, rest], strict=True):
            states = [a["state"] for a in point["actors"]["value"] if a["id"] == pawn]
            sequences = [a["sequence"] for a in point["animation"]["value"] if a["id"] == pawn]
            if states != [expected[0]] or sequences != [expected[1]]:
                raise RuntimeError(f"{level} tick {point['tick']} expected {expected}, got {states}, {sequences}")


def motion(binary, root, level, key, pawn, observations):
    # Keep the initial movement and input probes and cover the entire voiced
    # pause through the next movement. Equal position labels mean stationary.
    ticks = [n for n, _, _ in observations]
    work, text = run(binary, root, level, f"tick 0.05\nidle 20\nhold {key} 80\nidle 360\n",
                     420, audio=True, checkpoints=ticks, size=(1024, 768))
    points = json.loads((work / "flight.json").read_bytes())["checkpoints"]
    if [point["tick"] for point in points] != ticks:
        raise RuntimeError(f"Missing movement observations in {work}")
    positions = {}
    for point, (n, state, label) in zip(points, observations, strict=True):
        actor, = [a for a in point["actors"]["value"] if a["id"] == f"{level}.{pawn}"]
        if actor["state"] != state:
            raise RuntimeError(f"Unexpected pawn state at tick {n} in {work}")
        location = tuple(actor["location"])
        if positions.setdefault(label, location) != location:
            raise RuntimeError(f"Unexpected movement during dialogue at tick {n} in {work}")
    if len(set(positions.values())) != len(positions):
        raise RuntimeError(f"Missing scripted movement in {work}")
    # Commentary can continue after control returns. Only the two opening
    # lines request duration lookups for the scripted handoff.
    verify_dialogue(work, text, 2, text, commentary=level == "Quid_HuffleA")


def surface_lighting(binary, root):
    from Hp1Display import image
    from PIL import ImageStat

    # During the opening camera move, sample the opaque door, gravel and
    # grass in the unmagnified central 4:3 region, inside the letterbox.
    views = {
        120: ((91, 120, 205, 255), (142, 330, 230, 396), (32, 362, 87, 398)),
        180: ((58, 105, 205, 265), (80, 323, 174, 397), (224, 297, 268, 312)),
    }
    for width in (640, 1120):
        work, _ = run(binary, root, "Lev2_Inc_A", "tick 0.016666667\nidle 210\n", 200,
                      size=(width, 480), render_rate=60, capture=tuple(views))
        for tick, patches in views.items():
            frame = image(work, tick)
            if frame.size != (width, 480):
                raise RuntimeError(f"Unexpected capture dimensions at {tick} in {work}")
            left = (width - 640) // 2
            center = frame.crop((left, 0, left + 640, 480))
            for name, box in zip(("door", "gravel", "grass"), patches, strict=True):
                stat = ImageStat.Stat(center.crop(box).convert("L"))
                mean, spread = stat.mean[0], stat.stddev[0]
                print(f"{tick} {width} {name} luminance={mean:.2f} stddev={spread:.2f}")
                if mean < 8 or spread < 2:
                    raise RuntimeError(f"Missing lit {name} texture at {tick} in {work}")


def wide_cutscene(binary, root):
    from Hp1Display import ASPECTS, image
    from PIL import ImageChops, ImageStat

    script = "tick 0.05\nidle 20\nhold LeftMouse 80\nidle 360\n"
    states = {10: "CutMovingTo", 100: "CutIdleing", 230: "CutMovingTo", 265: "CutIdleing"}
    reference = {}
    for width, height in ASPECTS:
        work, _ = run(binary, root, "Lev3_Lumos", script, 280, audio=True,
                      checkpoints=list(states), capture=list(states), size=(width, height))
        points = json.loads((work / "flight.json").read_bytes())["checkpoints"]
        for tick, point in zip(states, points, strict=True):
            actor, = [a for a in point["actors"]["value"] if a["id"] == "Lev3_Lumos.Harry3"]
            if point["tick"] != tick or actor["state"] != states[tick]:
                raise RuntimeError(f"Cutscene movement changed at {tick} in {work}")
            frame = image(work, tick)
            # The bars are still closing in the first shot. The replay
            # diagnostics start below y=680 and are outside the subtitle band.
            bar = 78 if tick == 10 else 90
            scene = frame.crop((0, 0, width, 630))
            if frame.size != (width, height) or scene.getbbox() != (0, bar, width, 630):
                raise RuntimeError(f"Incorrect cinematic framing at {tick} in {work}")
            if tick == 100:
                bounds = frame.crop((0, 630, width, 680)).getbbox()
                if not bounds or abs(bounds[0] + bounds[2] - width) > 4 or bounds[1] == 0 or bounds[3] == 50:
                    raise RuntimeError(f"Clipped or off-center subtitle in {work}")
            elif tick > 100 and frame.crop((0, 630, width, 680)).getbbox():
                raise RuntimeError(f"Unexpected lower bar pixels at {tick} in {work}")
            left = (width - 960) // 2
            view = frame.crop((left, bar, left + 960, height - bar))
            original = reference.setdefault(tick, view)
            if max(ImageStat.Stat(ImageChops.difference(original, view)).mean) > 1.0:
                raise RuntimeError(f"Camera projection changed at {tick} in {work}")
            if tick == 100:
                label = frame.crop((left, 630, left + 960, 680))
                if ImageChops.difference(reference.setdefault("subtitle", label), label).getbbox():
                    raise RuntimeError(f"Subtitle changed with viewport width in {work}")


def projectile(binary, root, size, dx):
    cast = dx is not None
    action = "hold LeftMouse 30" if cast else "idle 31"
    ticks = [85, 105, 121, 123, 124, 125, 126, 127, 128, 145, 175]
    work, text = run(binary, root, "Lev3_DungeonB", f"tick 0.05\nidle 90\n{action}\nidle 60\n",
                     180, checkpoints=ticks, size=size, audio=True, drag=[(dx, 0)] if dx else ())
    if f"SetSceneNode first call: is_ortho=false fx={size[0]} fy={size[1]} " not in text:
        raise RuntimeError(f"Incorrect projectile viewport in {work}")
    points = json.loads((work / "flight.json").read_bytes())["checkpoints"]
    if [p["tick"] for p in points] != ticks:
        raise RuntimeError(f"Incomplete cast observations in {work}")
    trajectory = []
    for point in points:
        n = point["tick"]
        actors = point["actors"]["value"]
        player, = [a for a in actors if a["id"] == "Lev3_DungeonB.harry0"]
        spells = [a for a in actors if a["class"] == "HPBase.spellnone"]
        expected = "playeraiming" if cast and n in (105, 124) else "PlayerWalking"
        if n in (85, 105, 124, 145, 175) and player["state"] != expected:
            raise RuntimeError(f"Incorrect player state at {n} in {work}")
        if len(spells) != int(cast and 123 <= n <= 127):
            raise RuntimeError(f"Unexpected untargeted spell lifetime at {n} in {work}")
        if spells:
            if spells[0]["state"] != "Flying" or not any(spells[0]["velocity"]):
                raise RuntimeError(f"Missing projectile motion at {n} in {work}")
            trajectory.append(spells[0])
    return trajectory


def spell_projection(binary, root):
    from Hp1Display import ASPECTS
    baseline = None
    for size in ASPECTS:
        paths = [projectile(binary, root, size, dx) for dx in (0, 100)]
        if paths[0][0]["velocity"] == paths[1][0]["velocity"]:
            raise RuntimeError(f"Mouse axis did not redirect projectile at {size}")
        if baseline is None:
            baseline = paths
        if paths != baseline:
            raise RuntimeError(f"Projectile trajectory depends on viewport at {size}")


def spell_learning(binary, root):
    # The decoded introduction runs through the previous casting window.
    # Verify both control inputs during the voice clip and exercise actual
    # free casting with the same timeline on a playable map.
    ticks = [85, 105, 124, 145, 175, 260, 265, 295]
    for action, cast in (("idle 31", False), ("hold LeftMouse 30", True)):
        work, text = run(binary, root, "Lev2_Inc_A", f"tick 0.05\nidle 90\n{action}\nidle 200\n",
                         300, checkpoints=ticks, audio=True, size=(1024, 768))
        verify_dialogue(work, text, 1, text)
        points = json.loads((work / "flight.json").read_bytes())["checkpoints"]
        if [p["tick"] for p in points] != ticks:
            raise RuntimeError(f"Incomplete spell observations in {work}")
        for point in points:
            tick = point["tick"]
            actors = point["actors"]["value"]
            classes = {a["class"] for a in actors}
            states = [a["state"] for a in actors if a["id"] == "Lev2_Inc_A.Harry3"]
            expected = "SpellLearning" if tick >= 265 else "None"
            if states != [expected] or ("HPBase.SpellBlackboard" in classes) != (tick >= 265):
                raise RuntimeError(f"Unexpected lesson progress at {tick} in {work}")
            if "HPBase.spellnone" in classes:
                raise RuntimeError(f"Cast during the scripted introduction at {tick} in {work}")
        projectile(binary, root, (1024, 768), 0 if cast else None)


def lesson_drag():
    # Approximate mouse path on the US 1024x768 viewport. Default relative
    # axes move about 0.72 pixels per unit, with positive Y pointing up.
    path = [(484, 410), (451, 453), (459, 515), (466, 568), (402, 549), (356, 500),
            (350, 422), (377, 365), (455, 313), (494, 270), (514, 190), (542, 284),
            (600, 332), (661, 394), (664, 495), (606, 554), (531, 579), (546, 459), (518, 408)]
    drag = [((u - x) / (4 * 0.72), (y - v) / (4 * 0.72))
            for (x, y), (u, v) in zip(path, path[1:]) for _ in range(4)]
    return drag


def lesson_target(binary, root):
    # Complete two rounds and let the third expire. The next short cast
    # reaches the plant before its spikes interrupt the player's aim.
    script = ("tick 0.05\nidle 481\nhold LeftMouse 76\nidle 371\nhold LeftMouse 76\n"
              "idle 1380\nhold LeftMouse 5\nidle 150\n")
    drag = lesson_drag()
    # A 76-tick press emits 75 hold frames. Finish the first gesture
    # without moving the pointer before starting the second.
    gestures = drag + [(0, 0)] * (75 - len(drag)) + drag
    ticks = [550, 980, 1380, 2380, 2394, 2396, 2398, 2440]
    baseline = None
    for width in (1024, 1366, 1229, 1792, 2731):
        work, text = run(binary, root, "Lev2_Inc_A", script, 2450, audio=True, checkpoints=ticks,
                         drag=gestures, size=(width, 768), timeout=420)
        grades = re.findall(r"^Playing sound spell_trace_(incorrect|correct)\s*$", text, re.M)
        if grades != ["correct", "correct", "incorrect"]:
            raise RuntimeError(f"Unexpected lesson grades {grades} in {work}")
        points = json.loads((work / "flight.json").read_bytes())["checkpoints"]
        if [p["tick"] for p in points] != ticks:
            raise RuntimeError(f"Incomplete target replay in {work}")
        trajectory = []
        target = None
        for point in points:
            tick = point["tick"]
            actors = {a["id"]: a for a in point["actors"]["value"]}
            state = actors["Lev2_Inc_A.Harry3"]["state"]
            if tick < 2380:
                if state != "SpellLearning" or actors["Lev2_Inc_A.SpellLearnTrigger1"]["state"] != "Draw":
                    raise RuntimeError(f"Missing spell round at {tick} in {work}")
                continue
            expected = "PlayerWalking" if tick in (2380, 2440) else "playeraiming"
            if state != expected:
                raise RuntimeError(f"Unexpected casting state {state} at {tick} in {work}")
            spells = [a for a in actors.values() if a["class"] == "HPBase.spellIncendio"]
            if len(spells) != int(tick in (2394, 2396)):
                raise RuntimeError(f"Unexpected spell lifetime at {tick} in {work}")
            if spells:
                if spells[0]["state"] != "Flying" or not any(spells[0]["velocity"]):
                    raise RuntimeError(f"Inactive spell at {tick} in {work}")
                trajectory.append(spells[0])
            bush = actors.get("Lev2_Inc_A.SpikyBush7")
            if tick < 2398:
                if not bush or bush["class"] != "Hub2.SpikyBush":
                    raise RuntimeError(f"Missing target before impact in {work}")
                target = bush["location"]
            elif bush or not any(a["class"] == "Hub2.SpikyBushNoThorns" and a["location"] == target
                                 for a in actors.values()):
                raise RuntimeError(f"Missing target replacement at {tick} in {work}")
        if baseline is None:
            baseline = trajectory, target
        if baseline != (trajectory, target):
            raise RuntimeError(f"Viewport changed targeted spell at width {width} in {work}")


def render_rng(binary, root):
    from Hp1Display import RATES

    # Include the first tick at rates that can sample it exactly. Compare
    # fractional cadence groups only where both clocks meet.
    script = "tick 0.016666667\nidle 130\n"
    reference = {}
    stream = None
    for rate in (60, *(r for r in RATES if r != 60)):
        steps = [step for step in (*range(1, 10), 20, 40, 60, 90, 100) if step * rate % 60 == 0]
        ticks = [step * rate // 60 for step in steps]
        work, _ = run(binary, root, "Lev2_Inc_A", script, rate * 2, audio=True,
                      checkpoints=ticks, size=(1024, 768), render_rate=rate, trace_rng=True)
        rng = json.loads((work / "rng.json").read_bytes())
        if not rng["enabled"] or len(rng["outputs"]) != 400 or rng["call_count"] <= len(rng["outputs"]):
            raise RuntimeError(f"Incomplete RNG evidence in {work}")
        observed = (rng["seed"], rng["call_count"], rng["outputs"])
        if stream is None:
            stream = observed
        if stream != observed:
            raise RuntimeError(f"RNG divergence at {rate} Hz after 120 steps in {work}")
        points = json.loads((work / "flight.json").read_bytes())["checkpoints"]
        if [p["tick"] for p in points] != ticks:
            raise RuntimeError(f"Incomplete initial timeline in {work}")
        for step, point in zip(steps, points, strict=True):
            sample = {key: point[key] for key in ("actors", "animation", "audio", "camera")}
            if rate == 60:
                reference[step] = sample
            elif sample != reference[step]:
                raise RuntimeError(f"Initial state changed at step {step} and {rate} Hz in {work}")


def match_timing(binary, root):
    from Hp1Display import RATES

    # One 60 Hz input stream. The opening camera path releases the pawn
    # before steering starts. Collect scores on every simulated step, including
    # intermediate steps in 30 Hz callbacks, and world state at whole seconds.
    level = "Quid_HuffleA"
    script = ("tick 0.016666667\nidle 720\nhold Left 42\nhold Down 38\nhold A 345\n"
              "hold Right 40\nhold Up 35\nhold Z 80\nidle 240\n")
    seconds = (1, 5, 10, *range(11, 24))
    reference = {}
    results = []
    for rate in (60, 30, 240, *(r for r in RATES if r not in (60, 30, 240))):
        ticks = [s * rate for s in seconds]
        work, text = run(binary, root, level, script, 24 * rate, checkpoints=ticks,
                         render_rate=rate, trace_match=True, trace_rng=True, timeout=500)
        rng = json.loads((work / "rng.json").read_bytes())
        if not rng["enabled"] or len(rng["outputs"]) != 400 or rng["call_count"] <= 400:
            raise RuntimeError(f"Incomplete match RNG record in {work}")
        stream = (rng["seed"], rng["call_count"], rng["outputs"])
        if rate == 60:
            baseline_rng = stream
        elif stream != baseline_rng:
            raise RuntimeError(f"Match RNG divergence at {rate} Hz in {work}")
        counters = [(int(h), int(a), float(p)) for h, a, p in re.findall(
            r"^<HP1_MATCH> home=(-?\d+) away=(-?\d+) progress=(\S+)$", text, re.M)]
        if len(counters) != 1440 or any(h or a or not 0 <= p <= 100 for h, a, p in counters):
            raise RuntimeError(f"Expected 24 seconds of scoreless pursuit in {work}")
        peak = max(p for _, _, p in counters)
        if counters[0][2] or peak <= 0 or counters[-1][2]:
            raise RuntimeError(f"Missing pursuit gain and loss in {work}")
        if rate == 60:
            baseline = counters
        elif counters != baseline:
            first = next(i for i, pair in enumerate(zip(counters, baseline), 1) if pair[0] != pair[1])
            raise RuntimeError(f"Referee diverged at simulation step {first}, {rate} Hz in {work}")

        points = json.loads((work / "flight.json").read_bytes())["checkpoints"]
        if [p["tick"] for p in points] != ticks:
            raise RuntimeError(f"Missing match observations in {work}")
        motion = {name: set() for name in ("BroomHarry0", "Quaffle0", "Snitch1")}
        targets = set()
        speeds = {}
        for second, point in zip(seconds, points, strict=True):
            actors = {a["id"]: a for a in point["actors"]["value"]}
            pawn = actors[f"{level}.BroomHarry0"]
            referee = actors[f"{level}.QuidditchReferee0"]
            if referee["state"] != ("GameIntro3" if second < 12 else "GamePlay"):
                raise RuntimeError(f"Unexpected referee state at {second}s in {work}")
            expected = "FlyingOnPath" if second < 12 else "hit" if second == 23 else "PlayerWalking"
            if pawn["state"] != expected:
                raise RuntimeError(f"Unexpected broom state at {second}s in {work}")
            if second >= 12:
                for name in motion:
                    motion[name].add(tuple(actors[f"{level}.{name}"]["location"]))
                targets.update(a["id"] for a in actors.values() if a["state"] == "HoopNextToHit")
            speeds[second] = sum(v * v for v in pawn["velocity"])
            sequence, = [a["sequence"] for a in point["animation"]["value"] if a["id"] == pawn["id"]]
            required = {16: "Boost", 21: "Brake", 23: "Bump"}.get(second)
            if required and sequence != required:
                raise RuntimeError(f"Expected {required} at {second}s in {work}")
            sample = {key: point[key] for key in ("actors", "animation", "camera", "audio")}
            if rate == 60:
                reference[second] = sample
            else:
                drift = [key for key in sample if sample[key] != reference[second][key]]
                if drift:
                    raise RuntimeError(f"{drift} diverged at {second}s and {rate} Hz in {work}")
        if min(map(len, motion.values())) < 8 or len(targets) < 5 or speeds[16] <= speeds[21]:
            raise RuntimeError(f"Missing player, ball, hoop or brake response in {work}")
        results.append(dict(rate=rate, steps=len(counters), samples=len(points), peak=peak,
                            hoops=len(targets), rng_calls=rng["call_count"], directory=work.name))
        report = Path(os.environ["HP2_ARTIFACT_DIR"]) / "match-timing.json"
        report.write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")


def target_timing(binary, root):
    # Replay the same 60 Hz inputs through the lesson, its cutscene, the
    # first targeted cast and the retaliating spikes. Use even simulation
    # steps so a 30 Hz callback ends exactly at each sampled boundary.
    script = ("tick 0.016666667\nidle 1443\nhold LeftMouse 228\nidle 1117\nhold LeftMouse 228\n"
              "idle 4144\nhold LeftMouse 15\nidle 450\n")
    drag = [(x / 3, y / 3) for x, y in lesson_drag() for _ in range(3)]
    gestures = drag + [(0, 0)] * (227 - len(drag)) + drag
    states = {
        1650: "SpellLearning", 2940: "SpellLearning", 4140: "SpellLearning",
        4800: "SpellLearning", 6200: "None", 6700: "CutIdleing", 7150: "PlayerWalking",
        7162: "playeraiming", 7182: "playeraiming", 7184: "playeraiming",
        7194: "playeraiming", 7196: "playeraiming", 7218: "playeraiming", 7320: "hit",
    }
    reference = {}
    for rate in (60, 30, 240):
        ticks = [step * rate // 60 for step in states]
        work, text = run(binary, root, "Lev2_Inc_A", script, 7350 * rate // 60,
                         audio=True, checkpoints=ticks, drag=gestures, size=(1024, 768),
                         render_rate=rate, timeout=750)
        grades = re.findall(r"^Playing sound spell_trace_(incorrect|correct)\s*$", text, re.M)
        if grades != ["correct", "correct", "incorrect"]:
            raise RuntimeError(f"Unexpected timed lesson grades {grades} in {work}")
        points = json.loads((work / "flight.json").read_bytes())["checkpoints"]
        if [p["tick"] for p in points] != ticks:
            raise RuntimeError(f"Missing timed combat samples in {work}")
        for step, point in zip(states, points):
            records = point["actors"]["value"]
            actors = {a["id"]: a for a in records}
            if actors["Lev2_Inc_A.Harry3"]["state"] != states[step]:
                raise RuntimeError(f"Unexpected player state at step {step} in {work}")
            if step == 7150:
                target = actors["Lev2_Inc_A.SpikyBush7"]["location"]
            spells = [a for a in records if a["class"] == "HPBase.spellIncendio"]
            if len(spells) != int(step in (7184, 7194)):
                raise RuntimeError(f"Unexpected projectile lifetime at step {step} in {work}")
            if spells and (spells[0]["state"] != "Flying" or not any(spells[0]["velocity"])):
                raise RuntimeError(f"Stationary projectile at step {step} in {work}")
            if 7150 <= step < 7196 and actors["Lev2_Inc_A.SpikyBush7"]["location"] != target:
                raise RuntimeError(f"Target moved before impact in {work}")
            if step >= 7196:
                replacement = actors["Lev2_Inc_A.SpikyBushNoThorns0"]
                if ("Lev2_Inc_A.SpikyBush7" in actors or replacement["state"] != "Wilted"
                        or replacement["location"] != target):
                    raise RuntimeError(f"Target impact mismatch at step {step} in {work}")
            sample = {key: point[key] for key in ("actors", "animation", "audio", "camera")}
            if rate == 60:
                reference[step] = sample
            else:
                differences = [key for key in sample if sample[key] != reference[step][key]]
                if differences:
                    raise RuntimeError(f"{differences} diverged at step {step} and {rate} Hz in {work}")


def spell_lesson(binary, root, size=None, render_rate=None):
    drag = lesson_drag()
    script = "tick 0.05\nidle 481\nhold LeftMouse 76\nidle 350\n"
    if render_rate:
        script = "tick 0.016666667\nidle 1443\nhold LeftMouse 228\nidle 1050\n"
        drag = [(x/3, y/3) for x, y in drag for _ in range(3)]
    label_size = None
    for accepted in ((True,) if size or render_rate else (False, True)):
        ticks = [399, 480, 550, 560, 680] + ([849] if accepted else [])
        limit = 860 if accepted else 700
        if render_rate:
            ticks = [t * render_rate // 20 for t in (400, 480, 550, 560, 680, 848)]
            limit = 43 * render_rate
        work, text = run(binary, root, "Lev2_Inc_A", script, limit, audio=True, checkpoints=ticks,
                         drag=drag if accepted else (), timeout=420, size=size, render_rate=render_rate)
        if size:
            from PIL import Image
            for n in (480, 550, 620):
                with Image.open(work / "capture" / f"frame_{n:06}.png") as frame:
                    if frame.size != size:
                        raise RuntimeError(f"Wrong lesson viewport in {work}")
                    if n == 550:
                        # Bound the yellow lower-left label without saving its content.
                        region = frame.convert("RGB").crop((0, size[1] - 80, 600, size[1]))
                        mask = region.convert("L")
                        mask.putdata([255 if r > 210 and g > 210 and b < 70 else 0
                                      for r, g, b in region.getdata()])
                        bounds = mask.getbbox()
                        if not bounds or bounds[3] == region.height:
                            raise RuntimeError(f"Missing or clipped lesson HUD in {work}")
                        label_size = (bounds[2] - bounds[0], bounds[3] - bounds[1])
        points = json.loads((work / "flight.json").read_bytes())["checkpoints"]
        if [point["tick"] for point in points] != ticks:
            raise RuntimeError(f"Incomplete lesson observations in {work}")
        states = ["Template", "Draw", "Draw", "Judge", "Judge"] + (["Template"] if accepted else [])
        for point, expected in zip(points, states, strict=True):
            actors = {a["id"]: a["state"] for a in point["actors"]["value"]}
            if (actors.get("Lev2_Inc_A.SpellLearnTrigger1") != expected
                    or actors.get("Lev2_Inc_A.Harry3") != "SpellLearning"
                    or "Lev2_Inc_A.SpellBlackboard0" not in actors):
                raise RuntimeError(f"Incorrect lesson state at {point['tick']} in {work}")
        grades = re.findall(r"^Playing sound spell_trace_(incorrect|correct)\s*$", text, re.M)
        if grades != ["correct" if accepted else "incorrect"]:
            raise RuntimeError(f"Unexpected spell verdict {grades} in {work}")
        if ("<HP1_LAYER2> AllDialog.Spells5 " in text) != accepted:
            raise RuntimeError(f"Spell feedback mismatch in {work}")
    return label_size


def indexed_thumbnail():
    # Same 40-byte DIB header, 256-entry palette and bottom-up 128x128
    # scanlines as the US slot thumbnails. Use four synthetic colors.
    colors = [(0, 0, 0), (247, 14, 237), (5, 221, 243), (228, 241, 9), (13, 246, 24)]
    palette = b"".join(bytes((b, g, r, 0)) for r, g, b in colors).ljust(1024, b"\0")
    rows = bytes([3] * 64 + [4] * 64) * 64 + bytes([1] * 64 + [2] * 64) * 64
    return colors[1:], (struct.pack("<2sIII", b"BM", 1078 + len(rows), 0, 1078)
            + struct.pack("<IiiHHIIiiII", 40, 128, 128, 1, 8, 0, len(rows), 0, 0, 0, 0)
            + palette + rows)


def slot_palette(binary, root):
    from Hp1Display import image

    metadata = struct.pack("<4i", 17, 2, 31, 7) + b"\x09Lev_Tut1\0"
    colors, bitmap = indexed_thumbnail()
    for width in (1024, 1366, 1228, 1792, 2730):
        left = (width - 1024) // 2
        # The level-wide file uses the mixed case on the US disc. The
        # slot page tries the checkpoint first and then the level.
        level_only = width in (1366, 2730)
        filename = "SGS Lev_tut1.bmp" if level_only else "SGS Lev_Tut17.bmp"
        expected = [r"..\Save\SGS Lev_Tut17.bmp"]
        if level_only:
            expected.append(r"..\Save\SGS Lev_Tut1.bmp")
        script = f"tick 0.10\nidle 320\nmouse {left + 530} 595\nidle 2\npress LeftMouse\nidle 100\n"
        work, text = run(binary, root, "startup", script, 400, size=(width, 768),
                         audio=True, capture=[399],
                         slot_files={"GameSaveInfo0": metadata, filename: bitmap})
        attempts = re.findall(r"^Trying Thumbnail File :(.*)$", text, re.M)
        loaded = re.findall(r"^Loaded Thumbnail File :(.*)$", text, re.M)
        if ("ChangePage Transient.FESlotPage" not in text
                or attempts != expected or loaded != expected[-1:]):
            raise RuntimeError(f"Unexpected thumbnail attempts {attempts} or result {loaded} in {work}")
        frame = image(work, 399)
        if frame.size != (width, 768):
            raise RuntimeError(f"Incorrect slot page viewport in {work}")
        # The first slot is centered at (227, 246) on the 4:3 page.
        # Sample the interiors to allow for filtering at the edges.
        for (x, y), color in zip(((170, 190), (281, 190), (170, 301), (281, 301)), colors, strict=True):
            area = frame.crop((left + x - 30, y - 30, left + x + 30, y + 30))
            if any(abs(value - target) > 5
                   for limits, target in zip(area.getextrema(), color, strict=True) for value in limits):
                raise RuntimeError(f"Incorrect indexed thumbnail at {x}, {y} in {work}")


def slot_metadata(binary, root):
    # Synthetic sidecar using the five reflected Engine.GameSaveInfo fields.
    # No world save or user data is required. The level and save point must
    # direct the script to the matching BMP on its first attempt.
    metadata = struct.pack("<4i", 17, 2, 31, 7) + b"\x09Lev_Tut1\0"
    pixels = bytes([10, 80, 220] * 64)
    bitmap = (struct.pack("<2sIII", b"BM", 54 + len(pixels), 0, 54)
              + struct.pack("<IiiHHIIiiII", 40, 8, 8, 1, 24, 0, len(pixels), 0, 0, 0, 0)
              + pixels)
    filename = "SGS Lev_Tut17.bmp"
    work, text = run(binary, root, "startup",
                     "tick 0.05\nidle 320\nmouse 530 595\nidle 2\npress LeftMouse\nidle 100\n",
                     400, slot_files={"GameSaveInfo0": metadata, filename: bitmap})
    if "ChangePage Transient.FESlotPage" not in text:
        raise RuntimeError(f"Missing slot page in {work}")
    attempted = re.findall(r"^Trying Thumbnail File :(.*)$", text, re.M)
    if not attempted or set(attempted) != {rf"..\Save\{filename}"} or "Core.Error.NoFindImport" in text:
        raise RuntimeError(f"Thumbnail lookup failed for slot zero in {work}: {attempted}")


def check_world_save(work, slot=0):
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "Build"))
    from package79_reference import PackageReader

    package_path, = (work / "Home").rglob(f"Save/Save{slot}.usa")
    package = PackageReader(package_path.name, package_path.read_bytes()).read()
    summary = package["summary"]
    imports = {entry["object_path"] for entry in package["imports"]}
    levels = [entry["object_path"] for entry in package["exports"] if entry["class_path"] == "Engine.Level"]
    if ((summary["version"], summary["licensee"]) != (76, 0) or levels != [f"Save{slot}.MyLevel"]
            or not {"HPBase", "HarryPotter"} <= imports or "HGame" in imports):
        raise RuntimeError(f"Incorrect HP1 snapshot identity in {package_path}")
    return package_path


def save_roundtrip(binary, root, render_rate=None):
    # The replay issues actual engine commands via isolated user bindings.
    # Saving and map loading draw additional progress frames on this route.
    script = "tick 0.05\nidle 20\nhold A 35\nidle 4\npress F5\nidle 32\npress F9\nidle 65\n"
    ticks = [60, 94, 95, 125]
    limit = 130
    if render_rate:
        # Save on simulation step 181 and reload on 284. The preceding
        # snapshot and the reload are visible even at two steps per draw.
        script = "tick 0.016666667\nidle 60\nhold A 105\nidle 14\npress F5\nidle 101\npress F9\nidle 120\n"
        # game_tick_owner starts each interval with a step. Sample the last
        # draw in that interval, even if the next one straddles its boundary.
        steps = (180, 282, 284, 374)
        ticks = [n * render_rate // 60 for n in steps]
        if tuple((tick * 60 + render_rate - 1) // render_rate for tick in ticks) != steps:
            raise RuntimeError(f"Cannot sample every save checkpoint at {render_rate} Hz")
        limit = 390 * render_rate // 60
    work, text = run(binary, root, "Lev_Tut2", script, limit, audio=True, checkpoints=ticks,
                     render_rate=render_rate,
                     bindings=("F5=SAVEGAME 0", "F9=LOADGAME 0"), progress_frames=6,
                     slot_files={"cache/sentinel.txt": b"untouched", "Test_pa.usa": b"unrelated"})
    snapshot = check_world_save(work)
    cache = snapshot.parent / "cache"
    if list(cache.iterdir()) != [cache / "sentinel.txt"] or "Persistent Actor file" in text:
        raise RuntimeError(f"HP1 accessed the HP2 persistent actor cache in {work}")
    if "Loading game slot 0" not in text or "Possessed PlayerPawn: BroomHarry Save0.BroomHarry0" not in text:
        raise RuntimeError(f"Saved pawn was not possessed in {work}")
    points = json.loads((work / "flight.json").read_bytes())["checkpoints"]
    if [point["tick"] for point in points] != ticks:
        raise RuntimeError(f"Missing snapshot checkpoints in {work}")

    def actors(point, level):
        records = point["actors"]["value"]
        result = {a["id"].removeprefix(level + "."): a for a in records}
        if len(result) != len(records) or "BroomHarry0" not in result:
            raise RuntimeError(f"Incomplete actor identities at tick {point['tick']}")
        return result

    saved = actors(points[0], "Lev_Tut2")
    moved = actors(points[1], "Lev_Tut2")
    loaded = actors(points[2], "Save0")
    later = actors(points[3], "Save0")
    if saved.keys() != moved.keys() or saved.keys() != loaded.keys() or len(saved) != 516:
        raise RuntimeError(f"Actor set mismatch in {work}")
    if not any(a["location"] != moved[key]["location"] for key, a in saved.items()):
        raise RuntimeError(f"No movement between save and load in {work}")
    if render_rate:
        # Check deserialization *before* stock Game.Login resets the broom
        # pawn's roll. The original 20 Hz round trip still compares all fields.
        transitions = re.findall(r"^<HP1_POSSESS> login_before=(-?\d+) login_after=(-?\d+)$", text, re.M)
        if (saved["BroomHarry0"]["rotation"][2] != 65534
                or transitions != [("0", "0"), ("65534", "0")]):
            raise RuntimeError(f"Incorrect pre-login restore or script rotation in {work}")
    for key, before in saved.items():
        for field in ("class", "location", "rotation", "velocity", "state"):
            # HP1 PlayerPawn.Possess calls StartWalk on login.
            expected = "PlayerWalking" if (key, field) == ("BroomHarry0", "state") else before[field]
            if render_rate and (key, field) == ("BroomHarry0", "rotation"):
                expected = [*before[field][:2], 0]
            if loaded[key][field] != expected:
                raise RuntimeError(f"Restore mismatch for {key}.{field} in {work}")
    if later["BroomHarry0"]["location"] == loaded["BroomHarry0"]["location"]:
        raise RuntimeError(f"No pawn movement after restore in {work}")

    if render_rate:
        return [saved, moved, loaded, later], snapshot.read_bytes()
    cold_load(binary, root, snapshot.read_bytes())


def cold_load(binary, root, snapshot, *, position=0, pawn="BroomHarry", actor="BroomHarry0"):
    # A second process gets only the world package. Supply a valid backup
    # alongside the wrong-version probe to catch any HP2 recovery fallback.
    foreign = snapshot[:4] + struct.pack("<H", 79) + snapshot[6:]
    wrong_class = snapshot.replace(b"\x06Level\0", b"\x06Lavel\0")
    if wrong_class == snapshot:
        raise RuntimeError("Missing Level name in snapshot")
    # The stock menu also travels by filename, bypassing the LOADGAME command.
    for version, payload, request in (
        ("76", snapshot, f"-LOAD={position}"),
        ("79", foreign, f"-LOAD={position}"),
        ("76-class", wrong_class, f"-LOAD={position}"),
        ("79-url", foreign, f"save{position}.usa"),
    ):
        work = Path(tempfile.mkdtemp(prefix=f"cold-v{version}-", dir=os.environ["HP2_ARTIFACT_DIR"]))
        home = work / "Home"
        data = home / ".local/share"
        user = (home / "Library/Application Support/Harry Potter 1/User"
                if sys.platform == "darwin" else data / "harry-potter-1/User")
        slot = user / f"Save/Save{position}.usa"
        slot.parent.mkdir(parents=True)
        slot.write_bytes(payload)
        if version != "76":
            slot.with_suffix(".usa.bak").write_bytes(snapshot)
        env = dict(os.environ, HOME=str(home), XDG_DATA_HOME=str(data), TMPDIR=str(work),
                   HP2_ARTIFACT_DIR=str(work), HP2_CRASH_LOG_DIR=str(work / "Logs"), HP2_BACKGROUND="1")
        log = work / "cold.log"
        with log.open("wb") as stream:
            proc = subprocess.run([str(binary), request, f"-datadir={root}", "-window",
                                   "-nosound", "-testticks=12", "-log"],
                                  cwd=work, env=env, timeout=60, stdout=stream, stderr=subprocess.STDOUT)
        text = log.read_text(encoding="utf-8", errors="replace")
        if (slot.parent / "cache").exists():
            raise RuntimeError(f"HP1 created an HP2 save cache in {work}")
        if slot.read_bytes() != payload:
            raise RuntimeError(f"Load changed the original snapshot at {slot}")
        if version == "76":
            if (proc.returncode or f"Possessed PlayerPawn: {pawn} Save{position}.{actor}" not in text
                    or "<HP1_SCRIPT_BACKEND> data-hp1 reference-interpreter" not in text
                    or "WgpuDrv: frames presented=0 occluded=13 outdated=0 other_failure=0" not in text
                    or re.search(r"History:|execUndefined|no Rust binding|unrecognized core native", text, re.I)):
                raise RuntimeError(f"Cold HP1 save load failed, see {log}")
        elif (proc.returncode <= 0 or "Expected an HP1 v76 game slot" not in text
              or f"possessed playerpawn: {pawn.lower()} save{position}." in text.lower()):
            raise RuntimeError(f"Expected rejection of an incompatible slot in {log}")


def verify_dialogue(work, text, count, full_log, *, commentary=False):
    periods = re.findall(r"<HP1_LAYER2_PERIOD> bytes=\d+ seconds=([\d.]+)", text)
    clips = re.findall(r"<HP1_LAYER2> AllDialog\.\S+ rate=22050 channels=1 bytes=(\d+)", text)
    if commentary:
        clips = clips[:count]
    if len(periods) != count or len(clips) != count:
        raise RuntimeError(f"Missing timed dialogue in {work}")
    for period, size in zip(periods, clips, strict=True):
        if abs(float(period) - int(size) / (2 * 22050)) > 0.00001:
            raise RuntimeError(f"Incorrect pre-play dialogue duration in {work}")
    if not re.search(r"<HP2_VERIFY> nonzero_audio_frames=[1-9]\d*", full_log):
        raise RuntimeError(f"No mixed audio in {work}")


def tutorial(binary, root):
    # Default Up and Down aliases, no overrides. The route climbs the
    # stairs and returns to the starting floor after the first conversation.
    ticks = [5, 105, 305, 505, 605, 705, 759, 784, 809, 834, 899]
    script = "tick 0.10\nidle 760\nhold Up 24\nidle 25\nhold Down 24\nidle 100\n"
    work, text = run(binary, root, "Lev_Tut1", script, 900, audio=True,
                     checkpoints=ticks, timeout=420)
    verify_dialogue(work, text, 5, text)
    points = json.loads((work / "flight.json").read_bytes())["checkpoints"]
    if [point["tick"] for point in points] != ticks:
        raise RuntimeError(f"Incomplete tutorial checkpoints in {work}")

    def track(name):
        result = {}
        for point in points:
            actor, = (a for a in point["actors"]["value"] if a["id"] == name)
            result[point["tick"]] = actor
        return result

    player = track("Lev_Tut1.harry0")
    speaker = track("Lev_Tut1.Tut1Dumbledore1")
    expected = ["CutIdleing", "CutMovingTo", "CutIdleing", "CutIdleing"] + ["PlayerWalking"] * 7
    if [a["state"] for a in player.values()] != expected:
        raise RuntimeError(f"Tutorial did not hand control back to the player in {work}")
    if [speaker[t]["state"] for t in (105, 305, 505, 605, 705)] != [
        "CutMovingTo", "CutTalking", "CutTalking", "CutMovingTo", "CutIdle"
    ]:
        raise RuntimeError(f"Incorrect opening conversation sequence in {work}")
    base, top, end = (player[t]["location"] for t in (759, 809, 899))
    if not (base[2] == end[2] < top[2] and top[1] < end[1] < base[1]
            and player[784]["velocity"][1] < 0 < player[834]["velocity"][1]):
        raise RuntimeError(f"Default movement aliases did not traverse the stairs in {work}")
    for tick in (759, 809, 899):
        if player[tick]["velocity"] != [0, 0, 0]:
            raise RuntimeError(f"Player did not stop at tick {tick} in {work}")


def opening_save(binary, root, *, slot=0):
    if slot not in range(6):
        raise ValueError("Select a menu slot from 0 through 5")
    row, column = divmod(slot, 3)
    x, y = 227 + 278 * column, 244 + 279 * row
    # Start Game, selected empty slot, then no further input. HPConsole owns
    # the story, server travel, slot save and progress draw.
    select = ("tick 0.10\nidle 320\nmouse 530 595\nidle 2\npress LeftMouse\n"
              f"idle 34\nmouse {x} {y}\nidle 2\npress LeftMouse\n")
    script = select + "idle 2100\n"
    ticks = [320, 400, 650, 1100, 1450, 1700, 1949]
    work, text = run(binary, root, "startup", script, 1950, audio=True, checkpoints=ticks,
                     timeout=540, progress_frames=1)
    markers = ["ChangePage Transient.FEMainPage", "ChangePage Transient.FESlotPage",
               "ChangePage Transient.FEStoryBookPage", "Browse: Lev_Tut1.unr",
               "Possessed PlayerPawn: Harry Lev_Tut1.", "Saving game... filename:"]
    remaining = text
    for marker in markers:
        _, found, remaining = remaining.partition(marker)
        if not found:
            raise RuntimeError(f"Missing new-game step {marker} in {work}")
    opening = text.split("ChangePage Transient.FEStoryBookPage", 1)[1].split("Browse: Lev_Tut1.unr", 1)[0]
    verify_dialogue(work, opening, 14, text)
    snapshot = check_world_save(work, slot)
    info = snapshot.with_name(f"GameSaveInfo{slot}").read_bytes()
    if info != struct.pack("<4i", 0, 0, 0, -1) + b"\x09Lev_Tut1\0":
        raise RuntimeError(f"Incorrect opening save metadata in {work}")
    points = json.loads((work / "flight.json").read_bytes())["checkpoints"]
    if [p["tick"] for p in points] != ticks:
        raise RuntimeError(f"Incomplete opening checkpoints in {work}")
    for point in points:
        level = "Lev_Tut1" if point["tick"] == 1949 else "startup"
        pawns = [a["id"] for a in point["actors"]["value"] if a["class"] == "HarryPotter.Harry"]
        if pawns != [f"{level}.Harry0"]:
            raise RuntimeError(f"Unexpected player at tick {point['tick']} in {work}")

    return select, {snapshot.name: snapshot.read_bytes(), f"GameSaveInfo{slot}": info}


def new_game(binary, root):
    # Resume the same slot in a fresh profile with only the two game files.
    select, files = opening_save(binary, root)
    resume = select + "idle 40\nmouse 498 670\nidle 2\npress LeftMouse\nidle 220\n"
    fresh, log = run(binary, root, "startup", resume, 500, audio=True, slot_files=files, progress_frames=1)
    if "ChangePage Transient.FEStoryBookPage" in log or "Saving game... filename:" in log:
        raise RuntimeError(f"Occupied slot restarted or overwrote the opening in {fresh}")
    remaining = log
    for marker in ("ChangePage Transient.FESlotPage", "Browse: save0.usa",
                   "LoadMap: save0.usa", "Possessed PlayerPawn: Harry save0.Harry0"):
        _, found, remaining = remaining.partition(marker)
        if not found:
            raise RuntimeError(f"Missing resume step {marker} in {fresh}")


def audio_timing(binary, root):
    reference = None
    for rate in (60, 30, 240):
        work, text = run(binary, root, "Lev_Tut2",
                         "tick 0.016666667\nidle 60\nhold A 240\nidle 90\n",
                         6 * rate, audio=True, render_rate=rate, checkpoints=[rate, 5 * rate])
        clips = re.findall(r"<HP1_LAYER2> (AllDialog\.\S+) rate=22050 channels=1 bytes=(\d+)", text)
        music = re.findall(r"<HP1_MUSIC> .* looping=(true|false) .* paused=false", text)
        mixed = re.search(r"<HP2_VERIFY> nonzero_audio_frames=([1-9]\d*)", text)
        if not clips or not mixed or set(music) != {"true", "false"}:
            raise RuntimeError(f"Missing dialogue, music or mixer output at {rate} Hz in {work}")
        current = (clips, music, int(mixed[1]))
        if reference is None:
            reference = current
        if current != reference:
            raise RuntimeError(f"Audio sequence or mixed frame count changed at {rate} Hz in {work}")


def main() -> None:
    binary, root = map(Path, sys.argv[1:3])
    if sys.argv[3:] == ["--tutorial"]:
        return tutorial(binary, root)
    if sys.argv[3:] == ["--new_game"]:
        return new_game(binary, root)
    if sys.argv[3:] == ["--save_roundtrip"]:
        return save_roundtrip(binary, root)
    if sys.argv[3:] == ["--slot_metadata"]:
        return slot_metadata(binary, root)
    if sys.argv[3:] == ["--slot_palette"]:
        return slot_palette(binary, root)
    if sys.argv[3:] == ["--live_audio"]:
        work, text = run(binary, root, "startup", "tick 0.05\nidle 330\n", 320,
                         live_audio=True, checkpoints=[319])
        sink = re.search(r"<HP1_PULSE> rate=([1-9]\d*) channels=([1-9]\d*) nonzero_frames=([1-9]\d*)", text)
        if not sink or int(sink[3]) < int(sink[1]) // 10:
            raise RuntimeError(f"Missing 100 ms of nonzero hardware-stream submissions in {work}")
        if ("<HP2_VERIFY> nonzero_audio_frames=" in text or "Playing sound " in text
                or not re.search(r"<HP1_MUSIC> rate=22050 channels=2 .* looping=true .* paused=false", text)):
            raise RuntimeError(f"Expected live title music without effects in {work}")
        print(sink[0])
        return
    if sys.argv[3:] == ["--title_music"]:
        work, text = run(binary, root, "startup", "tick 0.05\nidle 330\n", 320,
                         audio=True, checkpoints=[319])
        if not re.search(r"<HP1_MUSIC> rate=22050 channels=2 .* looping=true .* paused=false", text):
            raise RuntimeError(f"Missing title music playback in {work}")
        if "Playing sound " in text or not re.search(r"<HP2_VERIFY> nonzero_audio_frames=[1-9]\d*", text):
            raise RuntimeError(f"Expected nonzero music without sound effects in {work}")
        return
    if sys.argv[3:] == ["--level_audio"]:
        _, text = run(binary, root, "Lev_Tut2", "tick 0.05\nidle 20\nhold A 80\nidle 60\n",
                      120, audio=True, checkpoints=[10, 119])
        for pattern in (r"<HP1_LAYER2> HPSounds\.Hub1_sfx\.AMB_outside1 rate=22050 channels=2",
                        r"<HP1_LAYER2> AllDialog\.\S+ rate=22050 channels=1",
                        r"<HP1_MUSIC> .* looping=true .* paused=false",
                        r"<HP1_MUSIC> .* looping=false .* paused=false",
                        r"<HP2_VERIFY> nonzero_audio_frames=[1-9]\d*"):
            if not re.search(pattern, text):
                raise RuntimeError(f"Missing level audio evidence for {pattern}")
        return
    if sys.argv[3:] == ["--spell_projection"]:
        return spell_projection(binary, root)
    if sys.argv[3:] == ["--render_rng"]:
        return render_rng(binary, root)
    if sys.argv[3:] == ["--match_timing"]:
        return match_timing(binary, root)
    if sys.argv[3:] == ["--target_timing"]:
        return target_timing(binary, root)
    if sys.argv[3:] == ["--lesson_target"]:
        return lesson_target(binary, root)
    if sys.argv[3:] == ["--lesson_timing"]:
        for rate in (60, 30, 240):
            spell_lesson(binary, root, render_rate=rate)
        return
    if sys.argv[3:] == ["--audio_timing"]:
        return audio_timing(binary, root)
    if sys.argv[3:] == ["--save_timing"]:
        from Hp1Display import RATES

        reference, snapshot = save_roundtrip(binary, root, 60)
        mismatches = []
        for rate in RATES:
            if rate == 60:
                continue
            observed, saved = save_roundtrip(binary, root, rate)
            if observed != reference:
                raise RuntimeError(f"World state diverged across save/load at {rate} Hz")
            if saved != snapshot:
                count = sum(a != b for a, b in zip(saved, snapshot)) + abs(len(saved) - len(snapshot))
                mismatches.append(f"{rate} Hz ({count} differing bytes)")
        if mismatches:
            raise RuntimeError("Save0.usa differs from 60 Hz at " + ", ".join(mismatches))
        print(f"Identical {len(snapshot)}-byte saves and restored worlds at {RATES} Hz")
        return
    if sys.argv[3:] == ["--wide_lesson"]:
        baseline = spell_lesson(binary, root, (1024, 768))
        for width in (1366, 1792):
            label = spell_lesson(binary, root, (width, 768))
            if label != baseline:
                raise RuntimeError(f"HUD changed at width {width}: {label} vs {baseline}")
        return
    if sys.argv[3:] == ["--spell_lesson"]:
        return spell_lesson(binary, root)
    if sys.argv[3:] == ["--spell"]:
        return spell_learning(binary, root)
    if sys.argv[3:] == ["--flight"]:
        return input_response(binary, root, "Lev_Tut2", "Lev_Tut2.BroomHarry0", "A",
                              ("CutIdleing", "hover"), ("CutIdleing", "Boost"))
    if sys.argv[3:] == ["--wand"]:
        return input_response(binary, root, "Lev3_DungeonB", "Lev3_DungeonB.harry0", "LeftMouse",
                              ("PlayerWalking", "breath"), ("playeraiming", "wave"))
    if sys.argv[3:] == ["--quidditch"]:
        return motion(binary, root, "Quid_HuffleA", "A", "BroomHarry0", [
            (10, "FlyingOnPath", 1), (30, "FlyingOnPath", 2), (60, "FlyingOnPath", 3),
            (100, "FlyingOnPath", 4), (119, "FlyingOnPath", 5), (210, "FlyingOnPath", 6),
            (250, "FlyingOnPath", 6), (255, "PlayerWalking", 7), (265, "PlayerWalking", 8)])
    if sys.argv[3:] == ["--surface_lighting"]:
        return surface_lighting(binary, root)
    if sys.argv[3:] == ["--wide_cutscene"]:
        return wide_cutscene(binary, root)
    if sys.argv[3:] == ["--cutscene"]:
        return motion(binary, root, "Lev3_Lumos", "LeftMouse", "Harry3", [
            (10, "CutMovingTo", 1), (30, "CutMovingTo", 2), (60, "CutIdleing", 3),
            (100, "CutIdleing", 3), (119, "CutIdleing", 3), (210, "CutIdleing", 3),
            (215, "CutMovingTo", 4), (230, "CutMovingTo", 5), (265, "CutIdleing", 6)])
    audio = sys.argv[3:] == ["--audio"]
    # US Default.ini selects a 1024x768 window. Wait for the title animation
    # before moving to Options and emitting a mouse press and release.
    script = "tick 0.05\nidle 320\nmouse 530 630\nidle 2\npress LeftMouse\n"
    # One step toward lower effects volume, leaving music untouched.
    script += ("idle 25\nmouse 304 640\nidle 2\npress LeftMouse\nidle 85\n" if audio else "idle 105\n")
    work, text = run(binary, root, "startup", script, 400, audio)
    if not re.search(r"ChangePage Transient\.FEMainPage\d+.*ChangePage Transient\.FEOptionsPage\d+", text, re.S):
        raise RuntimeError("The stock menu did not transition from Main to Options")
    if audio:
        if "<HP2_VERIFY> audio=rust-mixer" not in text or "Playing sound menu_click" not in text:
            raise RuntimeError("Expected mixer initialization and a stock menu sound request")
        if not re.search(r"<HP2_VERIFY> nonzero_audio_frames=[1-9]\d*", text):
            raise RuntimeError("No nonzero frames from the HP1 menu mixer")
        settings = configparser.ConfigParser(interpolation=None, strict=False)
        ini, = (work / "Home").rglob("HP.ini")
        settings.read(ini, encoding="latin1")
        mixer = settings["ALAudio.ALAudioSubsystem"]
        for key, expected in (("SoundVolume", 160), ("MusicVolume", 128)):
            if round(mixer.getfloat(key) * 255) != expected:
                raise RuntimeError(f"Incorrect HP1 mixer conversion for {key} in {ini}")
    for event, binding in ((1, "bBroomBrake"), (2, "bBroomBoost")):
        if not re.search(rf"OptionPage keyname {event} is .*Button {binding}", text):
            raise RuntimeError(f"Missing live HP1 mouse binding for {binding}")
    before, after = [(work / "capture" / f"frame_{n:06}.png").read_bytes() for n in (315, 399)]
    if before == after or not all(image.startswith(b"\x89PNG\r\n\x1a\n") for image in (before, after)):
        raise RuntimeError("Expected distinct captured frames before and after the click")


if __name__ == "__main__":
    main()
