"""Exercise the US HP1 campaign through normal controls and the reference player."""

import json
import math
import re
import struct
import sys
from pathlib import Path

from Hp1Display import image
from Hp1Menu import check_world_save, cold_load, opening_save, run


def checkpoints(work, ticks):
    records = json.loads((work / "flight.json").read_bytes())["checkpoints"]
    if [record["tick"] for record in records] != ticks:
        raise RuntimeError(f"Incomplete campaign checkpoints in {work}")
    return records


def climb_inputs():
    return "tick 0.016666667\nidle 120\npress F9\nidle 69\n" + climb_route()


def climb_route():
    # The three climbs use the normal forward alias, including the short shelf step.
    return ("idle 3872\n"
            "hold Up 292\nidle 980\nhold Right 9\nidle 9\nhold Up 324\n"
            "idle 21\nhold Left 40\nidle 12\nhold Up 391\nidle 2450\n"
            "hold Up 310\nidle 40\nhold Up 60\nidle 20\nhold Right 43\n"
            "idle 15\nhold Up 299\nidle 175\nhold Up 112\nidle 27\n"
            "hold Right 43\nidle 14\nhold Up 206\nidle 31\nhold Left 43\n"
            "idle 16\nhold Up 264\nidle 1300\n")


def climb(binary, root):
    _, files = opening_save(binary, root)
    # These samples straddle the nested enum in the station data used
    # when the patrol finishes. A failed copy used to abort during Sleep.
    floors = {4050: -292, 4995: -36, 8220: 92, 9220: 221, 9545: 316,
              10195: 349, 11250: 348, 11723: 348}
    climbing = (8765, 9415, 9610)
    steps = sorted([*floors, *climbing, 10530, 10910])
    work, text = run(binary, root, "Lev_Tut1", climb_inputs() + "idle 200\n", 11724,
                     audio=True, render_rate=60, checkpoints=steps, size=(640, 480),
                     capture=(4050, 8220, 8765, 9415, 9610, 10530, 11250),
                     slot_files=files, bindings=("F9=LOADGAME 0",), progress_frames=5,
                     timeout=1200)
    if "Possessed PlayerPawn: Harry Save0.harry0" not in text or "Saving game... filename:" in text:
        raise RuntimeError(f"Did not resume the first menu slot in {work}")
    for point in checkpoints(work, steps):
        step = point["tick"]
        actors = {a["id"]: a for a in point["actors"]["value"]}
        player = actors["Save0.harry0"]
        ghost = actors["Save0.tut1peeves0"]
        expected = "MountFinish" if step in climbing else "PlayerWalking"
        if step in (10530, 10910):
            expected = "CutIdleing"
        if player["state"] != expected:
            raise RuntimeError(f"Incorrect traversal state at {step} in {work}")
        if step in floors and abs(player["location"][2] - floors[step] * 1024) > 1024:
            raise RuntimeError(f"Unexpected floor at {step} in {work}")
        phase = "waitforTrigger" if step < 10195 else "patrol" if step < 10910 else "waitforTrigger2"
        if ghost["state"] != phase:
            raise RuntimeError(f"Incorrect patrol state at {step} in {work}")
        if step >= 10910 and (ghost["location"][1] <= -3000 * 1024
                              or player["location"][0] < 1750 * 1024):
            raise RuntimeError(f"Station sequence did not finish at {step} in {work}")


def pawn_visibility(binary, root):
    # The scene moves from the introductory camera to the player's back.
    # Its warm floor contrasts with the dark blue robe in the center of the
    # lower half. Verify that a valid actor actually reaches the framebuffer.
    script = "tick 0.016666667\nidle 330\nhold Up 60\nidle 100\n"
    steps = [285, 300, 315, 325, 340, 355, 365]
    for width, rate in ((640, 60), (854, 120), (1120, 240)):
        ticks = [step * rate // 60 for step in steps]
        work, _ = run(binary, root, "Lev_Tut3", script, 375 * rate // 60, audio=True,
                      size=(width, 480), checkpoints=ticks, render_rate=rate,
                      capture=ticks, timeout=360)
        for point in checkpoints(work, ticks):
            tick = point["tick"]
            player, = (a for a in point["actors"]["value"] if a["id"] == "Lev_Tut3.Harry1")
            if player["state"] != "PlayerWalking":
                raise RuntimeError(f"Unexpected scene at {tick} in {work}")
            frame = image(work, tick)
            if frame.size != (width, 480):
                raise RuntimeError(f"Unexpected viewport at {tick} in {work}")
            region = frame.crop((width // 2 - 52, 270, width // 2 + 52, 470))
            mask = region.convert("L")
            mask.putdata([255 if r + 5 < b < 100 and g < b else 0
                          for r, g, b in struct.iter_unpack("BBB", region.tobytes())])
            bounds = mask.getbbox()
            area = mask.histogram()[255]
            print(f"frame={tick} width={width} pixels={area} bounds={bounds}", flush=True)
            if not bounds or bounds[3] - bounds[1] < 80 or area < 1600:
                raise RuntimeError(f"Missing player silhouette at frame {tick} in {work}")


def lock_drag():
    # Relative mouse input, sampled in a 1024x768 viewport. Each segment
    # takes an integral number of six-step intervals at 60 Hz.
    path = [(506, 180), (423, 187), (357, 213), (315, 253), (307, 309), (330, 361),
            (391, 385), (468, 400), (307, 589), (710, 589), (558, 400), (653, 376),
            (698, 350), (716, 311), (710, 253), (672, 220), (607, 189), (522, 180)]
    return lesson_stroke(path)


def lesson_stroke(path):
    drag = []
    for (x, y), (u, v) in zip(path, path[1:]):
        frames = math.ceil(math.hypot(u - x, v - y) / 23)
        delta = (u - x) / (0.72 * frames) / 6, (y - v) / (0.72 * frames) / 6
        drag.extend([delta] * (6 * frames))
    return drag


def lock_route(drag, hit=True):
    # Move to the teacher, pass one round and let the next expire. A small
    # change to the second mouse input should turn the cast into a miss.
    turn = -112 if hit else -45
    return ("tick 0.016666667\nidle 330\nhold Up 240\nidle 1247\n"
            f"hold LeftMouse {len(drag) + 1}\nidle {4228 - len(drag)}\n"
            f"axis MouseX -32\nidle 15\naxis MouseX {turn}\nidle 27\n"
            "hold LeftMouse 60\n")


def alohomora_run(binary, root, width, rate, hit):
    drag = lock_drag()
    script = lock_route(drag, hit) + "idle 850\n"
    rounds = {1200: "Template", 1800: "Draw", 2160: "Draw", 2400: "Judge",
              3600: "Template", 3960: "Draw", 4440: "Judge"}
    states = {360: "PlayerWalking", **dict.fromkeys(rounds, "SpellLearning"),
              6000: "PlayerWalking", 6120: "playeraiming", 6170: "playeraiming"}
    if hit:
        states.update({6210: "CutIdleing", 6370: "CutMovingTo", 6480: "CutIdleing"})
    states[6840] = "PlayerWalking"
    ticks = [step * rate // 60 for step in states]
    work, text = run(binary, root, "Lev_Tut3", script, 6900 * rate // 60,
                     audio=True, checkpoints=ticks, size=(width, 480),
                     capture=[step * rate // 60 for step in (2160, 6170, 6370, 6840)],
                     render_rate=rate, drag=drag, timeout=900)
    grades = re.findall(r"^Playing sound spell_trace_(incorrect|correct)\s*$", text, re.M)
    if grades != ["correct", "incorrect"]:
        raise RuntimeError(f"Unexpected lock lesson verdicts {grades} in {work}")
    result = {}
    for step, point in zip(states, checkpoints(work, ticks), strict=True):
        actors = {a["id"]: a for a in point["actors"]["value"]}
        player = actors["Lev_Tut3.Harry1"]
        if player["state"] != states[step]:
            raise RuntimeError(f"Unexpected player state {player['state']} at {step} in {work}")
        if step in rounds:
            if (actors["Lev_Tut3.SpellLearnTrigger0"]["state"] != rounds[step]
                    or not any(a["class"] == "HPBase.SpellBlackboard" for a in actors.values())):
                raise RuntimeError(f"Missing lesson stage at {step} in {work}")
        spells = [a for a in actors.values() if a["class"] in ("HPBase.spellAloho", "HPBase.spellnone")]
        if len(spells) != int(step == 6170):
            raise RuntimeError(f"Unexpected projectile lifetime at {step} in {work}")
        if spells:
            expected = "HPBase.spellAloho" if hit else "HPBase.spellnone"
            if (spells[0]["class"] != expected or spells[0]["state"] != "Flying"
                    or not any(spells[0]["velocity"])):
                raise RuntimeError(f"Incorrect projectile at {step} in {work}")
        lock = actors.get("Lev_Tut3.PadLock0")
        if (lock is not None) != (not hit or step < 6210) or (lock and lock["class"] != "HProps.PadLock"):
            raise RuntimeError(f"Incorrect lock lifetime at {step} in {work}")
        panels = [actors[f"Lev_Tut3.Mover{i}"] for i in range(2)]
        angles = [p["rotation"][1] % 65536 for p in panels]
        if step == 6370 and angles != [16384, 49152]:
            raise RuntimeError(f"Door did not swing open in {work}")
        if step in (6000, 6840):
            crossed = player["location"][0] > panels[0]["location"][0]
            if angles != [0, 0] or crossed != (hit and step == 6840):
                raise RuntimeError(f"Incorrect door or player position at {step} in {work}")
        result[step] = {key: point[key] for key in ("actors", "animation", "audio", "camera")}
    return result


def alohomora(binary, root):
    alohomora_run(binary, root, 640, 60, False)
    for width in (640, 854, 1120):
        alohomora_run(binary, root, width, 60, True)


def alohomora_timing(binary, root):
    compare_rates(lambda rate: alohomora_run(binary, root, 640, rate, True))


def compare_rates(replay):
    baseline = replay(60)
    for rate in (30, 240):
        sample = replay(rate)
        if sample.keys() != baseline.keys():
            raise RuntimeError(f"Different simulation checkpoints at {rate} Hz")
        for step, expected in baseline.items():
            changes = [k for k, v in expected.items() if sample[step][k] != v]
            if changes:
                raise RuntimeError(f"{changes} diverged at simulation step {step} and {rate} Hz")


def mirror_route(drag):
    return (lock_route(drag) + "idle 687\nhold Left 26\nidle 42\nhold LeftMouse 58\n"
            "idle 184\nhold Up 151\nidle 819\n")


# Direct HProps.Jellybean subclasses in the US package.
BEANS = {"HProps.BlueJellyBean", "HProps.GreenJellyBean", "HProps.SpottedJellyBean",
         "HProps.GreenPurpleCheckerBean", "HProps.RedBlackStripeBean"}


def chest_collision(binary, root):
    drag = lock_drag()
    script = (mirror_route(drag) + "axis MouseX 14\naxis MouseY -12\nidle 42\n"
              "hold LeftMouse 58\nidle 540\n")
    ticks = [6840, 6970, 7090, 7280, 7590, 8110, 8210, 8240, 8268, 8280, 8350, 8480, 8650]
    work, text = run(binary, root, "Lev_Tut3", script, 8700, audio=True, size=(640, 480),
                     checkpoints=ticks, capture=(7090, 7590, 8110, 8240, 8280, 8350, 8480, 8650),
                     render_rate=60, drag=drag, timeout=900)
    targets = re.findall(r"^The Target is (\S+)", text, re.M)
    if targets != ["Lev_Tut3.spellTrigger4", "Lev_Tut3.spellTrigger8", "Lev_Tut3.bronzechest0"]:
        raise RuntimeError(f"Unexpected selection {targets} in {work}")
    for point in checkpoints(work, ticks):
        step = point["tick"]
        actors = {a["id"]: a for a in point["actors"]["value"]}
        chest = actors["Lev_Tut3.bronzechest0"]
        book = actors["Lev_Tut3.Mover8"]
        player = actors["Lev_Tut3.Harry1"]
        if step in (6840, 7280, 8110):
            opened = step == 7280
            if (book["rotation"][1] % 65536 != (0 if opened else 49152)
                    or player["state"] != ("CutMovingTo" if opened else "PlayerWalking")
                    or (player["location"][1] < book["location"][1]) != (step != 6840)):
                raise RuntimeError(f"Incorrect mirror passage at {step} in {work}")
        if step == 8240:
            shot, = (a for a in actors.values() if a["class"] == "HPBase.spellAloho")
            if shot["state"] != "Flying" or shot["velocity"][2] >= 0:
                raise RuntimeError(f"Expected a descending spell at {step} in {work}")
        if chest["state"] != ("waitforspell" if step < 8268 else "turnover"):
            raise RuntimeError(f"Chest state {chest['state']} at {step} in {work}")
        if step in (8110, 8350, 8650):
            sequence, = (a["sequence"] for a in point["animation"]["value"] if a["id"] == chest["id"])
            if sequence != {8110: "Start", 8350: "Open", 8650: "End"}[step]:
                raise RuntimeError(f"Chest animation {sequence} at {step} in {work}")
            drops = [a for a in actors.values() if a["class"] in BEANS and a["state"] == "beano"
                     and math.dist(a["location"], chest["location"]) < 300 * 1024]
            if len(drops) != (4 if step == 8650 else 0):
                raise RuntimeError(f"Unexpected chest drops at {step} in {work}")


def pickup(binary, root):
    # A real save at the end of the mirror sequence fixes the scene and RNG
    # history for a second process. Turning while aiming selects the chest.
    drag = lock_drag()
    work, _ = run(binary, root, "Lev_Tut3", mirror_route(drag) + "press F5\nidle 210\n",
                  8320, audio=True, size=(640, 480), bindings=("F5=SAVEGAME 0",),
                  checkpoints=(8110, 8124, 8200), progress_frames=1, drag=drag,
                  capture=(8110,), timeout=900, render_rate=60)
    slot = check_world_save(work)
    files = {"Save0.usa": slot.read_bytes()}
    compare_rates(lambda rate: pickup_run(binary, root, files, rate))


def pickup_run(binary, root, files, rate):
    script = ("tick 0.016666667\nidle 120\npress F9\nidle 38\n"
              "axis MouseX 100\naxis MouseX 100\naxis MouseX 100\naxis MouseX 98\n"
              "axis MouseY -22\nidle 55\nhold LeftMouse 58\nidle 290\n"
              "hold Up 209\nidle 166\nidle 300\n")
    steps = [120, 122, 160, 340, 476, 520, 540, 580, 600, 630, 666, 780, 928, 1040]
    ticks = [step * rate // 60 for step in steps]
    captures = [step * rate // 60 for step in (232, 340, 476, 520, 540, 666, 780, 928)]
    work, text = run(binary, root, "Lev_Tut3", script, 1050 * rate // 60, audio=True,
                     size=(640, 480), bindings=("F9=LOADGAME 0",), slot_files=files,
                     checkpoints=ticks, progress_frames=5, capture=captures,
                     render_rate=rate, timeout=max(120, rate * 2))
    if "The Target is Save0.bronzechest0" not in text or "HPSounds.magic_sfx.pickups.pickup" not in text:
        raise RuntimeError(f"Missing pickup after restore in {work}")
    result = {}
    for step, point in zip(steps, checkpoints(work, ticks), strict=True):
        actors = {a["id"]: a for a in point["actors"]["value"]}
        if step >= 476:
            player = actors["Save0.Harry1"]
            chest = actors["Save0.bronzechest0"]
            drops = [a for a in actors.values() if a["class"] in BEANS
                     and math.dist(a["location"], chest["location"]) < 350 * 1024]
            if len(drops) != (4 if step <= 520 else 3):
                raise RuntimeError(f"Pickup count changed at {step} in {work}")
            if sum(a["state"] == "killbean" for a in drops) != int(step == 520):
                raise RuntimeError(f"Unexpected pickup state at {step} in {work}")
            if step == 1040 and (player["state"] != "PlayerWalking"
                                 or player["location"][1] <= chest["location"][1]):
                raise RuntimeError(f"Player failed to move past the chest in {work}")
        result[step] = {key: point[key] for key in ("actors", "animation", "audio", "camera")}
    return result


def savepoint_route(drag, *, coast=False):
    # The one-frame release changes the contact point within the book's
    # trigger. Both routes press forward again before reaching it.
    approach = "hold Up 130\nhold Up 135\n" if coast else "hold Up 266\n"
    return (mirror_route(drag)
            + "hold Right 63\nidle 23\naxis MouseY -24\nidle 42\nhold LeftMouse 58\n"
              "idle 290\nhold Up 200\nidle 122\nhold Left 36\nidle 25\n"
              "axis MouseY -11\nidle 44\nhold LeftMouse 58\nidle 285\n"
              "hold Up 442\nidle 160\n" + approach + "idle 320\n")


def book_contact(binary, root, *, coast=False):
    # Direct map travel bypasses FESlotPage. The save book must commit the
    # script's standalone checkpoint without taking a numbered menu slot.
    drag = lock_drag()
    pickup = 10125 if coast else 10124
    ticks = [8110, 8380, 8750, 8900, 9140, 9470, 9600, 9930, 10100,
             pickup - 1, pickup, 10250, 10400, 10550]
    route = savepoint_route(drag, coast=coast)
    work, text = run(binary, root, "Lev_Tut3", route, 10600, audio=True,
                     size=(640, 480), checkpoints=ticks, render_rate=60, drag=drag,
                     progress_frames=1, capture=(8750, 9470, 9600, 10100, 10250, 10400), timeout=900)
    if "SavePointStuff: Save to slot:99" not in text or "Saving game... filename:" not in text:
        raise RuntimeError(f"Missing standalone checkpoint in {work}")
    selected = re.findall(r"^The Target is (\S+)", text, re.M)
    if selected != [f"Lev_Tut3.spellTrigger{i}" for i in (4, 8, 9, 10)]:
        raise RuntimeError(f"Unexpected lock route {selected} in {work}")
    for point in checkpoints(work, ticks):
        step = point["tick"]
        actors = {a["id"]: a for a in point["actors"]["value"]}
        if step == pickup:
            contact = actors["Lev_Tut3.Harry1"]["location"]
        for key, removed in (("PadLock2", 8750), ("PadLock1", 9470), ("savepoint7", pickup)):
            if (f"Lev_Tut3.{key}" in actors) != (step < removed):
                raise RuntimeError(f"Unexpected {key} lifetime at {step} in {work}")
        if step in (8380, 8750, 9140, 9470):
            doors = (6, 7) if step < 9140 else (11, 14)
            angles = [actors[f"Lev_Tut3.Mover{i}"]["rotation"][1] % 65536
                      for i in doors]
            expected = {8380: [0, 0], 8750: [49152, 16384],
                        9140: [49152, 16384], 9470: [32768, 32768]}[step]
            if angles != expected:
                raise RuntimeError(f"Unexpected door angles {angles} at {step} in {work}")
    slot = check_world_save(work, 99)
    info = slot.with_name("GameSaveInfo99")
    if (info.read_bytes() != struct.pack("<4i", 0, 0, 5, -1) + b"\x09Lev_Tut3\0"
            or {p.name for p in slot.parent.iterdir()} != {slot.name, info.name}):
        raise RuntimeError(f"Incorrect direct-map save directory in {work}")
    return {p.name: p.read_bytes() for p in (slot, info)}, contact


def write_checkpoint(binary, root):
    files, _ = book_contact(binary, root)
    return files


def resume_checkpoint(binary, root, files, steps, limit, capture, *, actions="", rate=60,
                      drag=(), width=640):
    script = ("tick 0.016666667\nidle 120\npress F9\nidle 69\nhold Up 136\n"
              + actions + f"idle {limit}\n")
    ticks = [step * rate // 60 for step in steps]
    work, text = run(binary, root, "Lev_Tut3", script, limit * rate // 60, audio=True,
                     bindings=("F9=LOADGAME 99",), progress_frames=5, render_rate=rate,
                     size=(width, 480), capture=[t * rate // 60 for t in capture],
                     checkpoints=ticks, slot_files=files, drag=drag, timeout=900)
    if ("Possessed PlayerPawn: Harry Save99.Harry1" not in text
            or "SavePointStuff: Save to slot:" in text):
        raise RuntimeError(f"Missing possession or repeated save on restore in {work}")
    return work, text, checkpoints(work, ticks)


def savepoint(binary, root):
    files, contact = book_contact(binary, root, coast=True)
    cold_load(binary, root, files["Save99.usa"], position=99, pawn="Harry", actor="Harry1")
    steps = [120, 121, 160, 240, 320, 400, 920, 1040, 1440]
    work, _, points = resume_checkpoint(binary, root, files, steps, 1470, [121, 320, 920, 1440])
    for point in points:
        step = point["tick"]
        actors = {a["id"].split(".")[-1]: a for a in point["actors"]["value"]}
        if step == 120:
            if not {"savepoint7", "PadLock1", "PadLock2"} <= actors.keys():
                raise RuntimeError(f"Missing initial save book or locks in {work}")
            continue
        player = actors["Harry1"]
        if (player["id"] != "Save99.Harry1"
                or {"savepoint7", "PadLock0", "PadLock1", "PadLock2"} & actors.keys()):
            raise RuntimeError(f"Restored removed actors at step {step} in {work}")
        if step in (121, 160):
            if (player["state"] != "PlayerWalking" or player["location"] != contact
                    or math.dist(player["location"], (-3423 * 1024, -9536 * 1024, 749 * 1024)) > 2 * 1024):
                raise RuntimeError(f"Incorrect player position on restore in {work}")
        if step in (160, 320):
            angles = [actors[f"Mover{i}"]["rotation"][1] % 65536 for i in (15, 16)]
            if angles != ([32768, 32768] if step == 160 else [49152, 16384]):
                raise RuntimeError(f"Incorrect classroom door at {step} in {work}")
        if step >= 920 and (player["state"] != "SpellLearning"
                            or actors["SpellLearnTrigger1"]["state"] != "Template"):
            raise RuntimeError(f"Missing lesson after restore in {work}")


def compare_lesson_frames(work, width, reference):
    from PIL import ImageChops, ImageStat

    # Compare the equal-height central gesture and wand in all four rounds.
    # Keep the replay counter and the edge-anchored HUD out of this crop.
    for step in (1860, 4160, 5960, 7560):
        frame = image(work, step)
        if frame.size != (width, 480):
            raise RuntimeError(f"Unexpected classroom viewport at step {step} in {work}")
        center = width // 2
        region = frame.crop((center - 156, 90, center + 156, 388))
        if step == 1860:
            stroke = sum(r > 220 and g < 195 and b < 195
                         for r, g, b in struct.iter_unpack("BBB", region.tobytes()))
            if stroke < 4000:
                raise RuntimeError(f"Missing first-round gesture at {width} in {work}")
        baseline = reference.setdefault(step, region)
        error = max(ImageStat.Stat(ImageChops.difference(region, baseline)).mean)
        print(f"width={width} step={step} lesson channel error={error:.4f}", flush=True)
        if error > 1.0:
            raise RuntimeError(f"Wingardium alignment drift at step {step} in {work}")


def wingardium_route():
    # Four successive rounds followed by turning, aiming, raising the
    # block, steering it to the pedestal and releasing the spell.
    drag = lesson_stroke([(310, 182), (319, 196), (448, 612), (519, 183),
                          (595, 611), (737, 185)])
    actions = "".join(f"idle {delay}\nhold LeftMouse {len(drag) + 1}\n"
                      for delay in (1306, 1275, 1250, 1210))
    actions += ("idle 2810\nhold Right 34\nidle 20\naxis MouseY -18\nidle 44\n"
                "hold LeftMouse 180\nidle 128\nhold Left 97\nhold Up 42\n"
                "idle 23\npress LeftMouse\n")
    return actions, drag * 4


def wingardium_run(binary, root, files, width, rate, reference=None):
    actions, drag = wingardium_route()
    lesson = {step: state for times in ((1060, 1860, 2360), (3060, 3560, 4160),
                                        (4860, 5360, 5960), (6560, 7060, 7560))
              for step, state in zip(times, ("Template", "Draw", "Judge"), strict=True)}
    puzzle = {8660: "CutIdleing", 9260: "CutMovingTo", 9960: "PlayerWalking",
              10260: "playeraiming", 10460: "wingspell", 10560: "wingspell",
              10620: "wingspell", 10640: "PlayerWalking", 10680: "PlayerWalking",
              10760: "CutIdleing", 11560: "PlayerWalking"}
    steps = [*lesson, *puzzle]
    work, text, points = resume_checkpoint(
        binary, root, files, steps, 11640, [1860, 4160, 5960, 7560, 9260, 10260,
                                            10460, 10620, 10760, 11560],
        actions=actions, rate=rate, drag=drag, width=width)
    if reference is not None:
        compare_lesson_frames(work, width, reference)
    grades = re.findall(r"^Playing sound spell_trace_(incorrect|correct)\s*$", text, re.M)
    targets = re.findall(r"^The Target is (\S+)", text, re.M)
    if grades != ["correct"] * 4 or [t for t in targets if t != "None"] != ["Save99.WingardiumBlock3"]:
        raise RuntimeError(f"Unexpected lesson grades or spell targets {grades}, {targets} in {work}")
    result = {}
    for step, point in zip(steps, points, strict=True):
        actors = {actor["id"]: actor for actor in point["actors"]["value"]}
        player = actors["Save99.Harry1"]
        trigger = actors.get("Save99.SpellLearnTrigger1", {})
        if (player["state"] != puzzle.get(step, "SpellLearning")
                or trigger.get("state") != lesson.get(step)):
            raise RuntimeError(f"Unexpected player or lesson state at step {step} in {work}")
        block = actors["Save99.WingardiumBlock3"]["location"]
        platform = actors["Save99.Mover12"]["location"]
        angle = actors["Save99.Mover23"]["rotation"][1] % 65536
        if step == 9960:
            origin = block
        if 10460 <= step <= 10620:
            if abs(block[2] - origin[2] - 100 * 1024) > 1024:
                raise RuntimeError(f"Incorrect lift height at step {step} in {work}")
            if step == 10620 and block[1] - origin[1] < 250 * 1024:
                raise RuntimeError(f"Block did not move toward pedestal in {work}")
        if step <= 10640 and (platform[2] != 720 * 1024 or angle != 32768):
            raise RuntimeError(f"Premature puzzle activation at step {step} in {work}")
        if step == 10680 and not (696 * 1024 < platform[2] < 720 * 1024 and 32768 < angle < 53248):
            raise RuntimeError(f"Missing puzzle transition in {work}")
        if step >= 10760 and (platform[2] != 696 * 1024 or angle != 53248
                              or math.dist(block[:2], platform[:2]) > 3 * 1024
                              or abs(block[2] - platform[2] - 50 * 1024) > 1024):
            raise RuntimeError(f"Block or door did not settle at step {step} in {work}")
        result[step] = {key: point[key] for key in ("actors", "animation", "audio", "camera")}
    return result


def wingardium(binary, root):
    files = write_checkpoint(binary, root)
    reference = {}
    for width in (640, 768, 854, 1120, 1706):
        wingardium_run(binary, root, files, width, 60, reference)


def wingardium_timing(binary, root):
    files = write_checkpoint(binary, root)
    compare_rates(lambda rate: wingardium_run(binary, root, files, 640, rate))


def gate_crossing(recovery):
    # Let the scripted gate movement and the gnome encounter finish
    # before turning toward the star and the next book.
    return ("idle 1005\nhold Right 56\nidle 15\nhold Up 190\nhold Right 5\n"
            "hold Up 338\nidle 30\nhold Right 42\nidle 22\nhold Up 216\nidle 6\n"
            f"axis MouseY -20\nidle 2\nhold LeftMouse 64\nidle {recovery}\n"
            "hold Right 43\nidle 2\nhold Up 420\nidle 1000\n")


def advance_challenge(binary, root):
    # Reach both books in order. Save99 is written by the level twice.
    # Only the first restore uses an extra key binding.
    initial, contact = book_contact(binary, root)
    actions, drag = wingardium_route()
    crossing = gate_crossing(323)
    script = ("tick 0.016666667\nidle 120\npress F9\nidle 69\nhold Up 136\n"
              + actions + crossing)
    steps = [121, 160, 10760, 11560, 12425, 12600, 12650, 12700, 12750, 12800, 12900, 12950,
             13200, 13350, 13724]
    work, text = run(binary, root, "Lev_Tut3", script, 13725, audio=True,
                     checkpoints=steps, size=(640, 480), render_rate=60,
                     capture=(10760, 11560, 12600, 12700, 12800, 13200, 13350),
                     bindings=("F9=LOADGAME 99",), slot_files=initial, advance_slot=99,
                     progress_frames=6, drag=drag, held_keys={13011: {"Ctrl"}, 13025: set()}, timeout=1200)
    targets = [t for t in re.findall(r"^The Target is (\S+)", text, re.M) if t != "None"]
    if (targets != ["Save99.WingardiumBlock3", "Save99.spellTrigger12"]
            or text.count("SavePointStuff: Save to slot:99") != 1
            or text.count("Saving game... filename:") != 1):
        raise RuntimeError(f"Unexpected classroom, switch or checkpoint sequence in {work}")
    for point in checkpoints(work, steps):
        step = point["tick"]
        actors = {a["id"]: a for a in point["actors"]["value"]}
        player = actors["Save99.Harry1"]
        if step in (121, 160) and (player["location"] != contact or player["state"] != "PlayerWalking"):
            raise RuntimeError(f"Player moved away from the book on restore at {step} in {work}")
        gate = actors["Save99.Mover31"]["location"][2]
        switch = actors["Save99.Mover42"]["rotation"][1] % 65536
        if step == 12650 and (player["state"] != "playeraiming" or "Save99.spellFlip0" not in actors):
            raise RuntimeError(f"Missing Flipendo at step {step} in {work}")
        if step <= 12650 and (switch != 16384 or gate != 800 * 1024):
            raise RuntimeError(f"Premature activation at step {step} in {work}")
        if step == 12800 and (player["state"] != "CutIdleing" or not 800 * 1024 < gate < 984 * 1024):
            raise RuntimeError(f"Missing gate sequence in {work}")
        if step >= 12900 and (switch != 49152 or gate != 984 * 1024):
            raise RuntimeError(f"Incorrect gate or switch position at step {step} in {work}")
        if (("Save99.Star1" in actors) != (step < 13200)
                or ("Save99.savepoint8" in actors) != (step < 13350)):
            raise RuntimeError(f"Incorrect star or book lifetime at step {step} in {work}")
    slot = check_world_save(work, 99)
    info = slot.with_name("GameSaveInfo99")
    if info.read_bytes() != struct.pack("<4i", 0, 1, 55, -1) + b"\x09Lev_Tut3\0":
        raise RuntimeError(f"Unexpected second save book metadata in {work}")
    return {p.name: p.read_bytes() for p in (slot, info)}


def challenge_save(binary, root):
    files = advance_challenge(binary, root)
    steps = [195, 270, 370, 445, 545, 620]
    script = ("tick 0.016666667\nidle 120\npress F9\nidle 69\nhold Right 45\n"
              "idle 22\nhold Up 314\nidle 180\n")
    work, text = run(binary, root, "Lev_Tut3", script, 706, audio=True, size=(640, 480),
                     bindings=("F9=LOADGAME 99",), slot_files=files, progress_frames=5,
                     checkpoints=steps, render_rate=60, capture=(195, 370, 620))
    if "Possessed PlayerPawn: Harry Save99.Harry1" not in text or "Saving game... filename:" in text:
        raise RuntimeError(f"Second checkpoint did not restore normally in {work}")
    for point in checkpoints(work, steps):
        actors = {a["id"]: a for a in point["actors"]["value"]}
        player = actors["Save99.Harry1"]
        if ({"Save99.savepoint7", "Save99.savepoint8", "Save99.Star1"} & actors.keys()
                or actors["Save99.Mover31"]["location"][2] != 984 * 1024
                or actors["Save99.Mover42"]["rotation"][1] % 65536 != 49152
                or player["state"] != "PlayerWalking"):
            raise RuntimeError(f"Reverted challenge state at step {point['tick']} in {work}")
        _, y, z = player["location"]
        if point["tick"] == 195 and (y >= -9200 * 1024 or not 620 * 1024 <= z < 621 * 1024):
            raise RuntimeError(f"Incorrect book position in {work}")
        if point["tick"] == 620 and (y <= -8300 * 1024 or not 476 * 1024 <= z < 477 * 1024):
            raise RuntimeError(f"Failed to descend the stairs after restoring in {work}")


def grate_inputs(*, from_slot=False):
    # On the title load, pass the gnome while it is hiding. Aim down
    # slightly to lock onto the far block and keep the near one for
    # the second pedestal. A standalone map load has a later attack.
    if from_slot:
        approach = ("idle 230\nhold Left 35\nidle 18\nhold Up 56\nhold Left 1\nhold Up 41\n"
                    "idle 25\nhold Left 72\nidle 299\naxis MouseY -2\nidle 26\n")
        turn = "hold Right 72\nidle 20\n"
        wait = "idle 338\n"
    else:
        approach = ("idle 510\nhold Left 37\nidle 18\nhold Up 87\nidle 25\nhold Left 77\n"
                    "idle 50\n")
        turn = "hold Right 73\nidle 19\n"
        wait = "hold LeftMouse 169\nidle 168\n"

    return ("hold Right 46\nidle 22\nhold Up 315\nidle 16\nhold Right 3\nhold Up 112\nidle 25\n"
            "hold Right 16\nidle 14\nhold LeftMouse 61\nidle 260\nhold Right 3\nidle 10\nhold Up 22\n"
            "idle 25\naxis MouseY 3\nidle 23\nhold LeftMouse 68\nidle 590\nhold Right 82\nidle 17\n"
            "hold Up 24\nidle 20\nhold Right 42\nidle 16\nhold Up 46\nidle 23\nhold Right 1\nidle 26\n"
            "hold LeftMouse 60\nidle 235\nhold Left 5\nidle 23\nhold LeftMouse 62\nidle 533\n"
            "hold LeftMouse 63\n" + approach
            + "hold LeftMouse 52\nidle 558\nhold Down 85\nidle 30\nhold Left 187\nidle 80\n"
            "press LeftMouse\nidle 545\n" + turn + "hold Left 21\nidle 15\nhold Up 148\n"
            "idle 25\nhold Right 28\nidle 15\nhold Up 121\nidle 35\nhold Right 51\nidle 53\n"
            "axis MouseY -5\nidle 23\n" + wait + "hold Left 5\nidle 31\n")


def check_grates(work, step, actors, world):
    def coordinate(name, axis):
        return actors[f"{world}.{name}"]["location"][axis] / 1024

    for grid, gate, move, lift, base in ((1, 40, 975, 1545, 600), (0, 39, 2628, 3369, 608)):
        if (coordinate(f"GridMover{grid}", 1) != (-7552 if step < move else -7360)
                or coordinate(f"Mover{gate}", 2) != (base if step < lift else base + 320)):
            raise RuntimeError(f"Incorrect switch or gate {gate} at {step} in {work}")
    for block, plate, start, end, x in ((13, 2, 4167, 5022, -4562), (10, 5, 7416, 7986, -5554)):
        name = f"WingardiumBlock{block}"
        height = 480 if step < start else 580 if step < end else 474
        if (abs(coordinate(name, 2) - height) > 1
                or coordinate(f"Mover{plate}", 2) != (448 if step < end else 424)):
            raise RuntimeError(f"Incorrect lift or plate {plate} at {step} in {work}")
        if step >= end and (abs(coordinate(name, 0) - x) > 1
                            or abs(coordinate(name, 1) + 8064) > 3):
            raise RuntimeError(f"Block {block} left its pedestal at {step} in {work}")
    angle = actors[f"{world}.Mover29"]["rotation"][1] % 65536
    height = coordinate("Mover25", 2)
    if (angle != (16384 if step < 5136 else 41984)
            or (step < 7986 and height != 432)
            or (step == 7986 and not 432 < height < 624)
            or (step >= 8043 and height != 624)):
        raise RuntimeError(f"Incorrect exit at {step} in {work}")


def third_book(binary, root):
    initial = advance_challenge(binary, root)
    # Move both grates, hit the switches behind them, and lower the two
    # pedestals. This is one input stream, including the hits on the exit path.
    script = ("tick 0.016666667\nidle 120\npress F9\nidle 69\n"
              + grate_inputs()
              + "hold Up 149\nidle 8\nhold Left 45\nidle 6\nhold Up 43\nidle 6\nhold Right 95\n"
                "idle 6\naxis MouseY -6\nidle 106\nhold LeftMouse 189\nidle 352\nhold Down 84\n"
                "idle 30\nhold Right 181\nidle 74\npress LeftMouse\nidle 366\nhold Left 48\nidle 12\n"
                "hold Up 500\nidle 600\nhold Down 238\nidle 783\nhold Up 213\nidle 40\nhold Right 7\n"
                "idle 20\nhold Up 67\nidle 40\nhold Right 43\nidle 20\nhold Up 69\nidle 30\n"
                "hold Left 43\nidle 30\nhold Up 114\nidle 929\n")
    steps = [234, 975, 1545, 2628, 3369, 4167, 4851, 5022, 5136, 7416, 7815,
             7986, 8043, 8677, 8720, 8784, 8841, 8978, 9170, 9297, 9525, 9600,
             9987, 10182, 10225, 10430, 10990, 11042, 11085, 11128, 11849]
    work, text = run(binary, root, "Lev_Tut3", script, 11850, audio=True, size=(640, 480),
                     render_rate=60, bindings=("F9=LOADGAME 99",), slot_files=initial,
                     advance_slot=99, progress_frames=6, checkpoints=steps, timeout=1200,
                     capture=(1545, 3369, 4851, 5136, 7815, 8043, 8677, 8784, 8978, 9170,
                              9600, 9987, 10182, 10430, 11085))
    targets = [t for t in re.findall(r"^The Target is (\S+)", text, re.M) if t != "None"]
    expected = ("GridMover1", "spellTrigger20", "GridMover0", "GridMover0", "spellTrigger6",
                "WingardiumBlock13", "Target6", "WingardiumBlock10")
    if (targets != [f"Save99.{target}" for target in expected]
            or text.count("SavePointStuff: Save to slot:99") != 1
            or text.count("Saving game... filename:") != 1):
        raise RuntimeError(f"Unexpected grate, levitation or save sequence in {work}")
    for point in checkpoints(work, steps):
        step = point["tick"]
        actors = {a["id"]: a for a in point["actors"]["value"]}

        check_grates(work, step, actors, "Save99")
        if (("Save99.Star3" in actors) != (step < 8720)
                or ("Save99.savepoint9" in actors) != (step < 11085)):
            raise RuntimeError(f"Incorrect star or book at {step} in {work}")
        # Let the first pursuit end, then double back for a second encounter.
        if step in (8841, 8978, 9170, 9297, 9987, 10182, 10225, 10430):
            hit = step in (8978, 10182, 10225)
            chasing = step in (8841, 9987)
            gnome = "PickupBeans" if hit else "attackHarry" if chasing else "FindHide"
            if (actors["Save99.Harry1"]["state"] != ("hit" if hit else "PlayerWalking")
                    or actors["Save99.tut1gnome3"]["state"] != gnome):
                raise RuntimeError(f"Unexpected gnome encounter at {step} in {work}")
    slot = check_world_save(work, 99)
    info = slot.with_name("GameSaveInfo99")
    if info.read_bytes() != struct.pack("<4i", 0, 2, 55, -1) + b"\x09Lev_Tut3\0":
        raise RuntimeError(f"Unexpected third save book metadata in {work}")
    return {p.name: p.read_bytes() for p in (slot, info)}


def first_platform_inputs(*, from_slot=False):
    # The courtyard book restores the heading Harry had on contact.
    # Approach the block from the west-facing save or the original
    # north-facing direct map save. Both reach it at the same tick.
    walk = ("hold Right 13\nidle 61\nhold Up 159\nidle 13\n" if from_slot else
            "hold Right 57\nidle 17\nhold Up 152\nidle 20\n")
    return (walk + "hold Right 62\nidle 241\nhold Right 39\n"
            "idle 20\naxis MouseY -15\nidle 25\nhold LeftMouse 186\nidle 238\nhold Down 44\nidle 20\n"
            "hold Left 143\nidle 73\nhold Up 32\nidle 65\npress LeftMouse\nidle 384\nhold Right 71\n"
            "idle 18\nhold Up 101\nidle 20\nhold Left 31\nidle 18\nhold Up 97\nidle 8\nhold Right 36\n"
            "idle 616\nhold Up 65\nidle 402\nhold Up 140\n")


def check_first_platform(work, step, actors, world, ride):
    player = actors[f"{world}.Harry1"]
    if ({f"{world}.Star3", f"{world}.savepoint9"} & actors.keys()
            or actors[f"{world}.Mover25"]["location"][2] != 624 * 1024
            or actors[f"{world}.Mover29"]["rotation"][1] % 65536 != 41984
            or any(actors[f"{world}.Mover{i}"]["location"][2] != 424 * 1024 for i in (2, 5))):
        raise RuntimeError(f"Lost third book progress at {step} in {work}")
    block = actors[f"{world}.WingardiumBlock0"]["location"][2] / 1024
    pad = actors[f"{world}.Mover45"]["location"][2] / 1024
    # The authored base position has a fractional component.
    closed = -6047.98828125
    wall = actors[f"{world}.Mover43"]["location"][1] / 1024
    if (abs(block - (465 if step == 204 else 565 if step == 1184 else 474)) > 1
            or pad != (448 if step < 1716 else 424)
            or (step < 1828 and wall != closed)
            or (step == 1828 and not -6144 < wall < closed)
            or (step >= 1912 and wall != -6144)):
        raise RuntimeError(f"Incorrect courtyard switch at {step} in {work}")
    x, y, z = (v / 1024 for v in player["location"])
    if step in (3088, 3564) and z < 525:
        raise RuntimeError(f"Missed platform jump at {step} in {work}")
    if 3130 <= step <= 3455:
        platform = actors[f"{world}.LoopMover0"]
        px, py, pz = (v / 1024 for v in platform["location"])
        if (platform["state"] != "LoopMove" or player["state"] != "PlayerWalking"
                or abs(px - x) > 10 or abs(py - y) > 4 or abs(z - pz - 92) > 1):
            raise RuntimeError(f"Player left the moving platform at {step} in {work}")
        ride.append(py)
    if (f"{world}.Star4" in actors) != (step < 3620):
        raise RuntimeError(f"Unexpected courtyard star lifetime at {step} in {work}")
    if step == 3800 and (y < -5050 or abs(z - 476) > 1 or player["state"] != "PlayerWalking"):
        raise RuntimeError(f"Failed to enter the far doorway in {work}")


def courtyard(binary, root):
    files = third_book(binary, root)
    # Load the third book in a fourth process. The player has to lift
    # another block, jump on a moving platform, ride it, and jump off.
    script = ("tick 0.016666667\nidle 120\npress F9\nidle 69\n"
              + first_platform_inputs() + "idle 285\nidle 200\n")
    keys = {3053: {"Ctrl"}, 3067: set(), 3529: {"Ctrl"}, 3543: set()}
    steps = [204, 1184, 1716, 1828, 1912, 3032, 3088, 3130, 3256, 3368, 3455,
             3564, 3592, 3620, 3800]
    work, text = run(binary, root, "Lev_Tut3", script, 3900, audio=True, size=(640, 480),
                     render_rate=60, bindings=("F9=LOADGAME 99",), slot_files=files, held_keys=keys,
                     progress_frames=5, checkpoints=steps, timeout=600,
                     capture=(204, 1184, 1828, 3088, 3130, 3455, 3564, 3800))
    if ("Possessed PlayerPawn: Harry Save99.Harry1" not in text
            or "The Target is Save99.WingardiumBlock0" not in text
            or "Saving game... filename:" in text):
        raise RuntimeError(f"Unexpected courtyard reload or spell target in {work}")
    ride = []
    for point in checkpoints(work, steps):
        step = point["tick"]
        actors = {a["id"]: a for a in point["actors"]["value"]}
        check_first_platform(work, step, actors, "Save99", ride)
    if ride[-1] - ride[0] < 330 or any(b <= a for a, b in zip(ride, ride[1:])):
        raise RuntimeError(f"Missing forward platform travel in {work}")


def mover_resume(binary, root):
    # Save while the door leaves are swinging in opposite directions.
    # The mover and its Actor base each have their own PhysAlpha and PhysRate.
    drag = lock_drag()
    script = lock_route(drag) + "idle 146\npress F5\nidle 650\n"
    steps = [6299, 6300, 6320, 6368, 6400, 6420, 6480, 6540]
    work, text = run(binary, root, "Lev_Tut3", script, 6900, audio=True, size=(640, 480),
                     render_rate=60, bindings=("F5=SAVEGAME 0",), drag=drag,
                     progress_frames=1, checkpoints=steps, capture=(6299, 6368, 6540), timeout=900)
    if ("The Target is Lev_Tut3.spellTrigger4" not in text
            or text.count("Saving game... filename:") != 1):
        raise RuntimeError(f"Missing door trigger or manual save in {work}")
    slot = check_world_save(work)

    def door_positions(path, ticks, package):
        positions = []
        for point in checkpoints(path, ticks):
            actors = {a["id"]: a for a in point["actors"]["value"]}
            left, right = (actors[f"{package}.Mover{i}"] for i in (0, 1))
            angle = left["rotation"][1] % 65536
            if ((angle + right["rotation"][1]) % 65536
                    or left["state"] != "TriggerToggle" or right["state"] != "TriggerToggle"):
                raise RuntimeError(f"Door leaves diverged at {point['tick']} in {path}")
            positions.append(angle)
        return positions

    expected = door_positions(work, steps, "Lev_Tut3")
    if not (0 < expected[0] < expected[1] < expected[2] < expected[3] == expected[4] == 16384
            and 16384 > expected[5] > expected[6] > expected[7] == 0):
        raise RuntimeError(f"Incomplete door cycle {expected} in {work}")

    # F5 snapshots before the next update. F9 restores that pose at 121,
    # holds it through login at 122 and advances again from 123.
    ticks = [122 + step - steps[0] for step in steps]
    fresh, log = run(binary, root, "Lev_Tut3", "tick 0.016666667\nidle 120\npress F9\nidle 500\n",
                     530, audio=True, size=(640, 480), render_rate=60, progress_frames=5,
                     bindings=("F9=LOADGAME 0",), slot_files={slot.name: slot.read_bytes()},
                     checkpoints=ticks, capture=(122, 191, 363), timeout=300)
    if "Possessed PlayerPawn: Harry Save0.Harry1" not in log or "Saving game... filename:" in log:
        raise RuntimeError(f"Did not resume manual save in {fresh}")
    actual = door_positions(fresh, ticks, "Save0")
    if actual != expected:
        raise RuntimeError(f"Restored door motion {actual} differs from {expected} in {fresh}")


def select_first_slot(width=640, *, confirm_delay=160, title_pause=0):
    # The original menu is centered at a fixed height of 480 in these runs.
    # Redistribute the wait around the confirmation click without moving
    # the start of the controls or any simulation checkpoints.
    if not 0 < confirm_delay < 230:
        raise ValueError("Keep a pause on both sides of slot confirmation")
    if title_pause < 0:
        raise ValueError("The title pause must be nonnegative")
    left = (width - 640) // 2
    return (f"tick 0.016666667\nidle {1920 + title_pause}\nmouse {left + 331} 372\nidle 2\npress LeftMouse\n"
            f"idle 150\nmouse {left + 142} 153\nidle 2\npress LeftMouse\n"
            f"idle {confirm_delay}\nmouse {left + 311} 419\nidle 2\npress LeftMouse\n"
            f"idle {230 - confirm_delay}\n")


def school_route():
    # After the patrol, climb the shelves, collect beans and trade for the card.
    # Start the northward run just after turning so the last jump catches
    # the lip while falling. Keep the jump times and end of the run fixed.
    ledges = ("hold Up 382\nidle 24\nhold Right 43\nidle 15\nhold Up 92\nidle 99\nhold Up 27\n"
              "idle 29\nhold Left 43\nidle 17\nhold Up 182\nidle 509\nidle 75\nhold Up 114\n"
              "idle 37\nhold Right 43\nidle 24\nhold Up 229\nidle 25\nhold Left 43\nidle 21\n"
              "hold Up 149\nidle 23\nhold Left 43\nidle 3\nhold Up 540\nidle 105\n"
              "hold Up 419\nidle 1850\nhold Right 13\nidle 16\nhold Up 242\nidle 216\n")
    beans = ("hold Up 317\nidle 79\nhold Right 57\nidle 20\nhold Up 114\nidle 42\n"
             "hold Right 28\nidle 12\nhold Up 209\nidle 61\nidle 135\nhold Right 43\nidle 16\n"
             "hold Up 49\nidle 15\nhold Left 43\nidle 16\nhold Up 78\nidle 18\nhold Left 43\n"
             "idle 18\nhold Up 88\nidle 44\nidle 235\nhold Right 17\nidle 18\nhold Up 38\n"
             "idle 26\nhold Right 24\nidle 10\nhold Up 69\nidle 34\nhold Left 85\nidle 15\n"
             "hold Up 137\nidle 54\nidle 55\nhold Down 88\nidle 22\nhold Left 40\nidle 20\n"
             "hold Up 238\nidle 134\nhold Left 17\nidle 18\nhold Up 38\nidle 26\nhold Left 24\n"
             "idle 10\nhold Up 69\nidle 34\nhold Right 85\nidle 15\nhold Up 137\nidle 75\n"
             "hold Down 71\nidle 16\nhold Right 41\nidle 22\nhold Up 93\nidle 1708\n")
    trade = ("hold Left 58\nidle 16\nhold Up 112\nidle 1483\nhold Left 24\nidle 16\n"
             "hold Up 24\nidle 717\nhold Right 54\nidle 18\nhold Up 156\nidle 19\nhold Left 8\n"
             "idle 18\nhold Up 498\nidle 840\n")
    classroom = ("hold Up 137\nidle 21\nhold Left 43\nidle 19\nhold Up 208\nidle 4320\n"
                 "hold Up 331\nidle 2245\nhold Left 18\nidle 15\nhold Up 154\nidle 28\n"
                 "hold Right 43\nidle 20\nhold Up 164\nidle 1492\nidle 6\n")
    jumps = [(15321, 15333), (15549, 15561), (16159, 16182), (16254, 16276),
             (16346, 16368), (19952, 19966), (20918, 20931), (22169, 22185), (28962, 28991)]
    keys = {start: {"Ctrl"} for start, _ in jumps}
    keys.update({end: set() for _, end in jumps})
    # Take one passing round, then exercise the lower grade exit.
    stroke = lesson_stroke([(492, 181), (429, 194), (366, 222), (329, 270), (312, 334),
                            (312, 400), (328, 485), (392, 548), (501, 587), (602, 579),
                            (696, 529), (714, 437), (710, 350), (635, 294), (531, 290),
                            (476, 326), (448, 391), (468, 430)])
    # Release the second attempt midway. This keeps the lower grade explicit
    # and leaves room for the different lengths of the voiced verdict.
    partial = stroke[:len(stroke) // 2]
    lesson = (f"hold LeftMouse {len(stroke) + 1}\nidle 1251\n"
              f"hold LeftMouse {len(partial) + 1}\nidle {4824 + len(stroke) - len(partial)}\n")
    script = select_first_slot() + climb_route() + ledges + beans + trade + classroom + lesson
    return script, keys, stroke + partial


def first_travel(binary, root):
    _, files = opening_save(binary, root)
    return leave_tutorial(binary, root, files)


def leave_tutorial(binary, root, files):
    script, keys, drag = school_route()
    # Count the physical beans only. The HUD also creates a BeansHudItem.
    beans = {2250: 29, 15216: 23, 15722: 21, 16182: 19, 16412: 17, 16864: 16,
             20024: 11, 20524: 9, 21706: 7, 22894: 3, 27224: 3, 41383: 3,
             42123: 11, 43103: 11, 44293: 11}
    cards = {25844: ("CutIdleing", "Wait", 3136),
             26644: ("PickingUpWizardCard", "Rising", 3008),
             27224: ("PlayerWalking", None, 3008)}
    lesson = {37271: "Template", 38223: "Draw", 38798: "Judge", 39853: "Template",
              40033: "Draw", 40513: "Judge"}
    steps = sorted({*beans, *cards, *lesson, 15354, 29104, 30944, 41383, 43103, 44293})
    work, log = run(binary, root, "startup", script, 45013, audio=True, size=(640, 480),
                    render_rate=60, checkpoints=steps, drag=drag, held_keys=keys,
                    slot_files=files, advance_slot=0, progress_frames=6, timeout=2100,
                    capture=(2250, 15354, 16412, 20024, 22894, 26644, 29104, 38223, 40513, 44293))
    markers = ["ChangePage Transient.FESlotPage", "Browse: save0.usa", "LoadMap: save0.usa",
               "Possessed PlayerPawn: Harry save0.Harry0", "Browse: LEV_TUT1B.UNR",
               "LoadMap: LEV_TUT1B.UNR", "Possessed PlayerPawn: Harry Lev_Tut1b.Harry0",
               "SavePointStuff: Save to slot:0", "Saving game... filename:"]
    remaining = log
    for marker in markers:
        _, found, remaining = remaining.partition(marker)
        if not found:
            raise RuntimeError(f"Missing campaign transition {marker} in {work}")
    if ("ChangePage Transient.FEStoryBookPage" in log or log.count("Saving game... filename:") != 1
            or re.findall(r"^SavePointStuff: Save to slot:(\d+)", log, re.M) != ["0"]):
        raise RuntimeError(f"Occupied menu slot restarted or saved to the wrong slot in {work}")
    if re.findall(r"^Playing sound spell_trace_(\w+)", log, re.M) != ["correct", "incorrect"]:
        raise RuntimeError(f"Unexpected Flipendo lesson verdicts in {work}")
    for point in checkpoints(work, steps):
        step = point["tick"]
        actors = {a["id"]: a for a in point["actors"]["value"]}
        if step in beans:
            count = sum(a["class"].startswith("HProps.") and a["class"].endswith("Bean")
                        for a in actors.values())
            if count != beans[step]:
                raise RuntimeError(f"Found {count} beans at {step} in {work}")
        if step >= 42123:
            player = actors["Lev_Tut1b.Harry0"]
            expected = "CutAnimating" if step == 42123 else "PlayerWalking"
            if (player["state"] != expected
                    or actors["Lev_Tut1b.flipbarrel1"]["state"] != "waitforspell"
                    or abs(player["location"][2] - 796 * 1024) > 1024):
                raise RuntimeError(f"Missing challenge arrival at {step} in {work}")
            continue
        player = actors["save0.Harry0"]
        if step in (15354, 16182, 29104):
            height = {15354: 406, 16182: 404, 29104: 703}[step]
            if abs(player["location"][2] - height * 1024) > 1024:
                raise RuntimeError(f"Missed jump at {step} in {work}")
        if step in (16412, 20024) and player["state"] != "FallingMount":
            raise RuntimeError(f"Missed ledge at {step} in {work}")
        if step in cards:
            card = actors.get("save0.WCDumbldore0", {}).get("state")
            door = actors["save0.Mover35"]["location"][0]
            if (player["state"], card, door / 1024) != cards[step]:
                raise RuntimeError(f"Card exchange failed at {step} in {work}")
        if step == 30944 and (player["state"] != "PlayerWalking"
                              or abs(player["location"][2] - 924 * 1024) > 1024):
            raise RuntimeError(f"Did not regain control upstairs in {work}")
        if step in lesson and (player["state"] != "SpellLearning"
                               or actors["save0.SpellLearnTrigger0"]["state"] != lesson[step]):
            raise RuntimeError(f"Unexpected Flipendo lesson state at {step} in {work}")
        if step == 41383 and (player["state"] != "CutIdleing" or "save0.SpellLearnTrigger0" in actors):
            raise RuntimeError(f"Did not leave the lesson in {work}")
    slot = check_world_save(work)
    info = slot.with_name("GameSaveInfo0")
    if info.read_bytes() != struct.pack("<4i", 1, 0, 5, -1) + b"\x0aLEV_TUT1B\0":
        raise RuntimeError(f"Unexpected challenge autosave metadata in {work}")
    return {p.name: p.read_bytes() for p in (slot, info)}


def release_aim(binary, root):
    # A small residual walking speed kept the moving camera locked after
    # key release. Check two headings far from the world origin.
    def replay(rate):
        result = {}
        samples = (("Lev_Tut3", "Harry1", 330, 70), ("Lev3_DungeonB", "harry0", 60, 30))
        for level, pawn, wait, duration in samples:
            release = wait + duration
            steps = [wait - 10, release - 8, release + 6, release + 106,
                     release + 170, release + 220, release + 320]
            script = (f"tick 0.016666667\nidle {wait}\nhold Up {duration}\n"
                      "idle 181\naxis MouseY 6\nidle 22\nhold LeftMouse 66\nidle 212\n")
            ticks = [step * rate // 60 for step in steps]
            work, _ = run(binary, root, level, script, (release + 340) * rate // 60,
                          audio=True, render_rate=rate, size=(640, 480), checkpoints=ticks,
                          capture=(ticks[1], ticks[4], ticks[5]), timeout=240)
            stop = None
            for step, point in zip(steps, checkpoints(work, ticks), strict=True):
                player, = (a for a in point["actors"]["value"] if a["id"] == f"{level}.{pawn}")
                pitch = point["camera"]["value"]["rotation"][0]
                if step == steps[0]:
                    start = player["location"]
                    rest_pitch = pitch
                if step in steps[1:3] and not any(player["velocity"]):
                    raise RuntimeError(f"Missing walk or deceleration at {step} in {work}")
                if step >= steps[3]:
                    if stop is None:
                        stop = player["location"]
                    if (stop == start or stop != player["location"] or any(player["velocity"])):
                        raise RuntimeError(f"Drift after release at {step} in {work}: {player}")
                    aiming = step == steps[5]
                    if player["state"] != ("playeraiming" if aiming else "PlayerWalking"):
                        raise RuntimeError(f"Unexpected aim state at {step} in {work}")
                    if aiming and pitch <= rest_pitch:
                        raise RuntimeError(f"Upward aim blocked after walking at {step} in {work}")
                result[level, step] = {k: point[k] for k in ("actors", "animation", "audio", "camera")}
        return result

    compare_rates(replay)


def death_before_book(binary, root):
    # With no menu slot or book, the temporary slot is absent. Reach the
    # pit with the normal forward key and let the death script finish.
    ticks = [75, 125, 270, 553]
    script = "tick 0.016666667\nidle 90\nhold Up 156\nidle 325\n"
    work, text = run(binary, root, "Lev3_DungeonB", script, 560, size=(800, 600),
                     checkpoints=ticks, audio=True, progress_frames=5)
    if (text.count("SavePointStuff: Load From slot:99") != 1
            or text.count("LoadMap: Lev3_DungeonB.unr?") != 2
            or text.count("Possessed PlayerPawn: Harry Lev3_DungeonB.harry0") != 2
            or any((work / "Home").rglob("*.usa"))):
        raise RuntimeError(f"Expected a clean map restart without a temporary save in {work}")
    actors = []
    for point in checkpoints(work, ticks):
        player, = (a for a in point["actors"]["value"] if a["id"] == "Lev3_DungeonB.harry0")
        actors.append(player)
    start, walking, dead, back = actors
    if ([a["state"] for a in actors] != ["PlayerWalking", "PlayerWalking", "stateDead", "PlayerWalking"]
            or not any(walking["velocity"]) or any(back["velocity"])
            or dead["location"][2] >= start["location"][2]
            or back["location"] != start["location"]):
        raise RuntimeError(f"Unexpected death or respawn state in {work}: {actors}")


if __name__ == "__main__":
    checks = {"pawn_visibility": pawn_visibility, "alohomora": alohomora,
              "alohomora_timing": alohomora_timing, "chest_collision": chest_collision,
              "savepoint": savepoint, "pickup": pickup,
              "wingardium": wingardium, "wingardium_timing": wingardium_timing,
              "challenge_save": challenge_save, "climb": climb,
              "courtyard": courtyard,
              "mover_resume": mover_resume,
              "first_travel": first_travel,
              "release_aim": release_aim, "death_before_book": death_before_book}
    checks[sys.argv[3]](Path(sys.argv[1]), Path(sys.argv[2]))
