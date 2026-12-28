"""Continue a new game through the original occupied slot in the HP1 reference player."""

import re
import struct
import sys
from pathlib import Path

from Hp1Campaign import checkpoints, first_travel, select_first_slot
from Hp1Menu import check_world_save, run


def from_menu(binary, root, files, route, steps, captures, limit, targets, metadata, *, keys=None,
              map_metadata=b"\x0aLEV_TUT1B\0", progress_frames=2,
              pawn="Harry save0.Harry0", drag=(), same_info=False, rate=60, trace_rng=False,
              width=640, confirm_delay=160, title_pause=0):
    menu = select_first_slot(width, confirm_delay=confirm_delay, title_pause=title_pause)
    script = menu + route + "idle 180\n"
    work, text = run(binary, root, "startup", script, limit, audio=True, size=(width, 480),
                     render_rate=rate, checkpoints=steps, held_keys=keys, capture=captures,
                     slot_files=files, advance_slot=0, progress_frames=progress_frames, drag=drag,
                     timeout=1200, same_info=same_info, trace_rng=trace_rng)
    if (text.count("Browse: save0.usa") != 1 or f"Possessed PlayerPawn: {pawn}\n" not in text
            or "ChangePage Transient.FEStoryBookPage" in text
            or text.count("Saving game... filename:") != 1
            or re.findall(r"^SavePointStuff: Save to slot:(\d+)", text, re.M) != ["0"]):
        raise RuntimeError(f"Failed to advance the selected menu slot in {work}")
    hits = re.findall(r"^The Target is (\S+)", text, re.M)
    if hits != ["None" if name is None else f"save0.{name}" for name in targets]:
        raise RuntimeError(f"Unexpected spell targets {hits} in {work}")
    slot = check_world_save(work)
    info = slot.with_name("GameSaveInfo0")
    if info.read_bytes() != struct.pack("<4i", *metadata) + map_metadata:
        raise RuntimeError(f"Wrong challenge checkpoint metadata in {work}")
    saved = {f.name: f.read_bytes() for f in (slot, info)}
    samples = {p["tick"]: {a["id"]: a for a in p["actors"]["value"]}
               for p in checkpoints(work, steps)}
    return work, saved, samples


def first_book(binary, root, files):
    # Push the barrel twice and go back through the side passage.
    barrel = ("idle 880\nhold Left 33\nidle 24\naxis MouseY -5\nidle 23\nhold LeftMouse 66\n"
              "idle 364\nhold Right 5\nidle 16\nhold Up 161\nidle 36\naxis MouseY -5\nidle 18\n"
              "hold LeftMouse 69\nidle 321\nhold Right 3\nidle 23\nhold Up 360\nidle 549\n"
              "hold Down 86\nidle 16\nhold Left 43\nidle 16\nhold Up 233\nidle 400\n"
              "hold Up 57\nidle 20\nhold Right 43\nidle 17\nhold Up 251\nidle 1150\n")
    # The first switch admits the player to a star and the bridge controls.
    switches = ("hold Left 68\nidle 32\nhold LeftMouse 66\nidle 576\nhold Left 31\nidle 20\n"
                "hold Up 44\nidle 20\nhold Left 43\nidle 20\nhold Up 421\nidle 400\n"
                "hold Left 35\nidle 18\nhold Up 105\nidle 20\nhold Right 40\nidle 25\n"
                "hold Up 187\nidle 35\nhold Down 25\nidle 20\nhold Right 38\nidle 20\n"
                "hold Up 181\nidle 40\nhold Right 43\nidle 21\nhold Up 385\nidle 78\n"
                "hold Up 93\nidle 25\nhold Right 42\nidle 25\nhold LeftMouse 76\nidle 795\n")
    # Cross the rotated bridge, wait for the encounter and enter the save book.
    crossing = ("hold Left 12\nidle 16\nhold Up 197\nidle 21\nhold Right 55\nidle 20\n"
                "hold Up 381\nidle 20\nhold Right 43\nidle 20\nhold Up 407\nidle 140\n"
                "hold Up 131\nidle 20\nhold Right 43\nidle 20\nhold Up 120\nidle 2410\n"
                "hold Left 20\nidle 25\nhold Up 42\nidle 386\n")
    steps = [2250, 3464, 3550, 4155, 4490, 6632, 8358, 9200, 11274,
             11745, 12723, 13083, 14741, 16034]
    work, saved, samples = from_menu(
        binary, root, files, barrel + switches + crossing, steps,
        (2250, 3550, 4490, 8358, 9200, 11274, 12723, 13083, 16034), 16405,
        ("flipbarrel1", "flipbarrel1", "spellTrigger9", "spellTrigger0"), (1, 2, 5, -1))

    for step, actors in samples.items():
        barrel = actors["save0.flipbarrel1"]
        if step in (3464, 4155):
            if barrel["state"] != "patrol":
                raise RuntimeError(f"Stationary barrel during push at {step} in {work}")
        else:
            expected = -7007 if step < 3464 else -7522 if step == 3550 else -8322
            state = "justwaitforever" if step >= 4490 else "waitforspell"
            if (barrel["state"] != state
                    or abs(barrel["location"][1] - expected * 1024) > 1024):
                raise RuntimeError(f"Unexpected barrel position at {step} in {work}")
        if (("save0.Star1" in actors) != (step < 9200)
                or ("save0.Star0" in actors) != (step < 13083)
                or ("save0.savepoint0" in actors) != (step < 16034)):
            raise RuntimeError(f"Lost or repeated star or book at {step} in {work}")
        if actors["save0.Mover2"]["rotation"][1] % 65536 != (0 if step < 11274 else 49152):
            raise RuntimeError(f"Bridge rotation failed at {step} in {work}")
    if (samples[8358]["save0.Mover51"]["location"][2] != 816 * 1024
            or samples[11745]["save0.Mover52"]["location"][2] != 816 * 1024):
        raise RuntimeError(f"Closed gate on the way to a star in {work}")
    x, _, z = samples[12723]["save0.Harry0"]["location"]
    if abs(x + 576 * 1024) > 15 * 1024 or abs(z - 620 * 1024) > 1024:
        raise RuntimeError(f"Did not cross the rotated bridge in {work}")
    if (samples[14741]["save0.NHNick0"]["state"] != "CutTalking"
            or samples[16034]["save0.Harry0"]["state"] != "PlayerWalking"):
        raise RuntimeError(f"Missing encounter or control after the bridge in {work}")
    return saved


def second_book(binary, root, files):
    # Cast twice to open the gate, then hit three switches for the hidden star.
    gate = ("hold Right 83\nidle 18\nhold Up 54\nidle 18\nhold Left 43\nidle 18\nhold Up 103\n"
            "idle 18\nhold Right 43\nidle 35\nhold LeftMouse 71\nidle 360\nhold Right 86\nidle 30\n"
            "axis MouseY 6\nidle 21\nhold LeftMouse 82\nidle 545\nhold Right 43\nidle 23\n"
            "hold Up 127\nidle 167\nhold Down 13\nidle 18\nhold Left 43\nidle 22\nhold Up 363\n"
            "idle 211\nhold Right 43\nidle 20\nhold Up 117\nidle 25\nhold Left 43\nidle 39\n")
    secret = ("hold Up 70\nidle 145\nhold LeftMouse 76\nidle 247\nhold Left 43\nidle 25\n"
              "hold LeftMouse 76\nidle 266\nhold Left 43\nidle 22\nhold LeftMouse 75\nidle 431\n"
              "hold Up 116\nidle 202\nhold Right 85\nidle 21\nhold Up 128\nidle 20\nhold Right 43\n"
              "idle 19\nhold Up 89\nidle 25\nhold Left 43\nidle 21\nhold Up 264\nidle 1037\n")
    # Push both blocks twice and climb all the way to the next checkpoint.
    blocks = ("hold Left 52\nidle 22\naxis MouseY -6\nidle 23\nhold LeftMouse 81\nidle 427\n"
              "hold Left 2\nidle 21\naxis MouseY -5\nidle 23\nhold LeftMouse 66\nidle 270\n"
              "hold Up 179\nidle 294\nhold Up 17\nidle 27\nhold Right 43\nidle 21\nhold Up 132\n"
              "idle 265\naxis MouseY -5\nidle 20\nhold LeftMouse 71\nidle 294\nhold Up 65\n"
              "idle 142\naxis MouseY -6\nidle 20\nhold LeftMouse 66\nidle 251\nhold Up 215\n"
              "idle 247\n")
    climb = ("hold Up 17\nidle 23\nhold Right 43\nidle 19\nhold Up 110\nidle 164\nhold Up 62\n"
             "idle 23\nhold Left 43\nidle 20\nhold Up 111\nidle 263\nhold Right 43\nidle 22\n"
             "hold Up 77\nidle 395\n")
    steps = [2250, 3720, 5278, 6020, 6610, 6906, 7122, 8923, 9531, 10390,
             10898, 11522, 12295, 12674, 13415, 13738]
    work, saved, samples = from_menu(
        binary, root, files, gate + secret + blocks + climb, steps,
        (2250, 3720, 6610, 6906, 9531, 10390, 11522, 12295, 13415), 13838,
        ("spellTrigger2", "spellTrigger1", "spellTrigger5", "spellTrigger4", "spellTrigger3",
         "GridMover1", "GridMover1", "GridMover2", "GridMover2"), (2, 3, 5, -1))

    for step, actors in samples.items():
        if actors.keys() & {"save0.Star0", "save0.Star1", "save0.savepoint0"}:
            raise RuntimeError(f"Repeated bridge pickup after menu reload at {step} in {work}")
        gate = 496 if step < 3720 else 672
        wall = 624 if step < 6610 else 816
        if (actors["save0.Mover15"]["location"][2] != gate * 1024
                or actors["save0.Mover65"]["location"][2] != wall * 1024):
            raise RuntimeError(f"Unexpected gate or secret wall position at {step} in {work}")
        if (("save0.Star38" in actors) != (step <= 6906)
                or ("save0.savepoint4" in actors) != (step < 13415)):
            raise RuntimeError(f"Unexpected secret star or save book at {step} in {work}")
        x = -2880 if step < 9531 else -2752 if step == 9531 else -2624
        y = -8256 if step < 11522 else -8064 if step == 11522 else -7872
        if (actors["save0.GridMover1"]["location"][0] != x * 1024
                or actors["save0.GridMover2"]["location"][1] != y * 1024):
            raise RuntimeError(f"Wrong block position at {step} in {work}")
    if samples[6906]["save0.Star38"]["state"] != "pickupstar":
        raise RuntimeError(f"Missed secret star pickup in {work}")
    for step, height in ((2250, 412), (8923, 540), (10898, 668), (12674, 796), (13738, 796)):
        player = samples[step]["save0.Harry0"]
        if player["state"] != "PlayerWalking" or abs(player["location"][2] - height * 1024) > 1024:
            raise RuntimeError(f"Failed block climb at {step} in {work}")
    return saved


def tower_route():
    # Move the first block into the gap. Climb into the corridor and
    # hit the next two switches from opposite directions.
    corridor = ("hold Up 95\nidle 26\nhold Left 43\nidle 23\nhold Up 117\nidle 155\nhold Left 45\n"
                "idle 22\naxis MouseY -5\nidle 21\nhold LeftMouse 67\nidle 328\nhold Up 239\n"
                "idle 290\nhold Up 239\nidle 138\nhold Up 114\nidle 127\nhold Right 43\nidle 29\n"
                "axis MouseY -5\nidle 21\nhold LeftMouse 69\nidle 387\n")
    steps = ("hold Up 88\nidle 123\nhold Right 42\nidle 28\nhold Up 182\nidle 248\n"
             "hold LeftMouse 69\nidle 356\nhold Up 257\nidle 293\n")
    # Take the fourth star and start the first moving platform.
    platform = ("hold Up 19\nidle 93\nhold Left 43\nidle 27\nhold Up 142\nidle 331\nhold Up 51\n"
                "idle 164\nhold Left 43\nidle 36\nhold LeftMouse 72\nidle 318\n")
    return corridor + steps + platform


def fall_resume(binary, root, files):
    # Deliberately miss the first platform. The slot page should only be
    # needed once. After the fall the game reloads the last book itself.
    script = select_first_slot() + tower_route() + "hold Right 43\nidle 22\nhold Up 64\nidle 1080\n"
    steps = [2250, 3794, 4966, 6657, 7315, 8002, 8152, 8192, 8320, 8470, 9013]
    work, text = run(binary, root, "startup", script, 9113, audio=True, size=(640, 480),
                     render_rate=60, checkpoints=steps, slot_files=files, progress_frames=6,
                     capture=(2250, 3794, 4966, 7315, 8002, 8152, 8192, 8470), timeout=1000)
    if (text.count("ChangePage Transient.FESlotPage") != 1
            or text.count("Browse: save0.usa") != 2 or text.count("LoadMap: save0.usa") != 2
            or text.count("Possessed PlayerPawn: Harry save0.Harry0") != 2
            or "Saving game... filename:" in text or "ChangePage Transient.FEStoryBookPage" in text):
        raise RuntimeError(f"Death failed to restore the selected slot in {work}")
    targets = re.findall(r"^The Target is (\S+)", text, re.M)
    if targets != [f"save0.spellTrigger{i}" for i in (8, 21, 20, 10)]:
        raise RuntimeError(f"Unexpected tower casts {targets} in {work}")
    for point in checkpoints(work, steps):
        tick = point["tick"]
        actors = {a["id"]: a for a in point["actors"]["value"]}
        player = actors["save0.Harry0"]
        restored = tick >= 8470
        if tick == 2250:
            origin = player["location"]
        if restored and (player["location"] != origin or player["state"] != "PlayerWalking"):
            raise RuntimeError(f"Player failed to respawn at the book in {work}")
        if (("save0.Star51" in actors) != (tick < 7315 or restored)
                or actors.keys() & {"save0.Star0", "save0.Star1", "save0.Star38",
                                    "save0.savepoint0", "save0.savepoint4"}):
            raise RuntimeError(f"Incorrect recovery of collectibles at {tick} in {work}")
        for name, axis, start, end, moved in (("Mover17", 0, -2944, -2688, 3794),
                                               ("Mover44", 1, -6912, -6656, 4966),
                                               ("Mover23", 0, -2352, -2688, 6657)):
            expected = start if tick < moved or restored else end
            if actors[f"save0.{name}"]["location"][axis] != expected * 1024:
                raise RuntimeError(f"Incorrect block recovery at {tick} in {work}")
        if (player["state"] == "stateDead") != (8192 <= tick <= 8320):
            raise RuntimeError(f"Unexpected fall or respawn at {tick} in {work}")


def third_book(binary, root, files):
    # Enter from the same menu slot, this time jumping onto the platform.
    # Start the approach one tick later to land closer to center. The jump,
    # end of forward movement and dismount occur at the original ticks.
    platforms = ("idle 70\nhold Right 43\nidle 23\nhold Up 75\nidle 550\nhold Up 65\nidle 179\n"
                 "hold LeftMouse 70\nidle 418\nhold Left 43\nidle 40\nhold Up 88\nidle 114\n"
                 "hold Right 43\nidle 216\nhold Up 80\nidle 140\nhold Right 43\nidle 301\n"
                 "hold Up 42\nidle 162\nhold Right 43\nidle 25\nhold LeftMouse 72\nidle 333\n"
                 "hold Right 85\nidle 24\nhold Up 78\nidle 492\nhold Up 69\nidle 109\nhold Left 43\n"
                 "idle 279\nhold Up 80\nidle 130\nhold Left 42\nidle 23\nhold LeftMouse 71\n"
                 "idle 340\nhold Right 42\nidle 554\nhold Up 80\nidle 105\nhold Right 43\nidle 274\n"
                 "hold Up 76\nidle 345\nhold Up 73\nidle 94\nhold Right 43\nidle 24\nhold Up 241\n"
                 "idle 486\n")
    jumps = [(8167, 8182), (8780, 8796), (9609, 9625), (10072, 10090),
             (11425, 11440), (11986, 12002), (12499, 12513), (13786, 13802), (14295, 14311)]
    keys = {start: {"Ctrl"} for start, _ in jumps}
    keys.update({end: set() for _, end in jumps})

    # Sample near both ends of each ride. Platforms 2 and 4
    # travel along X, with platform 2 moving toward decreasing coordinates.
    rides = [(0, 8260, 8666, 1, 1), (1, 9770, 10023, 1, 1), (2, 10290, 10622, 0, -1),
             (3, 11582, 11962, 1, 1), (4, 12075, 12315, 0, 1), (5, 13920, 14260, 1, 1)]
    airborne = (8195, 10107, 11440, 13800, 14342)
    steps = sorted({2250, 7315, 8002, *airborne, 14430, 15125, 15277, 15651,
                    *(t for _, start, end, _, _ in rides for t in (start, end))})
    work, saved, samples = from_menu(
        binary, root, files, tower_route() + platforms, steps,
        (7315, 8195, 8666, 10023, 10290, 11962, 12315, 14260, 14342, 15277), 15751,
        tuple(f"spellTrigger{i}" for i in (8, 21, 20, 10, 11, 13, 14)), (2, 4, 5, -1), keys=keys)
    for index, start, end, axis, sign in rides:
        positions = []
        for tick in (start, end):
            actors = samples[tick]
            player = actors["save0.Harry0"]
            mover = actors[f"save0.LoopMover{index}"]
            dx, dy, dz = [(a - b) / 1024 for a, b in zip(player["location"], mover["location"], strict=True)]
            if (player["state"] != "PlayerWalking" or mover["state"] != "LoopMove"
                    or max(abs(dx), abs(dy)) > 36 or abs(dz - 108) > 1):
                raise RuntimeError(f"Lost contact with platform {index} at {tick} in {work}")
            positions.append(mover["location"][axis])
        if sign * (positions[1] - positions[0]) < 145 * 1024:
            raise RuntimeError(f"Insufficient travel on platform {index} in {work}")
    for tick, actors in samples.items():
        if (("save0.Star51" in actors) != (tick < 7315)
                or ("save0.savepoint6" in actors) != (tick < 15277)):
            raise RuntimeError(f"Unexpected tower pickup at {tick} in {work}")
        if tick in airborne and actors["save0.Harry0"]["location"][2] < 1085 * 1024:
            raise RuntimeError(f"Missed platform jump at {tick} in {work}")
    player = samples[15651]["save0.Harry0"]
    if player["state"] != "PlayerWalking" or abs(player["location"][2] - 925 * 1024) > 1024:
        raise RuntimeError(f"Did not reach the third book in {work}")
    return saved


def finish_challenge(binary, root, files):
    # Stun the three gnomes, take a fifth star, and exit through the
    # double doors. The story sequence leads directly into broom school.
    route = (
        "hold Up 187\nidle 1110\nhold Up 70\nidle 2\nhold Left 55\nidle 8\naxis MouseY -12\n"
        "idle 8\nhold LeftMouse 33\nidle 223\nhold Left 75\nidle 22\nhold Up 91\nidle 174\n"
        "hold Right 30\nidle 5\naxis MouseY -13\nidle 6\nhold LeftMouse 21\nidle 78\n"
        "hold Right 11\nidle 5\nhold Up 20\nidle 9\nhold Right 64\nidle 69\nhold Up 25\nidle 15\n"
        "hold Right 22\nidle 125\naxis MouseY -12\nidle 8\nhold LeftMouse 22\nidle 499\n"
        "hold Up 8\nidle 41\nhold Left 43\nidle 19\nhold Up 210\nidle 121\nhold Right 86\n"
        "idle 22\nhold Up 130\nidle 30\nhold Left 43\nidle 20\nhold Up 279\nidle 4140\n"
    )
    steps = [2250, 2965, 3805, 3985, 4285, 4705, 4945, 5090, 5310, 5745, 5900,
             6410, 6880, 7585, 8605, 8785, 9160, 10348, 10421, 10567]
    work, saved, samples = from_menu(
        binary, root, files, route, steps,
        (2965, 3985, 4285, 4705, 4945, 5090, 5310, 5745, 6410, 6880, 7585, 8785,
         9160, 10421, 10567),
        10600, ("tut1gnome2", "tut1gnome1", "Tut1Gnome0"), (1, 0, 10, -1),
        map_metadata=b"\x09LEV_TUT2\0", progress_frames=3)
    states = {2250: "PlayerWalking", 2965: "CutIdleing", 4285: "Hit",
              6410: "CutMovingTo", 6880: "CutAnimating", 7585: "CutIdleing",
              8605: "CutMovingTo", 8785: "CutIdleing", 9160: "CutAnimating"}
    for tick, actors in samples.items():
        if tick in states:
            pawn = "save0.Harry0" if tick < 8785 else "Lev_Tut2.BroomHarry0"
            if actors[pawn]["state"] != states[tick]:
                raise RuntimeError(f"Unexpected challenge or flight state at {tick} in {work}")
        if tick >= 8785:
            if any(name.startswith("save0.") for name in actors):
                raise RuntimeError(f"Old world still active after travel at {tick} in {work}")
            referee = actors["Lev_Tut2.BroomPracticeReferee0"]["state"]
            if referee != ("GameIntro" if tick < 10348 else "GameTrial"):
                raise RuntimeError(f"Flight lesson failed to start at {tick} in {work}")
            hoop = 82 if tick < 10421 else 83 if tick == 10421 else 84
            active = [name for name, actor in actors.items() if actor["state"] == "HoopNextToHit"]
            if active != [f"Lev_Tut2.BroomHoopStage{hoop}"]:
                raise RuntimeError(f"Wrong active hoop {active} at {tick} in {work}")
            if tick >= 10348 and actors["Lev_Tut2.BroomHarry0"]["state"] != "PlayerWalking":
                raise RuntimeError(f"Broom control missing at {tick} in {work}")
            continue
        for target, start in (("tut1gnome2", 3985), ("tut1gnome1", 4705), ("Tut1Gnome0", 5090)):
            if (actors[f"save0.{target}"]["state"] == "stunned") != (tick >= start):
                raise RuntimeError(f"Unexpected stun for {target} at {tick} in {work}")
        angles = tuple(actors[f"save0.Mover{i}"]["rotation"][1] % 65536 for i in (62, 63))
        if tick == 5090:
            if not (49152 < angles[0] < 65536 and 32768 < angles[1] < 49152):
                raise RuntimeError(f"Doors did not start opening in {work}")
        elif angles != ((49152, 49152) if tick < 5090 else (0, 32768)):
            raise RuntimeError(f"Unexpected exit door angles {angles} at {tick} in {work}")
        if tick == 5745 and actors["save0.Star3"]["state"] != "pickupstar":
            raise RuntimeError(f"Missed the fifth star in {work}")
        if (("save0.Star3" in actors) != (tick < 5900)
                or actors.keys() & {"save0.Star0", "save0.Star1", "save0.Star38", "save0.Star51",
                                    "save0.savepoint0", "save0.savepoint4", "save0.savepoint6"}):
            raise RuntimeError(f"Incorrect fifth star or restored book at {tick} in {work}")
    return saved


def through_challenge(binary, root):
    files = first_travel(binary, root)
    files = first_book(binary, root, files)
    files = second_book(binary, root, files)
    fall_resume(binary, root, files)
    files = third_book(binary, root, files)
    return finish_challenge(binary, root, files)


if __name__ == "__main__":
    through_challenge(*map(Path, sys.argv[1:]))
