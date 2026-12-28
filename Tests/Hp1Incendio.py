"""Follow the campaign slot through all four Incendio rounds to the first book."""

import sys
from pathlib import Path

from Hp1Flipendo import from_menu
from Hp1Greenhouse import greenhouse
from Hp1SchoolBooks import check_grades


def incendio_drag():
    # Relative mouse movement in a 640×480 viewport, positive Y up.
    # Each segment gives the horizontal and vertical travel in pixels
    # and the number of simulation steps spent covering that distance.
    stroke = [(-13, -19, 6), (-5, -22, 6), (3, -29, 8), (10, -26, 8), (-2, -10, 3),
              (-19, 14, 6), (-28, 17, 9), (-25, 22, 9), (-2, 25, 7), (7, 48, 13),
              (21, 16, 7), (45, 33, 15), (17, 21, 7), (10, 34, 10), (2, 20, 5),
              (10, -47, 13), (15, -27, 9), (31, -20, 10), (28, -20, 9), (14, -29, 9),
              (2, -23, 6), (-7, -33, 9), (-24, -31, 11), (-39, -13, 11), (-21, -13, 6),
              (-4, 20, 6), (14, 34, 10), (3, 26, 7), (-7, 18, 5), (-12, 13, 5)]
    return [(dx / (0.45 * steps), dy / (0.45 * steps))
            for dx, dy, steps in stroke for _ in range(steps)]


def lesson_book(binary, root, files):
    # Each press starts the trace. Only held steps have relative motion.
    # Start the last two traces earlier and wait out the same class exit.
    drag = incendio_drag()
    lesson = "".join(f"idle {delay}\nhold LeftMouse {len(drag) + 1}\n"
                     for delay in (1350, 1270, 1247, 1206))
    # Wait through the class exit, wilt the two bushes, hit the switch,
    # then run through the two open panels and turn into the book passage.
    # The first hit absorbs the turn, leaving the second plant in view.
    passage = ("idle 2852\nhold LeftMouse 17\nidle 110\nhold Right 9\nidle 62\nhold LeftMouse 19\n"
               "idle 158\nhold Left 5\nidle 22\naxis MouseY 5\nidle 23\nhold LeftMouse 68\nidle 110\n"
               "hold Left 35\nidle 20\nhold Up 320\nidle 6\nhold Left 40\nidle 3\nhold Up 314\n"
               "idle 420\n")
    offset = 2124
    rounds = {875: "Template", 1538: "Draw", 1988: "Judge", 3055: "Draw", 3505: "Judge",
              4552: "Draw", 5002: "Judge", 6049: "Draw", 6499: "Judge"}
    states = {126: "CutMovingTo", 8110: "CutMovingTo", 8200: "CutMovingTo",
              8310: "CutIdleing", 8530: "CutIdleing", 9010: "PlayerWalking", 9120: "playeraiming",
              9160: "playeraiming", 9190: "PlayerWalking", 9220: "Hit", 9323: "playeraiming",
              9350: "playeraiming", 9400: "Hit",
              9602: "playeraiming", 9700: "PlayerWalking", 10020: "PlayerWalking",
              10250: "Hit", 10330: "PlayerWalking", 10360: "PlayerWalking"}
    steps = sorted(rounds.keys() | states.keys())
    work, saved, samples = from_menu(
        binary, root, files, lesson + passage, [offset + t for t in steps],
        [offset + t for t in (875, 1988, 3505, 5002, 6499, 8200, 9010, 9160, 9350,
                              9700, 10020, 10330, 10360)],
        offset + 10967, ("SpikyBush7", "SpikyBush8", "spellTrigger11"), (1, 0, 145, -1),
        pawn="Harry save0.Harry3", map_metadata=b"\x0bLEV2_INC_A\0", drag=drag * 4)
    check_grades(work, ["correct"] * 4)
    original = {}
    for tick, actors in samples.items():
        step = tick - offset
        if actors["save0.Harry3"]["state"] != states.get(step, "SpellLearning"):
            raise RuntimeError(f"Unexpected player state at {tick} in {work}")
        if step in rounds and actors["save0.SpellLearnTrigger1"]["state"] != rounds[step]:
            raise RuntimeError(f"Unexpected Incendio phase at {tick} in {work}")
        if step >= 8110 and "save0.SpellLearnTrigger1" in actors:
            raise RuntimeError(f"Lesson still active at {tick} in {work}")
        if step in (8200, 8530):
            angles = tuple(actors[f"save0.Mover{i}"]["rotation"][1] % 65536 for i in (0, 44))
            if angles != ((5120, 60416) if step == 8200 else (49152, 16384)):
                raise RuntimeError(f"Classroom doors out of sequence at {tick} in {work}")
        for i, change in enumerate((9160, 9350)):
            bush = f"save0.SpikyBush{i + 7}"
            replacement = f"save0.SpikyBushNoThorns{i}"
            if step < change:
                original.setdefault(i, actors[bush]["location"])
                if replacement in actors or actors[bush]["location"] != original[i]:
                    raise RuntimeError(f"Unexpected plant before cast at {tick} in {work}")
            elif (bush in actors or actors[replacement]["state"] != "Wilted"
                  or actors[replacement]["location"] != original[i]):
                raise RuntimeError(f"Cast failed to wilt plant {i} at {tick} in {work}")
        angles = tuple(actors[f"save0.Mover{i}"]["rotation"][1] % 65536 for i in (29, 30, 32))
        if angles != ((49152, 0, 0) if step < 9700 else (16384, 16384, 49152)):
            raise RuntimeError(f"Unexpected switch or door rotation at {tick} in {work}")
        if ("save0.savepoint3" in actors) != (step < 10360):
            raise RuntimeError(f"Unexpected first book lifetime at {tick} in {work}")
    return saved


def incendio(binary, root):
    return lesson_book(binary, root, greenhouse(binary, root))


if __name__ == "__main__":
    incendio(*map(Path, sys.argv[1:]))
