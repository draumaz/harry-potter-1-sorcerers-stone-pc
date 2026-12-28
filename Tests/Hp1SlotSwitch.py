"""Save two different moments of one broom lesson and load them in reverse order."""

import json
import math
import os
from pathlib import Path
import re
import struct
import sys

from Hp1Menu import check_world_save, run


def samples(work, ticks, levels):
    points = json.loads((work / "flight.json").read_bytes())["checkpoints"]
    if [point["tick"] for point in points] != ticks:
        raise RuntimeError(f"Incorrect slot samples in {work}")
    result = []
    for point, level in zip(points, levels, strict=True):
        actors = point["actors"]["value"]
        row = {a["id"].removeprefix(level + "."): a for a in actors}
        if len(row) != len(actors) or len(row) != 516 or "BroomHarry0" not in row:
            raise RuntimeError(f"Incorrect actor set for {level} in {work}")
        result.append(row)
    return result


def read_pawn(path, expected):
    """Compare the serialized pawn with the state immediately before saving."""
    from smoke_maps import _read_package
    from spell_interaction_audit import active_exports, overrides

    data, package = _read_package(path, path.name, hp1=True)
    player, = (e for e in active_exports(data, package, path.name)
               if e["class_path"] == "HarryPotter.BroomHarry")
    values = overrides(data, package, path.name, player, hp1_save=True)
    if (player["object_path"] != f"{path.stem}.BroomHarry0"
            or values["Rotation", 0] != expected["rotation"]):
        raise RuntimeError(f"Incorrect saved pawn or rotation in {path}")
    for name in ("Location", "Velocity"):
        # The fidelity reporter rounds halfway values away from zero.
        actual = [int(v * 1024 + math.copysign(.5, v)) for v in values[name, 0]]
        if actual != expected[name.lower()]:
            raise RuntimeError(f"Incorrect saved {name} in {path}")
    return list(struct.unpack("<III", struct.pack("<fff", *values["Velocity", 0])))


def switch(binary, root):
    # During the introduction the script holds Harry still. Load the
    # first slot and fly from there before saving into a different slot.
    os.environ["HP1_POSSESSION_TRACE"] = "1"
    # The first load uses one simulation step before replay input resumes.
    ticks = [60, 126]
    first, text = run(
        binary, root, "Lev_Tut2",
        "tick 0.05\nidle 20\nhold A 35\nidle 4\npress F5\nidle 32\npress F9\nidle 29\n"
        "press F6\nidle 36\n",
        155, audio=True, checkpoints=ticks, progress_frames=7,
        bindings=("F5=SAVEGAME 1", "F9=LOADGAME 1", "F6=SAVEGAME 5"))
    if (re.findall(r"^Saving game\.\.\. filename: .*Save(\d+)\.usa$", text, re.M) != ["1", "5"]
            or re.findall(r"^Loading game slot (\d+)$", text, re.M) != ["1"]):
        raise RuntimeError(f"Incorrect slot writes in {first}")
    early, late = samples(first, ticks, ["Lev_Tut2", "Save1"])
    if (early["BroomHarry0"]["location"] == late["BroomHarry0"]["location"]
            or early["BroomHarry0"]["state"] != "CutIdleing"
            or late["BroomHarry0"]["state"] != "PlayerWalking"):
        raise RuntimeError(f"Expected distinct saved positions in {first}")
    files, velocities = {}, {}
    for slot, row in ((1, early), (5, late)):
        path = check_world_save(first, slot)
        velocities[slot] = read_pawn(path, row["BroomHarry0"])
        files[path.name] = path.read_bytes()
    if not any(velocities[5]) or any(velocities[1]):
        raise RuntimeError(f"Expected stationary and moving saves in {first}")

    ticks = [41, 75, 76, 105]
    second, text = run(
        binary, root, "Lev_Tut2",
        "tick 0.05\nidle 40\npress F9\nidle 32\npress F8\nidle 40\n",
        110, audio=True, checkpoints=ticks, progress_frames=9,
        bindings=("F9=LOADGAME 5", "F8=LOADGAME 1"), slot_files=files)
    if (re.findall(r"^Loading game slot (\d+)$", text, re.M) != ["5", "1"]
            or re.findall(r"^Possessed PlayerPawn: BroomHarry Save(\d+)\.BroomHarry0$", text, re.M)
            != ["5", "1"] or "Saving game... filename:" in text):
        raise RuntimeError(f"Incorrect slot selection or possession in {second}")
    five, moved, one, resumed = samples(second, ticks, ["Save5", "Save5", "Save1", "Save1"])
    if five["BroomHarry0"]["location"] == moved["BroomHarry0"]["location"]:
        raise RuntimeError(f"Player did not fly from slot 5 in {second}")
    transitions = re.findall(r"^<HP1_POSSESS> login_before=(-?\d+) login_after=(-?\d+)$", text, re.M)
    rolls = [row["BroomHarry0"]["rotation"][2] for row in (late, early)]
    if rolls[0] == rolls[1] or transitions != [("0", "0"), *((str(r), "0") for r in rolls)]:
        raise RuntimeError(f"Wrong pre-login restoration in {second}: {transitions}")
    # Login preserves velocity. Possess calls StartWalk and clears it.
    # Check all three components by their stored float bits before and
    # after Login, then check the state after possession and PostLogin.
    observed = re.findall(r"^<HP1_LOGIN_VELOCITY> (.*)$", text, re.M)
    expected_trace = []
    for velocity in ([0, 0, 0], velocities[5], velocities[1]):
        expected_trace.extend((f"before={velocity} after={velocity}",
                               "possessed=[0, 0, 0]", "post_login=[0, 0, 0]"))
    if observed != expected_trace:
        raise RuntimeError(f"Wrong velocity at login or possession in {second}: {observed}")
    for slot, before, after in ((5, late, five), (1, early, one)):
        if before.keys() != after.keys():
            raise RuntimeError(f"Wrong actors in slot {slot} in {second}")
        for name, saved in before.items():
            for field in ("class", "location", "rotation", "velocity", "state"):
                expected = saved[field]
                if name == "BroomHarry0":
                    if field == "state":
                        expected = "PlayerWalking"
                    elif field == "rotation":
                        expected = [*expected[:2], 0]
                    elif field == "velocity":
                        expected = [0, 0, 0]
                if after[name][field] != expected:
                    raise RuntimeError(f"Slot {slot} changed {name}.{field} in {second}")
    if one["BroomHarry0"]["location"] == resumed["BroomHarry0"]["location"]:
        raise RuntimeError(f"Player did not resume after switching in {second}")


if __name__ == "__main__":
    switch(*map(Path, sys.argv[1:]))
