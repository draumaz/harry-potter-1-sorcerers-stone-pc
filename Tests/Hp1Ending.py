"""Finish the occupied slot from the last book, using only ordinary game input."""

from pathlib import Path
import re
import struct
import sys

from Hp1Campaign import checkpoints, select_first_slot
from Hp1FlyKeys import check_chess_save
from Hp1Menu import check_world_save, run
from Hp1Potions import xyz


def mirror_route():
    # Enter the room. Strafe into the line of fire and cast once the
    # column is shaking and the opponent is on its far side.
    columns = (
        "hold Left 38\nidle 14\nhold Up 305\nidle 3137\n"
        "hold Right 104\nidle 14\nhold LeftMouse 35\nidle 319\n"
        "hold Right 374\nidle 15\nhold Left 118\nidle 28\n"
        "hold Up 44\nidle 54\nhold LeftMouse 36\nidle 319\n"
        "hold Right 340\nidle 14\nhold Left 137\nidle 153\n"
        "hold LeftMouse 36\nidle 285\n"
        "hold Right 260\nidle 110\nhold Left 102\nidle 37\n"
        "hold Up 24\nidle 179\nhold LeftMouse 42\nidle 56\n"
    )
    # Turn the Mirror. Put distance between Harry and each tracking
    # projectile, then line up the return shot from behind the glass.
    first = (
        "hold Up 81\nidle 9\nhold LeftMouse 50\nidle 8\n"
        "hold Left 248\nidle 4\nhold Down 178\nidle 46\n"
        "hold Up 115\nidle 10\nhold LeftMouse 49\nidle 7\nhold Right 162\n"
    )
    second = (
        "idle 166\nhold Down 66\nidle 4\nhold Right 47\nidle 16\n"
        "hold Left 267\nidle 3\nhold Down 145\nidle 77\n"
        "hold Up 113\nidle 10\nhold LeftMouse 49\nidle 7\nhold Right 180\n"
    )
    third = (
        "idle 150\nhold Down 66\nidle 4\nhold Right 56\nidle 24\n"
        "hold Left 267\nidle 3\nhold Down 145\nidle 77\n"
        "hold Up 113\nidle 10\nhold LeftMouse 49\nidle 7\nhold Right 164\n"
    )
    fourth = (
        "idle 156\nhold Down 68\nidle 4\nhold Right 68\nidle 24\n"
        "hold Left 267\nidle 3\nhold Down 145\nidle 77\n"
        "hold Up 113\nidle 10\nhold LeftMouse 49\nidle 7\nhold Right 164\n"
    )
    # One mouse sample for each hold frame after the initial press.
    drag = [(0, 0)] * (34 + 35 + 35 + 41)
    drag += [(3, 1)] * 18 + [(0, 0)] * 31
    drag += ([(3, 0)] * 36 + [(0, 0)] * 12) * 4
    return columns + first + second + third + fourth, drag


def check_hits(work, text):
    labels = {"-": "None", "M": "save0.MirrorInnerBoxObj0"}
    expected = "-4------3-------2---------1M-M----M---M---M--"
    names = [labels.get(ch, f"save0.Hub5Column{ch}") for ch in expected]
    if re.findall(r"^The Target is (\S+)", text, re.M) != names:
        raise RuntimeError(f"Unexpected column or Mirror targets in {work}")
    turns = re.findall(r"^Mirror start pt (\d+), target pt (\d+)", text, re.M)
    if turns != [("16384", "43597"), ("43597", "21751")] + [("21749", "21751")] * 3:
        raise RuntimeError(f"Unexpected Mirror orientation changes in {work}")
    # The first turn sets up the glass. Each subsequent turn reflects
    # two spells. A high total alone can hide a missed return.
    volleys = [len(re.findall(r"^reflected ", part, re.M))
               for part in re.split(r"^Mirror start pt ", text, flags=re.M)]
    if volleys != [0, 0, 2, 2, 2, 2]:
        raise RuntimeError(f"Unexpected reflected volleys {volleys} in {work}")


def check_columns(samples, work):
    for index, wobble, fall, impact in ((4, 3844, 3880, 3928), (3, 4756, 4856, 4904),
                                       (2, 5765, 5864, 5909), (1, 6854, 6908, 6953)):
        name = f"save0.Hub5Column{index}"
        if (samples[wobble][name]["state"] != "Wobbling"
                or samples[fall][name]["state"] != "isFalling"
                or name in samples[impact]
                or samples[impact]["save0.BossQuirrel0"]["state"] != "stateHitByColumn"):
            raise RuntimeError(f"Missing strike by column {index} in {work}")
        left = {n for n in range(6) if f"save0.Hub5Column{n}" in samples[impact]}
        if left != set(range(index)) | {5}:
            raise RuntimeError(f"Unexpected remaining columns {left} after {impact} in {work}")


def check_returns(samples, work):
    for index, (dodge, impact, location) in enumerate((
        (7440, 8010, (814, -3367, -4)),
        (8690, 9140, (823, -3372, -3)),
        (9790, 10304, (834, -3354, -3)),
        (10910, 11472, (843, -3366, -4)),
    )):
        before, after = samples[dodge], samples[impact]
        tracking = f"save0.spellVoldemortTracking{index}"
        expected = "stateDead" if index == 3 else "stateHitByColumn"
        if (before[tracking]["state"] != "Flying" or tracking in after
                or before["save0.Harry1"]["state"] != "PlayerWalking"
                or any(name.startswith("save0.Hub5Column") for name in before)
                or after["save0.BossQuirrel0"]["state"] != expected
                or xyz(after["save0.Harry1"]) != location
                or after["save0.Mirror0"]["rotation"][1] % 65536 != 21749):
            raise RuntimeError(f"Failed Mirror return at {impact} in {work}")


def check_story(text, work):
    narration = re.findall(r"^Playing sound STORYBOOK(\d+)$", text, re.M)
    if narration != ["29", "30", "31", "34", "35", "37", "38", "39", "40", "41"]:
        raise RuntimeError(f"Unexpected end story sequence {narration} in {work}")
    for page in narration:
        if not re.search(rf"^<HP1_LAYER2> AllDialog\.STORYBOOK{page} "
                         r"rate=22050 channels=1 bytes=[1-9]\d*$", text, re.M):
            raise RuntimeError(f"Missing narration for page {page} in {work}")
    if not re.search(r"^<HP2_VERIFY> nonzero_audio_frames=[1-9]\d*", text, re.M):
        raise RuntimeError(f"Silent ending in {work}")


def credit_roll():
    # From the folio, Escape starts the scroll. Let it pass the last
    # credit and restart before returning to the main menu.
    return "press Escape\nidle 15208\npress Escape\nidle 760\n"


def credit_steps():
    return [300, 640, 1030, 1660, 2320, 3270, 4210, 5260, 6350, 7280,
            8360, 9240, 10180, 11330, 12800, 13900, 15200, 15360, 15670]


def check_credits(work, text, base, *, reloaded):
    from Hp1Display import image

    sequence = re.findall(r"^ChangePage (\S+)", text, re.M)
    if (sequence[-3:] != ["Transient.FEFolioPage0", "Transient.FECreditsPage0",
                          "Transient.FEMainPage0"]
            or sequence.count("Transient.FECreditsPage0") != 1
            or text.count("SavePointStuff: SetSelectedSlot:-1") != 1
            or "OpenBook ENDGAME, Transient.FEFolioPage0" not in text):
        raise RuntimeError(f"Missing endgame folio, credits or title screen in {work}")

    # Compare the first line against itself as it scrolls upwards and
    # wraps. Use only pixels from this run. Exclude the replay overlay.
    def heading(tick, y):
        return image(work, base + tick).crop((180, y, 460, y + 17)).convert("L")

    first = heading(300, 420)
    if first.histogram()[255] < 1000:
        raise RuntimeError(f"Missing opening credits in {work}")
    # These two Escape timings land on opposite sides of a pixel
    # boundary at step 640. Both show the same row on the next roll.
    rows = (249 if reloaded else 250, 55, 440)
    for tick, y in zip((640, 1030, 13900), rows):
        if heading(tick, y).tobytes() != first.tobytes():
            raise RuntimeError(f"Credits scroll or restart failed at {tick} in {work}")
    frames = set()
    for tick in credit_steps():
        if not 1030 <= tick <= 12800:
            continue
        body = image(work, base + tick).crop((160, 10, 480, 470)).convert("L")
        if body.histogram()[255] < 3000 or body.tobytes() in frames:
            raise RuntimeError(f"Missing or repeated credit text at {tick} in {work}")
        frames.add(body.tobytes())
    menu = image(work, base + 15670)
    if len(menu.getcolors(640 * 480)) < 256:
        raise RuntimeError(f"Title screen failed to return after credits in {work}")


def office_save(binary, root, files, *, uninterrupted=False):
    offset = 2124
    route, drag = mirror_route()
    steps = [3690, 3844, 3880, 3928, 4756, 4856, 4904, 5765, 5864, 5909, 6854, 6908, 6953,
             7440, 8010, 8690, 9140, 9790, 10304, 10910, 11472, 11596, 11760, 12772,
             13272, 14700, 16900, 19300, 19972, 20572, 21472, 23272, 24500]
    ticks = [offset + step for step in steps]
    # The office scene is still fading out at 23400. Wait for the
    # endgame folio to finish opening before sending Escape.
    tail = "idle 13600\n"
    stop = offset + 24600
    if uninterrupted:
        # The fight uses 11179 input frames after the title selection.
        tail = "idle 13321\n" + credit_roll()
        base = offset + 24500
        ticks.extend(base + step for step in credit_steps())
        stop = base + 15810
    work, text = run(
        binary, root, "startup", select_first_slot() + route + tail, stop,
        audio=True, size=(640, 480), render_rate=60, checkpoints=ticks, capture=ticks,
        slot_files=files, advance_slot=0, progress_frames=3, drag=drag, timeout=1500)
    if (re.findall(r"^LoadMap: (\S+?)(?:\?|\s)", text, re.M) !=
            ["Entry", "startup.unr", "save0.usa", "snapes_office.unr"]
            or "Possessed PlayerPawn: Harry save0.Harry1\n" not in text
            or "Possessed PlayerPawn: Harry Snapes_Office.Harry0\n" not in text
            or text.count("Saving game... filename:") != 1
            or re.findall(r"^SavePointStuff: Save to slot:(\d+)", text, re.M) != ["0"]
            or re.findall(r"^OpenBook (\w+)", text, re.M) != ["Splash", "STORYBOOKPAGE", "ENDGAME"]
            or "OpenBook ENDGAME, Transient.FEFolioPage0" not in text):
        raise RuntimeError(f"Expected the final story, office save and endgame folio in {work}")
    check_hits(work, text)
    check_story(text, work)
    if uninterrupted:
        check_credits(work, text, base, reloaded=False)
    samples = {r["tick"] - offset: {a["id"]: a for a in r["actors"]["value"]}
               for r in checkpoints(work, ticks)}
    check_columns(samples, work)
    check_returns(samples, work)
    for step, state in ((11596, "CutIdleing"), (11760, "CutMovingTo"), (12772, "CutAnimating"),
                        (13272, "PlayerWalking"), (19972, "PlayerWalking")):
        if (samples[step]["save0.BossQuirrel0"]["state"] != "stateDead"
                or samples[step]["save0.Harry1"]["state"] != state):
            raise RuntimeError(f"Missing defeat sequence at {step} in {work}")
    for step, state in ((20572, "CutAnimating"), (21472, "CutMovingTo"), (23272, "CutIdle")):
        actors = samples[step]
        if (any(n.startswith("save0.") for n in actors)
                or actors["Snapes_Office.Harry0"]["state"] != "CutIdleing"
                or actors["Snapes_Office.CutSnape1"]["state"] != state):
            raise RuntimeError(f"Incorrect office cutscene at {step} in {work}")
    world = check_world_save(work)
    info = world.with_name("GameSaveInfo0")
    if info.read_bytes() != struct.pack("<4i", 49, 3, 277, -1) + b"\x0esnapes_office\0":
        raise RuntimeError(f"Incorrect office metadata in {work}")
    check_chess_save(work, points=277)
    return {p.name: p.read_bytes() for p in (world, info)}


def credits(binary, root, files):
    offset = 2124
    base = offset + 4090
    office = {
        200: ("CutMovingTo", (-1531, -615, -104)),
        880: ("CutMovingTo", (-911, -608, -103)),
        1270: ("CutTurningTo", (-335, -561, -103)),
        1610: ("CutMovingTo", (-289, -217, -103)),
        2150: ("CutIdle", (-361, 47, -103)),
        3500: ("CutIdle", (-361, 47, -103)),
    }
    ticks = [offset + step for step in office]
    captures = ticks + [base + step for step in credit_steps()]
    work, text = run(
        binary, root, "startup", select_first_slot() + "idle 4090\n" + credit_roll(),
        base + 15810, audio=True, size=(640, 480), render_rate=60, checkpoints=ticks,
        capture=captures, slot_files=files, progress_frames=1, timeout=1200)
    if (text.count("Browse: save0.usa") != 1 or text.count("LoadMap: save0.usa") != 1
            or "Possessed PlayerPawn: Harry save0.Harry0\n" not in text
            or "Saving game... filename:" in text or "SavePointStuff: Save to slot:" in text
            or "OpenBook STORYBOOKPAGE" in text
            or not re.search(r"^<HP2_VERIFY> nonzero_audio_frames=[1-9]\d*", text, re.M)):
        raise RuntimeError(f"Incorrect office reload in {work}")
    for record in checkpoints(work, ticks):
        step = record["tick"] - offset
        actors = {a["id"]: a for a in record["actors"]["value"]}
        snape = actors["save0.CutSnape1"]
        if ((snape["state"], xyz(snape)) != office[step]
                or actors["save0.Harry0"]["state"] != "CutIdleing"):
            raise RuntimeError(f"Unexpected office action at {step} in {work}")
    check_chess_save(work, points=277)
    check_credits(work, text, base, reloaded=True)
    print(f"HP1 office reload, complete credits roll and return to title verified in {work}")


if __name__ == "__main__":
    from Hp1Resume import load_checkpoint

    binary, root, receipt = map(Path, sys.argv[1:])
    stage, files = load_checkpoint(binary, root, receipt)
    if stage != "mirror_book":
        raise ValueError(f"Expected the last book before the Mirror, got {stage}")
    office_save(binary, root, files, uninterrupted=True)
    print("HP1 Mirror, storybook, office, credits and return to title verified in one launch")
