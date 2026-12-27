"""Carry the original campaign slot from the hedge garden into the greenhouse."""

import sys
from pathlib import Path

from Hp1Flipendo import from_menu
from Hp1Grounds import grounds


def through_garden(binary, root, files):
    # Walk around the hedges, set the block down once, then lift it onto
    # the pressure plate. The first placement must leave the gate shut.
    approach = ("idle 78\nhold Down 187\nidle 24\nhold Right 43\nidle 23\nhold Up 98\nidle 24\n"
                "hold Right 43\nidle 24\nhold Up 114\nidle 24\nhold Left 43\nidle 26\nhold Up 133\n"
                "idle 22\nhold Left 43\nidle 25\nhold Up 466\nidle 34\nhold Right 43\nidle 21\n"
                "hold Up 149\nidle 18\nhold Right 42\nidle 22\nhold Up 484\nidle 21\nhold Left 43\n"
                "idle 19\nhold Up 84\nidle 19\nhold Left 42\nidle 26\nhold Up 187\nidle 23\n"
                "hold Right 40\nidle 26\nhold Up 42\nidle 21\n")
    lifts = ("axis MouseY -7\nidle 23\nhold LeftMouse 205\nidle 204\nhold Left 10\nidle 18\n"
             "hold Up 114\nidle 35\npress LeftMouse\nidle 140\nhold Up 42\nidle 27\naxis MouseY -10\n"
             "idle 20\nhold LeftMouse 221\nidle 211\nhold Left 6\nidle 25\nhold Up 154\nidle 51\n"
             "press LeftMouse\nidle 888\n")
    # Pass the plants and go through the opened gate. The conversation
    # turns the player before control returns at the last archway.
    crossing = ("hold Left 78\nidle 24\nhold Up 79\nidle 24\nhold Left 43\nidle 21\nhold Up 169\n"
                "idle 24\nhold Left 43\nidle 27\nhold Up 122\nidle 6\nhold Left 42\nidle 6\nhold Up 95\n"
                "idle 21\nhold Right 41\nidle 23\nhold Up 257\nidle 23\nhold Left 41\nidle 22\n"
                "hold Up 49\nidle 25\nhold Right 42\nidle 21\nhold Up 98\nidle 24\nhold Right 43\n"
                "idle 25\nhold Up 46\nidle 22\nhold Left 43\nidle 21\nhold Up 159\nidle 1350\n")
    exit_path = ("hold Right 59\nidle 25\nhold Up 87\nidle 26\nhold Left 43\nidle 20\nhold Up 237\n"
                 "idle 1110\n")
    offset = 2124
    states = {126: "PlayerWalking", 3120: "playeraiming", 3450: "wingspell",
              3740: "PlayerWalking", 3930: "playeraiming", 4430: "wingspell",
              4570: "wingspell", 4750: "CutIdleing", 4980: "CutIdleing",
              5080: "CutIdleing", 5240: "PlayerWalking", 6148: "PlayerWalking",
              6450: "PlayerWalking", 6580: "PlayerWalking", 7250: "CutMovingTo",
              7310: "CutIdleing", 7930: "CutIdleing", 8120: "PlayerWalking", 8950: "PlayerWalking"}
    arrival = {9150: ("CutMovingTo", "NormalTrigger"), 9450: ("None", "NormalTrigger"),
               9850: ("SpellLearning", "Template"), 10100: ("SpellLearning", "Template")}
    heights = {3450: 120650, 3740: 25088, 4430: 121344, 4570: 121344}
    steps = sorted(states.keys() | arrival.keys())
    targets = ["WingardiumBlock0", *([None] * 19), "WingardiumBlock0", *([None] * 22)]
    work, saved, samples = from_menu(
        binary, root, files, approach + lifts + crossing + exit_path, [offset + t for t in steps],
        [offset + t for t in (126, 3450, 3740, 4430, 4750, 5080, 6450, 7310, 7930, 8950, 9150, 10100)],
        offset + 10200, targets, (3, 0, 95, -1), map_metadata=b"\x0bLEV2_INC_A\0", progress_frames=6)
    for tick, actors in samples.items():
        step = tick - offset
        if step in arrival:
            if (any(name.startswith("save0.") for name in actors)
                    or (actors["Lev2_Inc_A.Harry3"]["state"],
                        actors["Lev2_Inc_A.SpellLearnTrigger1"]["state"]) != arrival[step]):
                raise RuntimeError(f"Missing greenhouse lesson handoff at {tick} in {work}")
            continue
        if actors["save0.Harry0"]["state"] != states[step]:
            raise RuntimeError(f"Unexpected garden movement at {tick} in {work}")
        block = actors["save0.WingardiumBlock0"]["location"]
        if step in heights and block[2] != heights[step]:
            raise RuntimeError(f"Unexpected block height at {tick} in {work}")
        if step >= 4750 and tuple(block) != (-1310504, 5701161, 49664):
            raise RuntimeError(f"Block left the plate at {tick} in {work}")
        if actors["save0.Mover11"]["location"][2] != 1024 * (16 if step < 4750 else 4):
            raise RuntimeError(f"Pressure plate mismatch at {tick} in {work}")
        yaw = 0 if step <= 4750 else 15889 if step == 4980 else 18432
        if actors["save0.Mover9"]["rotation"][1] % 65536 != yaw:
            raise RuntimeError(f"Unexpected garden gate rotation at {tick} in {work}")
        if ((step == 7930 and actors["save0.Tut1Fred0"]["state"] != "CutAnimating")
                or (step == 8120 and actors["save0.Tut1George0"]["state"] != "CutTalking")):
            raise RuntimeError(f"Missing conversation at {tick} in {work}")
    return saved


def greenhouse(binary, root):
    return through_garden(binary, root, grounds(binary, root))


if __name__ == "__main__":
    greenhouse(*map(Path, sys.argv[1:]))
