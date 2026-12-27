"""Follow the HP1 campaign slot below the Potions classroom."""

import sys
from pathlib import Path

from Hp1Flipendo import from_menu
from Hp1LumosExit import lumos_exit


def dungeon_save(work, stars, *, deduction=False, pawn="Harry1", points=220):
    from smoke_maps import _read_package
    from spell_interaction_audit import active_exports, overrides

    path, = (work / "Home").rglob("Save/Save0.usa")
    raw, package = _read_package(path, path.name, hp1=True)
    player_class = {"InvisibleHarry0": "hub4.invisibleharry",
                    "HarryL0": "hub5.harryl502"}.get(pawn, "harrypotter.harry")
    player, = (e for e in active_exports(raw, package, path.name)
               if e["class_path"].casefold() == player_class)
    values = overrides(raw, package, path.name, player, hp1_save=True)
    if (player["object_path"] != f"Save0.{pawn}" or values.get(("numStars", 0)) != stars
            or values.get(("numHousePointsHarry", 0)) != points
            or values.get(("numHousePointsGryffindor", 0)) != points
            or (deduction and values.get(("numLastHousePointsHarry", 0)) != -5)):
        raise RuntimeError(f"Unexpected saved dungeon counters in {work}")
    return values


def advance(binary, root, files, route, steps, limit, targets, stars, *, same_info=False):
    offset = 2124
    ticks = [offset + step for step in sorted(steps)]
    work, saved, samples = from_menu(
        binary, root, files, route, ticks, ticks, offset + limit, targets,
        (0, stars, 220, -1), same_info=same_info, pawn="Harry save0.Harry1",
        map_metadata=b"\x0dLEV3_DUNGEON\0")
    return work, saved, {tick - offset: row for tick, row in samples.items()}


def xyz(actor):
    return tuple(round(v / 1024) for v in actor["location"])


def player_at(work, step, actors, positions, states, *, pawn="Harry1"):
    player = actors[f"save0.{pawn}"]
    if ((step in positions and xyz(player) != positions[step])
            or ((step in positions or step in states)
                and player["state"] != states.get(step, "PlayerWalking"))):
        raise RuntimeError(f"Wrong dungeon player at {step} in {work}")


def trapdoor(binary, root, files):
    # Follow the stairs and let the classroom scene finish.
    classroom = ("idle 160\nhold Up 144\nidle 49\nhold Left 43\nidle 26\nhold Up 106\nidle 52\n"
                 "hold Left 43\nidle 21\nhold Up 278\nidle 56\nhold Right 43\nidle 23\n"
                 "hold Up 174\nidle 2704\n")
    # Jump over the cauldron, wait for the trapdoor and enter the book.
    pit = ("hold Up 67\npress Ctrl\nhold Up 239\nidle 337\nhold Up 121\nidle 733\nhold Up 112\n"
           "idle 461\n")
    positions = {
        126: (3830, 698, 1309), 326: (3462, 605, 1308), 544: (3461, 164, 1181),
        935: (3131, 438, 1141), 1225: (3142, 1035, 925), 1396: (2685, 1020, 925),
        1604: (2685, 1020, 924), 1916: (2658, 1021, 925), 2242: (2612, 1023, 924),
        3844: (2612, 1023, 924), 4193: (2416, 1018, 963), 4228: (2359, 1014, 1026),
        4258: (2276, 1012, 1026), 4374: (1907, 1036, 925), 4429: (1810, 1034, 924),
        4722: (1810, 1034, 924), 4827: (1632, 1029, 908), 4888: (1506, 1025, 908),
        5012: (1506, 1025, 778), 5063: (1506, 1025, 397), 5070: (1507, -5191, -2262),
        5128: (1507, -5191, -2262), 5186: (1507, -5191, -2262), 5418: (1507, -5191, -2259),
        5709: (1260, -5199, -2259), 5734: (1177, -5202, -2259), 6285: (1152, -5203, -2259),
    }
    states = {126: "CutMovingTo", 1396: "CutMovingTo", 1604: "None", 1916: "CutMovingTo",
              2242: "None", 3022: "None", 3354: "None", 4429: "CutIdleing", 4827: "CutMovingTo",
              4888: "CutAnimating", 5070: "CutAnimating", 5128: "CutIdleing", 5186: "CutAnimating"}
    teacher = {1396: "CutTalking", 1916: "CutIdle", 2242: "Emoting", 3022: "CutTalking",
               3354: "Emoting", 3844: "patrol"}
    steps = positions.keys() | states.keys() | teacher.keys()
    work, saved, samples = advance(binary, root, files, classroom + pit, steps, 6288, (), 0)
    if dungeon_save(work, 0, deduction=True).get(("bHasMoly", 0)) is not False:
        raise RuntimeError(f"Unexpected Moly before the block room in {work}")
    for step, actors in samples.items():
        player_at(work, step, actors, positions, states)
        if step in teacher and actors["save0.CutSnape0"]["state"] != teacher[step]:
            raise RuntimeError(f"Unexpected classroom sequence at {step} in {work}")
        pitch = tuple(actors[f"save0.Mover{i}"]["rotation"][0] for i in (0, 1))
        if pitch != ((0, 0) if step <= 4888 else (-15872, -16128)):
            raise RuntimeError(f"Unexpected trapdoor rotation at {step} in {work}")
        if ("save0.savepoint0" in actors) != (step < 5734):
            raise RuntimeError(f"Unexpected first dungeon book at {step} in {work}")
    return saved


def block_room(binary, root, files):
    # Push the first tall block into the near half of the pit.
    first = ("idle 39\nhold Right 42\nidle 24\nhold Up 110\nidle 57\nhold Left 43\nidle 22\n"
             "hold Up 216\nidle 154\nhold Up 52\nidle 62\nhold Left 43\nidle 32\n"
             "hold LeftMouse 65\nidle 312\nhold LeftMouse 65\nidle 363\nhold Right 43\nidle 24\n"
             "hold Up 51\nidle 47\nhold Left 43\nidle 21\nhold Up 103\nidle 58\nhold Left 43\n"
             "idle 22\nhold LeftMouse 62\nidle 288\nhold LeftMouse 66\nidle 396\n")
    # Leave the first block in the pit and push the second one over it.
    second = ("hold Right 43\nidle 24\nhold Up 103\nidle 47\nhold Left 43\nidle 21\nhold Up 51\n"
              "idle 58\nhold Left 43\nidle 22\nhold LeftMouse 62\nidle 288\nhold LeftMouse 66\n"
              "idle 334\nhold Left 43\nidle 24\nhold Up 51\nidle 47\nhold Right 43\nidle 21\n"
              "hold Up 103\nidle 58\nhold Right 43\nidle 22\nhold LeftMouse 62\nidle 288\n"
              "hold LeftMouse 66\nidle 396\nhold LeftMouse 64\nidle 488\n")
    # Cross the filled pit. Walk around the released block and push it back.
    return_trip = ("hold Up 163\nidle 48\nhold Left 43\nidle 22\nhold Up 73\nidle 48\n"
                   "hold Right 43\nidle 22\nhold Up 127\nidle 48\nhold Right 43\nidle 22\n"
                   "hold Up 74\nidle 48\nhold Right 43\nidle 25\nhold LeftMouse 64\nidle 367\n"
                   "hold Up 58\nidle 39\nhold LeftMouse 66\nidle 279\nhold Up 62\nidle 44\n"
                   "hold LeftMouse 60\nidle 249\nhold Up 62\nidle 45\nhold LeftMouse 61\nidle 399\n")
    # Climb via the short block and two ledges to the ingredient.
    mount = ("hold Up 61\npress Ctrl\nhold Up 70\nidle 184\nhold Up 25\npress Ctrl\nhold Up 78\n"
             "idle 245\nhold Up 97\nidle 543\nhold Up 92\nidle 722\n")
    # Take the lift, run up the stairs and turn into the book.
    lift = ("hold Up 109\nidle 67\nhold LeftMouse 61\nidle 411\nhold Up 289\nidle 67\n"
            "hold Left 43\nidle 38\nhold Up 114\nidle 381\n")
    positions = {
        126: (1214, -5201, -2259), 724: (544, -5526, -2340), 1645: (366, -5526, -2259),
        2935: (217, -5201, -2259), 4141: (372, -4878, -2259), 6014: (212, -5198, -2259),
        6482: (743, -5207, -2276), 7112: (1144, -5212, -2260), 7818: (952, -5212, -2276),
        8265: (763, -5212, -2276), 8630: (575, -5212, -2276), 9088: (335, -5212, -2249),
        9202: (314, -5212, -2180), 9400: (170, -5213, -2108), 9501: (154, -5212, -2068),
        9750: (94, -5208, -2023), 9943: (83, -5212, -2004), 10362: (-120, -5212, -1979),
        10372: (-153, -5212, -1979), 10506: (-201, -5212, -1979), 11310: (-542, -5212, -1988),
        11520: (-542, -5212, -1865), 11738: (-542, -5212, -1668), 11985: (-1235, -5212, -1427),
        12277: (-1444, -4969, -1427), 12302: (-1444, -4885, -1427), 12776: (-1443, -4850, -1427),
    }
    states = {724: "MountFinish", 9088: "FallingMount", 9400: "MountFinish",
              9750: "MountFinish", 11310: "playeraiming"}
    blocks = {
        15: {126: (368, -5392, -2224), 1260: (368, -5296, -2224), 1645: (368, -5200, -2224),
             2531: (464, -5200, -2224), 2935: (560, -5200, -2416), 6482: (560, -5200, -2416)},
        14: {126: (368, -5008, -2224), 3805: (368, -5104, -2224), 4141: (368, -5200, -2224),
             5012: (464, -5200, -2224), 5347: (560, -5200, -2224), 5883: (656, -5200, -2416),
             6482: (656, -5200, -2416)},
        16: {7112: (944, -5200, -2272), 7286: (752, -5200, -2272), 7818: (560, -5200, -2272),
             8265: (368, -5200, -2272), 8630: (270, -5200, -2272)},
    }
    release = {5347: (-2208, -2208), 5914: (-2133, -2190), 6014: (-2032, -2032)}
    gate = {10362: -2048, 10379: -2038, 10458: -1826, 10506: -1793}
    elevator = {11310: -2208, 11520: -2086, 11738: -1888, 11985: -1980, 12152: -2208}
    steps = (positions.keys() | release.keys() | gate.keys() | elevator.keys()
             | set().union(*blocks.values()))
    targets = (("GridMover15",) * 4 + ("GridMover14",) * 5
               + ("GridMover16",) * 4 + ("spellTrigger11",))
    route = first + second + return_trip + mount + lift
    work, saved, samples = advance(binary, root, files, route, steps, 12779, targets, 0, same_info=True)
    if dungeon_save(work, 0).get(("bHasMoly", 0)) is not True:
        raise RuntimeError(f"Missing Moly in the second dungeon book in {work}")
    for step, actors in samples.items():
        player_at(work, step, actors, positions, states)
        if (("save0.Molly0" in actors) != (step < 10372)
                or ("save0.savepoint1" in actors) != (step < 12302)
                or "save0.savepoint0" in actors):
            raise RuntimeError(f"Wrong ingredient or book lifetime at {step} in {work}")
        for i, expected in blocks.items():
            if step in expected and xyz(actors[f"save0.GridMover{i}"]) != expected[step]:
                raise RuntimeError(f"Wrong block {i} position at {step} in {work}")
        if step in release:
            heights = tuple(xyz(actors[f"save0.Mover{i}"])[2] for i in (47, 48))
            if heights != release[step]:
                raise RuntimeError(f"Wrong short block release at {step} in {work}")
        for i, expected in ((2, gate), (25, elevator)):
            if step in expected and xyz(actors[f"save0.Mover{i}"])[2] != expected[step]:
                raise RuntimeError(f"Wrong mover {i} height at {step} in {work}")
    return saved


def potions(binary, root):
    return block_room(binary, root, trapdoor(binary, root, lumos_exit(binary, root)))


if __name__ == "__main__":
    potions(*map(Path, sys.argv[1:]))
