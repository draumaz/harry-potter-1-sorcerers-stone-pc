"""Continue the HP1 campaign slot through the final Fire Seeds book and cavern."""

import sys
from pathlib import Path

from Hp1Flipendo import from_menu
from Hp1FireSeeds import advance, check_pickups, fire_seeds


def fifth_book(binary, root, files):
    # Take the left path around the first tentacles and reach the plant.
    plants = ("idle 46\nhold Right 25\nidle 21\nhold Up 151\nidle 32\nhold Right 18\nidle 24\n"
              "hold Up 279\nidle 31\nhold Left 54\nidle 23\nhold Up 64\nidle 35\nhold Right 36\n"
              "idle 20\nhold Up 151\nidle 49\nhold Left 42\nidle 25\nhold Up 301\nidle 33\n"
              "hold LeftMouse 64\nidle 465\n")
    harvest = ("idle 44\nhold Left 6\nidle 21\nhold Up 132\nidle 36\nhold Right 43\nidle 21\n"
               "hold Up 55\nidle 41\nhold Left 28\nidle 23\nhold Up 50\nidle 111\n")
    passage = ("idle 42\nhold Right 6\nidle 26\nhold Up 89\nidle 35\nhold Left 15\nidle 23\n"
               "hold Up 472\nidle 115\nidle 41\nhold Up 183\nidle 28\nhold Right 42\nidle 22\n"
               "hold Up 79\nidle 285\n")
    positions = {
        686: (5822, -2724, 53), 790: (5775, -2400, 53), 1100: (5967, -2231, 53),
        1205: (5973, -1881, 53), 1648: (6958, -1835, 53), 2155: (6959, -1835, 53),
        2423: (7371, -1923, 53), 2601: (7368, -1784, 53), 2995: (7633, -1607, 52),
        3238: (8227, -1601, 52), 3352: (8400, -1599, 53), 3518: (8702, -1595, 53),
        3892: (9321, -1589, 53), 4001: (9324, -1472, 53), 4023: (9325, -1399, 53),
        4407: (9326, -1344, 53),
    }
    picks = {2155: (0, 1, 2), 2423: (0, 2), 2601: (0,), 2995: ()}
    steps = positions.keys() | picks.keys() | {1862}
    work, saved, samples = advance(binary, root, files, plants + harvest + passage,
                                   steps, 4410, (None, "FireSeedPlant0"), 15)
    for step, actors in samples.items():
        if step in positions:
            player = actors["save0.Harry1"]
            xyz = tuple(round(v / 1024) for v in player["location"])
            expected = "Hit" if step == 3352 else "PlayerWalking"
            if xyz != positions[step] or player["state"] != expected:
                raise RuntimeError(f"Unexpected tentacle passage {xyz} at {step} in {work}")
        if step == 1862 and (actors["save0.FireSeedPlant0"]["state"] != "ExplodingState"
                             or any(actors[f"save0.FireSeeds{i}"]["state"] != "Flying"
                                    for i in range(3))):
            raise RuntimeError(f"Plant failed to release seeds in {work}")
        if step in picks:
            check_pickups(actors, picks[step], step, work)
        if "save0.savepoint3" in actors or ("save0.savepoint4" in actors) != (step < 4023):
            raise RuntimeError(f"Unexpected fifth book lifetime at {step} in {work}")
    return saved


def cave_exit(binary, root, files):
    # Lower the first three platforms, then collect the seeds on the island.
    island = ("idle 49\nhold Up 59\nidle 34\naxis MouseY 3\nidle 26\nhold LeftMouse 62\nidle 321\n"
              "idle 41\nhold Up 52\npress Ctrl\nhold Up 54\nidle 123\nidle 40\nhold Left 29\n"
              "idle 26\naxis MouseY 2\nidle 18\nhold LeftMouse 60\nidle 316\nidle 42\n"
              "hold Right 5\nidle 22\nhold Up 31\npress Ctrl\nhold Up 49\nidle 107\nidle 44\n"
              "hold Right 32\nidle 20\naxis MouseY 3\nidle 24\nhold LeftMouse 62\nidle 341\n"
              "idle 41\nhold Left 2\nidle 23\nhold Up 32\npress Ctrl\nhold Up 63\nidle 147\n"
              "idle 41\nhold Right 4\nidle 23\nhold Up 23\npress Ctrl\nhold Up 116\nidle 58\n"
              "hold LeftMouse 64\nidle 508\n")
    pick = ("idle 46\nhold Right 7\nidle 24\nhold Up 95\nidle 35\nhold Left 27\nidle 22\n"
            "hold Up 48\nidle 35\nhold Left 20\nidle 22\nhold Up 61\nidle 145\nidle 38\n"
            "hold Up 95\nidle 35\nhold Left 59\nidle 23\nhold Up 208\nidle 82\n")
    # The last two drops lead to the snails and the crab.
    shore = ("idle 46\nhold Right 52\nidle 24\nhold Up 56\nidle 55\nhold Left 8\nidle 27\n"
             "axis MouseY 5\nidle 25\nhold LeftMouse 62\nidle 321\nidle 43\nhold Right 6\nidle 21\n"
             "hold Up 33\npress Ctrl\nhold Up 56\nidle 153\nidle 43\nhold Right 5\nidle 24\n"
             "axis MouseY 6\nidle 26\nhold LeftMouse 63\nidle 298\nidle 42\nhold Left 3\nidle 21\n"
             "hold Up 19\npress Ctrl\nhold Up 54\nidle 152\nidle 43\nhold Left 1\nidle 21\n"
             "hold Up 28\npress Ctrl\nhold Up 116\nidle 158\n")
    crab = ("idle 41\nhold Right 15\nidle 23\nhold Up 99\nidle 148\nhold Left 22\nidle 22\n"
            "hold Up 91\nidle 26\nhold LeftMouse 65\nidle 121\nhold LeftMouse 60\nidle 132\n")
    # Steer around the overturned crab while holding Up for the second
    # jump. Straight ahead relies on deflection off the moving crab.
    ledges = ("idle 42\nhold Up 71\npress Ctrl\nhold Up 67\nidle 4\naxis MouseX 1.6\n"
              "hold Right 18\naxis MouseX -51\nidle 1\nhold Left 19\naxis MouseX 10.85\n"
              "idle 4\npress Ctrl\nhold Up 58\naxis MouseX -12.47\nidle 110\n"
              "idle 41\nhold Up 27\npress Ctrl\nhold Up 102\nidle 171\n"
              "idle 43\nhold Up 130\nidle 47\nhold Left 42\nidle 22\nhold Up 251\nidle 107\n"
              "hold Right 43\nidle 25\nhold Up 156\nidle 89\nidle 43\nhold Left 11\nidle 23\n"
              "hold Up 72\nidle 42\nhold Right 24\nidle 22\nhold Up 69\nidle 44\n"
              "hold LeftMouse 61\nidle 492\n")
    collect = ("idle 47\nhold Left 25\nidle 23\nhold Up 45\nidle 36\nhold Right 59\nidle 23\n"
               "hold Up 80\nidle 42\nhold Left 56\nidle 24\nhold Up 72\nidle 139\n")
    # The rolling boulder opens the return passage.
    boulder = ("idle 47\nhold Left 30\nidle 25\nhold Up 74\nidle 58\nhold Left 47\nidle 23\n"
               "hold Up 199\nidle 42\nhold Left 4\nidle 24\nhold Up 206\nidle 54\n"
               "hold LeftMouse 66\nidle 539\n")
    outside = ("idle 41\nhold Right 3\nidle 23\nhold Up 475\nidle 85\nhold Right 41\nidle 23\n"
               "hold Up 291\nidle 309\nidle 46\nhold Up 49\nidle 52\nhold Right 26\nidle 22\n"
               "hold Up 248\nidle 54\nhold Left 30\nidle 22\nhold Up 68\nidle 1252\nhold Left 50\n"
               "idle 25\nhold Up 139\nidle 3801\n")
    actions = island + pick + shore + crab + ledges + collect + boulder + outside
    platforms = {
        541: (26, 320), 627: (26, 40), 681: (26, 0),
        1345: (11, 320), 1435: (11, 0), 2083: (15, 320), 2178: (15, 0),
        5107: (22, 320), 5223: (22, 0), 5836: (23, 320), 5915: (23, 309), 6001: (23, 0),
    }
    picks = {
        3454: (0, 1, 2), 3806: (0, 2), 3890: (0,), 4210: (),
        10145: (3, 4, 5), 10378: (3, 5), 10560: (3,), 10778: (),
    }
    positions = {
        541: (9328, -1220, 53), 891: (9334, -914, 76), 948: (9335, -875, 53),
        1632: (9432, -798, 103), 1724: (9550, -704, 53), 2497: (9490, -407, 53),
        2750: (9426, -232, 92), 3454: (9338, 11, 20), 3761: (9201, 283, 44),
        4210: (9374, 537, 20), 4533: (9351, -137, 20), 4801: (9512, -87, 20),
        5482: (9791, -21, 53), 6241: (10005, 46, 53), 6523: (10253, 117, 21),
        6701: (10224, 110, 21), 6937: (10439, 313, 21),
        7197: (10654, 395, 20), 7331: (10656, 401, 20), 7798: (11102, 405, 20),
        7862: (11273, 429, 74), 7924: (11364, 437, 20), 8191: (11587, 453, 52),
        8255: (11603, 440, 76), 8524: (12012, 434, 76), 8837: (12028, -215, 179),
        9310: (12532, -365, 189), 9588: (12776, -446, 188), 10145: (12862, -399, 188),
        10778: (13152, -263, 188), 11119: (13189, -488, 188), 11441: (12544, -492, 188),
        11883: (11882, -397, 188), 12561: (11386, -382, 188), 12731: (10839, -365, 51),
        12902: (10342, -350, 21), 13191: (10293, -857, 21), 13408: (10319, -1576, 20),
        13423: (7857, 3790, -323), 13585: (7566, 3804, -324), 15012: (6825, 2946, -324),
        15917: (-5554, -8989, 45), 19057: (-5596, -8989, 44),
    }
    player_states = {3761: "Hit", 6523: "Hit", 8191: "MountFinish", 13408: "CutMovingTo",
                     13423: "CutMovingTo", 15917: "CutMovingTo", 19057: "CutIdleing"}
    encounter = {
        6523: ("Snail3", "stateStunned"), 6889: ("Snail2", "stateStunned"),
        7331: ("FireCrab1", "stateHitBySpell"), 7553: ("FireCrab1", "DoFlip"),
        7862: ("FireCrab1", "DoFlip"), 7924: ("FireCrab1", "PatrolForHarry"),
        8220: ("FireCrab1", "throwing"), 8730: ("FireCrab1", "throwing"),
        8900: ("FireCrab1", "throwing"), 12731: ("FireCrab1", "TurnToNewDir"),
        12902: ("FireCrab1", "throwing"), 12980: ("FireCrab1", "PatrolForHarry"),
        13150: ("FireCrab1", "PatrolForHarry"),
        14103: ("H2Hagrid0", "CutAnimating"), 14263: ("H2Hagrid0", "CutTalking"),
        16126: ("H2Hagrid0", "CutTurningTo"), 16736: ("H2Hagrid0", "CutAnimating"),
        17327: ("CutNorbert0", "CutAnimating"), 18127: ("CutHagridNorbert0", "CutTalking"),
        19057: ("CutHagridNorbert0", "CutIdle"),
    }
    roll = {11692: 11520, 11883: 11341, 11951: 11127, 12071: 10731}
    gate = {12731: 16384, 12902: 22789, 13113: 31744, 13585: 23170, 13754: 16384}
    match = {19219: "GameIntro", 19489: "GameIntro", 19568: "GameIntro2", 19606: "GameIntro2"}
    # The later second hit draws five shots on the way out and three on
    # the way back. Check every projectile as well as the full cast log.
    shots = {
        8220: {0: (11241, 432, 42)}, 8730: {1: (11235, 390, 38)},
        8900: {2: (11406, 320, -116), 3: (11366, 280, 0), 4: (11242, 314, 44)},
        12731: {}, 12902: {5: (10951, 144, -1), 6: (10985, 263, 45)},
        12980: {5: (10939, 123, -165), 6: (10903, 160, -48), 7: (10918, 221, 45)},
        13150: {},
    }
    targets = ("spellTrigger10", "spellTrigger1", "spellTrigger2", "FireSeedPlant6",
               "spellTrigger4", "spellTrigger5", "FireCrab1", "FireCrab1", *(None,) * 5,
               "FireSeedPlant7", "boulder1", *(None,) * 3)
    offset = 2124
    keys = {offset + 7798: {"Up"}, offset + 7824: set()}
    steps = (platforms.keys() | picks.keys() | positions.keys() | encounter.keys()
             | roll.keys() | gate.keys() | match.keys() | shots.keys() | {3074, 9812, 12132})
    ticks = [offset + step for step in sorted(steps)]
    work, saved, samples = from_menu(
        binary, root, files, actions, ticks, ticks, offset + 19609, targets,
        (0, 0, 155, -1), keys=keys, progress_frames=6, pawn="BroomHarry Lev2_Quid1.BroomHarry0",
        map_metadata=b"\x0bLEV2_QUID1\0")
    for tick, actors in samples.items():
        step = tick - offset
        if step in match:
            if (actors["Lev2_Quid1.BroomHarry0"]["state"] != "CutIdleing"
                    or actors["Lev2_Quid1.QuidditchReferee0"]["state"] != match[step]
                    or any(name.startswith("save0.") for name in actors)):
                raise RuntimeError(f"Incorrect Quidditch arrival at {step} in {work}")
            continue
        if "save0.savepoint4" in actors:
            raise RuntimeError(f"Fifth cave book reappeared at {step} in {work}")
        if step in positions:
            player = actors["save0.Harry1"]
            xyz = tuple(round(v / 1024) for v in player["location"])
            if xyz != positions[step] or player["state"] != player_states.get(step, "PlayerWalking"):
                raise RuntimeError(f"Unexpected return route {xyz} at {step} in {work}")
        if step in platforms:
            index, height = platforms[step]
            if round(actors[f"save0.Mover{index}"]["location"][2] / 1024) != height:
                raise RuntimeError(f"Incorrect platform {index} at {step} in {work}")
        if step in (3074, 9812):
            plant, first = (6, 0) if step == 3074 else (7, 3)
            if (actors[f"save0.FireSeedPlant{plant}"]["state"] != "ExplodingState"
                    or any(actors[f"save0.FireSeeds{i}"]["state"] != "Flying"
                           for i in range(first, first + 3))):
                raise RuntimeError(f"Unexpected seed release at {step} in {work}")
        if step in picks:
            check_pickups(actors, picks[step], step, work)
        if step in encounter:
            name, state = encounter[step]
            if actors[f"save0.{name}"]["state"] != state:
                raise RuntimeError(f"Unexpected {name} state at {step} in {work}")
        if step in shots:
            flying = {name: (actor["state"], tuple(round(v / 1024) for v in actor["location"]))
                      for name, actor in actors.items()
                      if name.startswith("save0.spellFire")}
            if flying != {f"save0.spellFire{i}": ("Flying", xyz) for i, xyz in shots[step].items()}:
                raise RuntimeError(f"Unexpected crab shots {flying} at {step} in {work}")
        if step in roll and round(actors["save0.boulder1"]["location"][0] / 1024) != roll[step]:
            raise RuntimeError(f"Unexpected rolling boulder at {step} in {work}")
        if step in (12071, 12132):
            door = round(actors["save0.Mover10"]["location"][1] / 1024)
            blocked = step == 12132 and "save0.boulder1" in actors
            if door != (-352 if step == 12071 else -544) or blocked:
                raise RuntimeError(f"Incorrect exit door at {step} in {work}")
        if step in gate and actors["save0.Mover1"]["rotation"][1] != gate[step]:
            raise RuntimeError(f"Incorrect gate angle at {step} in {work}")
    return saved


def cave_return(binary, root):
    return cave_exit(binary, root, fifth_book(binary, root, fire_seeds(binary, root)))


if __name__ == "__main__":
    cave_return(*map(Path, sys.argv[1:]))
