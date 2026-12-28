"""Continue the HP1 campaign from the chase to the forest via slot 0."""

import sys
from pathlib import Path

from Hp1Chase import chase
from Hp1Flipendo import from_menu


def leave_grounds(binary, root, files):
    # Wait for the conversation to finish and follow the path to the gate.
    route = ("idle 4320\nhold Left 16\nidle 23\nhold Up 437\nidle 34\nhold Left 27\nidle 26\n"
             "hold Up 255\nidle 1053\n")
    offset = 2124
    scene = {
        126: ("CutIdleing", "CutMovingTo", "patrol"),
        190: ("CutMovingTo", "CutMovingTo", "patrol"),
        626: ("None", "CutTalking", "patrol"),
        934: ("CutAnimating", "CutAnimating", "patrol"),
        1299: ("None", "CutMovingTo", "patrol"),
        1450: ("None", "CutTalking", "patrol"),
        1875: ("None", "CutMovingTo", "patrol"),
        2231: ("None", "CutIdle", "CutIdle"),
        2430: ("None", "CutIdle", "Emoting"),
        3251: ("None", "CutIdle", "CutTalking"),
        4096: ("None", "CutIdle", "CutMovingTo"),
        4351: ("PlayerWalking", "CutIdle", "CutIdle"),
        5260: ("CutMovingTo", "CutIdle", "CutIdle"),
    }
    gate = {4351: (-125, 198), 4914: (-1286, 311), 5022: (-1556, 337),
            5172: (-1683, 579), 5220: (-1758, 721), 5260: (-1757, 840)}
    arrival = {5300: 36, 5390: 92, 6385: 92}
    ticks = [offset + step for step in sorted(scene.keys() | gate.keys() | arrival.keys())]
    work, saved, samples = from_menu(
        binary, root, files, route, ticks, ticks, offset + 6478, (), (0, 0, 155, -1),
        progress_frames=6, map_metadata=b"\x0bLEV2_FIRE2\0")
    for tick, actors in samples.items():
        step = tick - offset
        if step in scene:
            names = ("Harry0", "H2Neville0", "Tut1McGonagall0")
            states = tuple(actors[f"save0.{name}"]["state"] for name in names)
            if states != scene[step]:
                raise RuntimeError(f"Unexpected conversation {states} at {tick} in {work}")
        if step in gate:
            xy = tuple(round(x / 1024) for x in actors["save0.Harry0"]["location"][:2])
            if xy != gate[step]:
                raise RuntimeError(f"Unexpected gate approach {xy} at {tick} in {work}")
        if step in arrival:
            player = actors["Lev2_Fire2.Harry0"]
            log = actors["Lev2_Fire2.rolllog1"]
            if (any(key.startswith("save0.") for key in actors)
                    or player["state"] != "PlayerWalking"
                    or tuple(round(x / 1024) for x in player["location"]) != (-344, 1319, 44)
                    or log["state"] != "waitforspell"
                    or round(log["location"][2] / 1024) != arrival[step]):
                raise RuntimeError(f"Unexpected forest arrival at {tick} in {work}")
    return saved


def climb_logs(binary, root, files):
    # Through the hollow log, push the second log, then turn to
    # cast twice at the crab and use the stump next to it.
    stream = ("idle 55\nhold Up 142\nidle 20\nhold Right 12\nidle 18\nhold Up 111\nidle 30\n"
              "hold Left 19\nidle 24\nhold Up 662\nidle 34\naxis MouseY -5\nidle 20\nhold LeftMouse 65\n"
              "idle 262\nhold Up 120\nidle 23\nhold Left 43\nidle 20\nhold Up 104\nidle 59\n"
              "hold Right 17\nidle 18\nhold Up 219\nidle 24\nhold Left 25\nidle 20\nhold Up 93\n"
              "idle 24\nhold Left 36\nidle 18\naxis MouseY -4\nidle 17\nhold LeftMouse 63\nidle 118\n"
              "hold LeftMouse 60\nidle 122\nhold Up 131\nidle 25\nhold Right 42\nidle 21\nhold Up 151\n"
              "idle 155\n")
    # Climb the stumps and jump between the tops to the upper path.
    climb = ("hold Right 22\nidle 26\nhold Up 117\nidle 139\nhold Right 42\nidle 23\nhold Up 79\n"
             "idle 38\npress Ctrl\nhold Up 90\nidle 29\nhold Left 42\nidle 26\nhold Up 119\nidle 175\n"
             "hold Up 56\nidle 24\nhold Right 71\nidle 25\nhold Up 152\nidle 145\nhold Right 9\n"
             "idle 21\nhold Up 21\npress Ctrl\nhold Up 83\nidle 235\nhold Left 13\nidle 26\nhold Up 27\n"
             "press Ctrl\nhold Up 99\nidle 165\nhold Left 29\nidle 21\nhold Up 159\nidle 1091\n")
    # Jump over the first two trails while running. Recover from the
    # next hit, then turn back towards the book.
    crossing = ("hold Right 24\nidle 18\naxis MouseX 2\nidle 1\nhold Up 317\nidle 12\n"
                "axis MouseX -6.2\nidle 38\nhold Up 119\nidle 523\n")
    offset = 2124
    keys = {offset + 7003: {"Ctrl"}, offset + 7021: set(),
            offset + 7076: {"Ctrl"}, offset + 7094: set()}
    log = {190: ("waitforspell", -1126), 1456: ("patrol", -1241),
           1520: ("patrol", -1445), 1595: ("justwaitforever", -1478)}
    crab = {190: "patrol", 2466: "attackHarry", 2487: "throwing",
            2667: "stateHitBySpell", 2868: "DoFlip", 3248: "PatrolForHarry"}
    mounts = {657, 3248, 4045, 4287, 4733, 5040, 5448, 5710}
    ledges = {190: 44, 729: 117, 860: 117, 1100: 117, 1242: 44, 3404: 141, 4108: 205,
              4350: 301, 4872: 397, 5200: 365, 5580: 461, 5880: 556, 7040: 611, 7100: 613}
    movement = {1390: "playeraiming", 2569: "playeraiming", 2758: "playeraiming",
                3988: "FallingMount", 4170: "Mounting", 4684: "Mounting", 5407: "Mounting"}
    for step in mounts:
        movement[step] = "MountFinish"
    for step in ledges:
        movement[step] = "PlayerWalking"
    movement.update({7155: "PlayerWalking", 7175: "Hit", 7240: "PlayerWalking"})
    crossing_ticks = {7040, 7155, 7175, 7240, 7360, 7400, 7430, 7445, 7457, 7471,
                      7492, 7565, 7900}
    ticks = [offset + step for step in sorted(log.keys() | crab.keys() | movement.keys() | crossing_ticks)]
    # Include untargeted attacks in the checks on spell order.
    targets = ("rolllog1", None, "FireCrab0", "FireCrab0") + (None,) * 10
    work, saved, samples = from_menu(
        binary, root, files, stream + climb + crossing, ticks, ticks, offset + 8066,
        targets, (0, 0, 155, -1), same_info=True, map_metadata=b"\x0bLEV2_FIRE2\0",
        keys=keys, confirm_delay=149)
    for tick, actors in samples.items():
        step = tick - offset
        player = actors["save0.Harry0"]
        if step in movement and player["state"] != movement[step]:
            raise RuntimeError(f"Unexpected movement at {tick} in {work}")
        if step in ledges and round(player["location"][2] / 1024) != ledges[step]:
            raise RuntimeError(f"Unexpected ledge height at {tick} in {work}")
        if step in log:
            roller = actors["save0.rolllog1"]
            if (roller["state"], round(roller["location"][1] / 1024)) != log[step]:
                raise RuntimeError(f"Unexpected log motion at {tick} in {work}")
        if step in crab and actors["save0.FireCrab0"]["state"] != crab[step]:
            raise RuntimeError(f"Unexpected crab response at {tick} in {work}")
        if step in crossing_ticks:
            if (("save0.savepoint0" in actors) != (step < 7457)
                    or "save0.savepoint1" not in actors):
                raise RuntimeError(f"Unexpected forest book at {tick} in {work}")
            if step == 7900 and tuple(round(x / 1024) for x in player["location"]) != (267, -2559, 557):
                raise RuntimeError(f"Unexpected position beyond the book at {tick} in {work}")
    check_trails(work)
    return saved


def check_trails(work):
    # Each snail leaves a short, live trail. A level rooting its deletion
    # queue used to export thousands of expired segments at this book.
    from smoke_maps import _read_package
    from spell_interaction_audit import active_exports

    slot, = (work / "Home").rglob("Save/Save0.usa")
    raw, package = _read_package(slot, slot.name, hp1=True)

    def trails(exports):
        return sorted(e["object_path"] for e in exports if e["class_path"] == "Hog2.SnailTrailColObj")

    active = trails(active_exports(raw, package, slot.name))
    exported = trails(package["exports"])
    if len(active) != 50 or active != exported:
        raise RuntimeError(f"Trail actors in {work}: {len(active)} active, {len(exported)} saved")


def forest(binary, root):
    return climb_logs(binary, root, leave_grounds(binary, root, chase(binary, root)))


if __name__ == "__main__":
    forest(*map(Path, sys.argv[1:]))
