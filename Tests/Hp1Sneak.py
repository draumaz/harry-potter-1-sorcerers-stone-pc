"""Test capture, reload and the first save book in the HP1 cloak patrol."""

import sys
from pathlib import Path

from Hp1Bark import check_ingredients
from Hp1Campaign import checkpoints, select_first_slot
from Hp1Flipendo import from_menu
from Hp1Menu import run
from Hp1Potions import player_at, xyz
from Hp1SecondMatch import second_match


def cloak_save(work):
    check_ingredients(work, 3, mucus=True, dittany=True, pawn="InvisibleHarry0", points=217)


def caught(binary, root, files):
    # Cross directly in front of the first patrol. The level should restart
    # from the campaign slot, replay the opening and return control.
    route = ("idle 1070\nhold Up 140\nidle 35\nhold Left 43\nidle 26\nhold Up 209\nidle 145\n"
             "hold LeftMouse 64\nidle 368\nidle 575\n")
    offset = 2124
    positions = {126: (-513, 129, -84), 1174: (-204, 131, -84), 1373: (27, 135, -84),
                 1411: (27, 135, -84), 1728: (-513, 129, -84), 1756: (-513, 129, -84),
                 1769: (-513, 129, -84), 2385: (-229, 131, -84), 2959: (-204, 131, -84)}
    states = {126: "CutIdleing", 1373: "harryfrozen", 1411: "harryfrozen", 1728: "CutIdleing",
              1756: "CutIdleing", 1769: "CutIdleing", 1900: "CutAnimating", 2385: "CutMovingTo",
              2594: "CutAnimating"}
    guards = {126: ("Dormant", -162), 1174: ("patrol", -55), 1373: ("Caught", 84),
              1411: ("Caught", 84), 1728: ("Dormant", -162), 1756: ("Dormant", -162),
              2385: ("CutMovingTo", -91), 2594: ("CutAnimating", -73), 2959: ("patrol", 119)}
    ticks = [offset + step for step in sorted(positions.keys() | states.keys())]
    script = select_first_slot() + route + "idle 180\n"
    work, text = run(binary, root, "startup", script, offset + 2962, audio=True, size=(640, 480),
                     render_rate=60, checkpoints=ticks, capture=ticks, slot_files=files,
                     progress_frames=6, timeout=1000)
    if (text.count("ChangePage Transient.FESlotPage") != 1
            or text.count("Browse: save0.usa") != 2 or text.count("LoadMap: save0.usa") != 2
            or text.count("Possessed PlayerPawn: InvisibleHarry save0.InvisibleHarry0") != 2
            or "Saving game... filename:" in text or "ChangePage Transient.FEStoryBookPage" in text
            or "The Target is " in text):
        raise RuntimeError(f"Unexpected capture reload in {work}")
    cloak_save(work)
    for point in checkpoints(work, ticks):
        step = point["tick"] - offset
        actors = {a["id"]: a for a in point["actors"]["value"]}
        player_at(work, step, actors, positions, states, pawn="InvisibleHarry0")
        guard = actors["save0.SneakFilch0"]
        if step in guards and (guard["state"], xyz(guard)[0]) != guards[step]:
            raise RuntimeError(f"Wrong capture patrol at {step} in {work}")
        if "save0.savepoint0" not in actors or actors["save0.Mover8"]["rotation"][1] % 65536 != 16384:
            raise RuntimeError(f"Unexpected gate or book after capture at {step} in {work}")
    return files


def first_book(binary, root, files):
    # Let the guard round the corner before crossing. Cast from the side
    # aisle and go through the gate while the guard investigates.
    route = ("idle 1525\nhold Up 146\nidle 35\nhold Left 43\nidle 24\nhold Up 200\nidle 52\n"
             "hold Left 13\nidle 25\nhold LeftMouse 61\nidle 55\nhold Up 149\nidle 39\n"
             "hold Left 30\nidle 22\nhold Up 46\nidle 275\n")
    offset = 2124
    positions = {126: (-513, 129, -84), 1715: (-204, 131, -84), 1862: (239, 135, -84),
                 2022: (264, -9, -84), 2265: (264, -514, -84), 2426: (206, -626, -84),
                 2563: (44, -938, -84), 2647: (-13, -938, -84), 2652: (-30, -938, -84),
                 3013: (-91, -937, -84)}
    states = {126: "CutIdleing", 2265: "playeraiming"}
    guards = {1715: ("patrol", 189), 1862: ("patrol", 177), 2265: ("patrol", -49),
              2426: ("RuningToStation", -49), 2563: ("lookaround", 128), 3013: ("patrol", 226)}
    ticks = [offset + step for step in sorted(positions)]
    work, saved, samples = from_menu(
        binary, root, files, route, ticks, ticks, offset + 3031, ("spellTrigger6",), (64, 3, 217, -1),
        pawn="InvisibleHarry save0.InvisibleHarry0", map_metadata=b"\x0bLEV4_SNEAK\0", same_info=True)
    cloak_save(work)
    for tick, actors in samples.items():
        step = tick - offset
        player_at(work, step, actors, positions, states, pawn="InvisibleHarry0")
        guard = actors["save0.SneakFilch0"]
        if step in guards and (guard["state"], xyz(guard)[0]) != guards[step]:
            raise RuntimeError(f"Wrong first patrol at {step} in {work}")
        yaw = 16384 if step < 2426 else 15496 if step == 2426 else 50176
        if (actors["save0.Mover8"]["rotation"][1] % 65536 != yaw
                or ("save0.savepoint0" in actors) != (step < 2652)):
            raise RuntimeError(f"Wrong gate or book at {step} in {work}")
    return saved


def sneak(binary, root):
    return first_book(binary, root, caught(binary, root, second_match(binary, root)))


if __name__ == "__main__":
    from Hp1Resume import save_checkpoint

    binary, root = map(Path, sys.argv[1:])
    save_checkpoint(binary, root, "sneak", sneak(binary, root))
