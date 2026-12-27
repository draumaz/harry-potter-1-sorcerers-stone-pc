"""Carry the campaign slot from flight through both Lev_Tut3 classes."""

import math
import re
import sys
from pathlib import Path

from Hp1BroomSchool import broom_school
from Hp1Campaign import gate_crossing, lock_drag, savepoint_route, wingardium_route
from Hp1Flipendo import from_menu, through_challenge


def check_grades(work, grades):
    log = (work / "menu.log").read_text(errors="replace")
    verdicts = re.findall(r"^Playing sound spell_trace_(incorrect|correct)\s*$", log, re.M)
    if verdicts != grades:
        raise RuntimeError(f"Unexpected lesson verdicts {verdicts} in {work}")


def locks(binary, root, files):
    # Reuse the physical lock and mirror inputs after the occupied-slot click.
    drag = lock_drag()
    actions = savepoint_route(drag).split("\n", 1)[1]
    offset = 2315
    points = [360, 1800, 2160, 6170, 6370, 6840, 8110, 8380, 8750, 8900, 9140,
              9470, 9600, 9930, 10100, 10250, 10400, 10550]
    work, saved, samples = from_menu(
        binary, root, files, actions, [2250, 2305, *(offset + t for t in points)],
        [offset + t for t in (1800, 6170, 6370, 8380, 8750, 9140, 9470, 10100, 10250)],
        offset + 10600, ("spellTrigger4", "spellTrigger8", "spellTrigger9", "spellTrigger10"),
        (1, 0, 35, -1), map_metadata=b"\x09LEV_TUT3\0", pawn="Harry save0.Harry1", drag=drag)
    check_grades(work, ["correct", "incorrect"])
    doors = {6370: (0, 1, 16384, 49152), 8380: (6, 7, 0, 0), 8750: (6, 7, 49152, 16384),
             9140: (11, 14, 49152, 16384), 9470: (11, 14, 32768, 32768)}
    for tick, actors in samples.items():
        step = tick - offset
        if step in (1800, 2160) and (actors["save0.Harry1"]["state"] != "SpellLearning"
                                     or actors["save0.SpellLearnTrigger0"]["state"] != "Draw"):
            raise RuntimeError(f"Missing lock lesson at {tick} in {work}")
        if step in (6170, 8380, 9140):
            shots = [a for a in actors.values() if a["class"] == "HPBase.spellAloho"]
            if len(shots) != 1 or shots[0]["state"] != "Flying" or not any(shots[0]["velocity"]):
                raise RuntimeError(f"Missing unlock spell at {tick} in {work}")
        for name, consumed in (("PadLock0", 6370), ("PadLock2", 8750), ("PadLock1", 9470),
                               ("savepoint7", 10250)):
            if (f"save0.{name}" in actors) != (step < consumed):
                raise RuntimeError(f"Wrong {name} lifetime at {tick} in {work}")
        if step in doors:
            a, b, first, second = doors[step]
            if tuple(actors[f"save0.Mover{i}"]["rotation"][1] % 65536
                     for i in (a, b)) != (first, second):
                raise RuntimeError(f"Wrong door angles at {tick} in {work}")
    return saved


def levitation(binary, root, files):
    # The campaign has a different inventory and encounter timing from
    # the direct map. Let the gnome finish before turning for the book.
    actions, drag = wingardium_route()
    route = "hold Up 136\n" + actions + gate_crossing(431)
    offset = 2124
    lesson = {920: "Template", 1220: "Template", 3465: "Draw", 5074: "Draw", 7400: "Judge"}
    points = [400, *lesson, 9540, 10760, 11560, 12425, 12600, 12650, 12700, 12750, 12800,
              12900, 12950, 13000, 13040, 13200, 13350, 13420, 13724]
    # Holding the spell continues to report empty targeting samples.
    targets = ["WingardiumBlock3", *([None] * 13), "spellTrigger12"]
    work, saved, samples = from_menu(
        binary, root, files, route, [2250, 2305, *(offset + t for t in points)],
        [offset + t for t in (920, 3465, 5074, 7400, 10760, 12650, 12800, 12900,
                              13350, 13420, 13724)],
        offset + 13725, targets, (0, 1, 85, -1), map_metadata=b"\x09LEV_TUT3\0",
        pawn="Harry save0.Harry1", drag=drag,
        keys={offset + 13119: {"Ctrl"}, offset + 13133: set()})
    check_grades(work, ["correct"] * 4)
    for tick, actors in samples.items():
        step = tick - offset
        player = actors["save0.Harry1"]["state"]
        if "save0.savepoint7" in actors or "save0.PadLock0" in actors:
            raise RuntimeError(f"Returned to pre-lesson world at {tick} in {work}")
        if step in lesson and (player != "SpellLearning"
                               or actors["save0.SpellLearnTrigger1"]["state"] != lesson[step]):
            raise RuntimeError(f"Incorrect lesson phase at {tick} in {work}")
        if step >= 10760:
            block = actors["save0.WingardiumBlock3"]["location"]
            pad = actors["save0.Mover12"]["location"]
            if (pad[2] != 696 * 1024 or math.dist(block[:2], pad[:2]) > 3 * 1024
                    or abs(block[2] - pad[2] - 50 * 1024) > 1024
                    or actors["save0.Mover23"]["rotation"][1] % 65536 != 53248):
                raise RuntimeError(f"Unsolved pedestal at {tick} in {work}")
        gate = actors["save0.Mover31"]["location"][2]
        angle = actors["save0.Mover42"]["rotation"][1] % 65536
        if ((step <= 12650 and (angle != 16384 or gate != 800 * 1024))
                or (step == 12650 and (player != "playeraiming" or "save0.spellFlip0" not in actors))
                or (step == 12800 and (player != "CutIdleing" or not 800 * 1024 < gate < 984 * 1024))
                or (step >= 12900 and (angle != 49152 or gate != 984 * 1024))):
            raise RuntimeError(f"Unexpected switch or gate at {tick} in {work}")
        if (("save0.Star1" in actors) != (step < 13350)
                or ("save0.savepoint8" in actors) != (step < 13420)):
            raise RuntimeError(f"Incorrect star or book lifetime at {tick} in {work}")
        if step == 13724 and player != "PlayerWalking":
            raise RuntimeError(f"Control did not return at the second book in {work}")
    return saved


def school_books(binary, root):
    arrival = broom_school(binary, root, through_challenge(binary, root))
    return levitation(binary, root, locks(binary, root, arrival))


if __name__ == "__main__":
    school_books(*map(Path, sys.argv[1:]))
