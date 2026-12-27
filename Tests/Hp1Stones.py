"""Continue the HP1 dungeon route over the moving and collapsing stones."""

import sys
from pathlib import Path

from Hp1Campaign import checkpoints, select_first_slot
from Hp1Menu import run
from Hp1Potions import advance, dungeon_save, player_at, potions, xyz


def check_moly(work, stars):
    if dungeon_save(work, stars).get(("bHasMoly", 0)) is not True:
        raise RuntimeError(f"Lost the first ingredient in {work}")


def check_movers(work, step, actors, series):
    for name, axis, expected in series:
        if step in expected and xyz(actors["save0." + name])[axis] != expected[step]:
            raise RuntimeError(f"Unexpected {name} position at {step} in {work}")


def third_book(binary, root, files):
    # Transfer from the sliding block to the rising one.
    elevator = ("idle 52\nhold Up 90\nidle 57\nhold Left 43\nidle 21\nhold LeftMouse 62\nidle 129\n"
                "hold Right 43\nidle 124\nhold Up 25\npress Ctrl\nhold Up 53\nidle 152\n"
                "hold Up 14\npress Ctrl\nhold Up 62\nidle 661\n")
    # Take the star, unlock the gate, then turn back to activate the platform.
    ledge = ("hold Right 43\nidle 155\npress Ctrl\nhold Up 64\nidle 372\nhold LeftMouse 65\n"
             "idle 515\nhold Left 71\nidle 38\nhold LeftMouse 62\nidle 254\nhold Right 71\n"
             "idle 63\n")
    # Ride to the next book.
    crossing = ("hold Up 29\npress Ctrl\nhold Up 62\nidle 203\nhold Up 12\npress Ctrl\nhold Up 64\n"
                "idle 428\n")
    positions = {
        126: (-1444, -4915, -1427), 384: (-1442, -4634, -1427),
        865: (-1441, -4516, -1372), 905: (-1440, -4386, -1428), 993: (-1440, -4242, -1428),
        1059: (-1440, -4139, -1428), 1085: (-1439, -4077, -1376), 1150: (-1438, -3908, -1424),
        1221: (-1438, -3907, -1327), 1422: (-1438, -3907, -919), 1725: (-1438, -3907, -1425),
        1994: (-1438, -3907, -934), 2073: (-1604, -3907, -916), 2154: (-1607, -3907, -916),
        3650: (-1823, -3907, -881), 3714: (-1895, -3907, -916), 3811: (-2012, -3907, -916),
        3867: (-2089, -3907, -916), 3925: (-2246, -3907, -868), 4467: (-2346, -3907, -916),
    }
    states = {483: "playeraiming", 2488: "playeraiming", 3184: "playeraiming"}
    movers = (
        ("LoopMover3", 1, {905: -4381, 993: -4246, 1059: -4149}),
        ("LoopMover4", 2, {1150: -1533, 1221: -1436, 1422: -1027, 1725: -1534, 1994: -1054}),
        ("Mover39", 2, {2466: -960, 2604: -918, 2663: -745, 2734: -705}),
        ("LoopMover6", 0, {3441: -2112, 3714: -1880, 3811: -1996, 3867: -2073, 3925: -2112}),
    )
    switches = {126: (49152, 0), 581: (19285, 0), 647: (16384, 0),
                3224: (16384, 57041), 3244: (16384, 41264), 3270: (16384, 32768)}
    steps = (positions.keys() | states.keys() | switches.keys()
             | set().union(*(values for _, _, values in movers)) | {2056, 2131, 2600, 3938, 3949})
    targets = ("spellTrigger8", "spellTrigger7", "spellTrigger9")
    work, saved, samples = advance(
        binary, root, files, elevator + ledge + crossing, steps, 4470, targets, 1)
    check_moly(work, 1)
    for step, actors in samples.items():
        player_at(work, step, actors, positions, states)
        check_movers(work, step, actors, movers)
        if step in switches:
            yaw = tuple(actors[f"save0.Mover{i}"]["rotation"][1] % 65536 for i in (4, 9))
            if yaw != switches[step]:
                raise RuntimeError(f"Wrong dungeon switches at {step} in {work}")
        if (("save0.Star3" in actors) != (step < 2131)
                or (step == 2056 and actors["save0.Star3"]["state"] != "pickupstar")
                or ("save0.PadLock0" in actors) != (step < 2600)
                or ("save0.savepoint2" in actors) != (step < 3949)
                or "save0.savepoint1" in actors):
            raise RuntimeError(f"Wrong star, lock or third book at {step} in {work}")
    return saved


def fourth_book(binary, root, files):
    # Jump before each stone falls and activate the next moving block.
    stones = ("idle 60\nhold Left 43\nidle 24\nhold Up 28\npress Ctrl\nhold Up 74\npress Ctrl\n"
              "hold Up 74\npress Ctrl\nhold Up 74\npress Ctrl\nhold Up 74\npress Ctrl\nhold Up 58\n"
              "idle 63\nhold Right 13\nidle 27\nhold LeftMouse 62\nidle 256\n")
    # Unlock the first barrier and ride across.
    side = ("hold Left 56\nidle 25\nhold LeftMouse 65\nidle 250\nhold Up 16\npress Ctrl\n"
            "hold Up 61\nidle 201\nhold Up 13\npress Ctrl\nhold Up 58\nidle 138\n")
    # Start the last block and open the gate across its path.
    corner = ("hold Left 8\nidle 28\nhold LeftMouse 62\nidle 92\nhold Right 51\nidle 31\n"
              "hold LeftMouse 63\nidle 149\nhold Up 21\npress Ctrl\nhold Up 57\nidle 172\n"
              "hold Up 18\npress Ctrl\nhold Up 66\nidle 207\nhold Left 13\nidle 25\nhold Up 39\n"
              "idle 379\n")
    positions = {
        126: (-2321, -3907, -916), 370: (-2320, -3782, -861), 413: (-2319, -3641, -916),
        476: (-2317, -3433, -908), 557: (-2315, -3167, -897), 630: (-2313, -2929, -905),
        738: (-2311, -2628, -916), 965: (-2311, -2627, -916), 1569: (-2263, -2628, -874),
        1628: (-2090, -2631, -916), 1712: (-1956, -2631, -916), 1815: (-1713, -2631, -916),
        1862: (-1586, -2632, -857), 1916: (-1462, -2634, -916), 2151: (-1461, -2634, -916),
        2544: (-1461, -2600, -916), 2579: (-1460, -2491, -860), 2623: (-1460, -2414, -916),
        2659: (-1459, -2400, -916), 2751: (-1452, -2209, -916), 2846: (-1443, -1853, -892),
        2899: (-1442, -1771, -916), 3136: (-1421, -1729, -916), 3148: (-1402, -1694, -916),
        3617: (-1390, -1672, -916),
    }
    states = dict.fromkeys((824, 1260, 2151, 2397), "playeraiming")
    movers = (
        ("Mover35", 2, {126: -1008, 557: -1338, 578: -1368}),
        ("Mover16", 2, {126: -1008, 630: -1285, 655: -1368}),
        ("Mover17", 2, {126: -1008, 693: -1112, 724: -1368}),
        ("Mover18", 2, {126: -1008, 773: -1135, 820: -1368}),
        ("Mover50", 2, {824: -960, 1494: -713, 1916: -705}),
        ("LoopMover7", 0, {1628: -2095, 1712: -1967, 1815: -1723, 1862: -1680}),
        ("Mover51", 2, {2397: -960, 2544: -755, 2579: -705}),
        ("LoopMover8", 1, {2544: -2276, 2623: -2399, 2659: -2385, 2751: -2195, 2846: -1998}),
    )
    switches = {126: (0, 49152), 925: (51602, 49152), 965: (32768, 49152),
                2151: (32768, 48915), 2198: (32768, 18812), 2222: (32768, 16384)}
    steps = (positions.keys() | states.keys() | switches.keys()
             | set().union(*(values for _, _, values in movers)) | {1394, 2466})
    targets = ("spellTrigger0", "spellTrigger5", "spellTrigger4", "spellTrigger6")
    work, saved, samples = advance(
        binary, root, files, stones + side + corner, steps, 3620, targets, 1, same_info=True)
    check_moly(work, 1)
    for step, actors in samples.items():
        player_at(work, step, actors, positions, states)
        check_movers(work, step, actors, movers)
        if step in switches:
            yaw = tuple(actors[f"save0.Mover{i}"]["rotation"][1] % 65536 for i in (10, 12))
            if yaw != switches[step]:
                raise RuntimeError(f"Wrong dungeon switches at {step} in {work}")
        if (("save0.PadLock1" in actors) != (step < 1394)
                or ("save0.PadLock2" in actors) != (step < 2466)
                or ("save0.savepoint3" in actors) != (step < 3148)
                or "save0.savepoint2" in actors or "save0.Star3" in actors):
            raise RuntimeError(f"Wrong locks, books or star at {step} in {work}")
    return saved


def baron_approach():
    # Jump across the last four stones. Take the second star and
    # enter the corridor before the ghost reaches the player.
    route = ("idle 51\nhold Right 57\nidle 31\nhold Up 30\npress Ctrl\nhold Up 75\npress Ctrl\n"
             "hold Up 74\npress Ctrl\nhold Up 74\npress Ctrl\nhold Up 75\npress Ctrl\nhold Up 115\n"
             "idle 257\nhold Up 48\nidle 51\nhold Left 44\nidle 35\nhold Up 247\n")
    return route


def baron_loss(binary, root, files):
    # Waiting in the corridor must restore book four, including the
    # floor and the still uncollected star, without changing the slot.
    offset = 2124
    positions = {126: (-1406, -1703, -916), 752: (-2748, -1752, -916),
                 792: (-2880, -1757, -916), 1316: (-3033, -1656, -916),
                 2130: (-3033, -1738, -915)}
    states = {1260: "CutMovingTo", 1316: "CutIdleing", 1662: "PlayerWalking",
              1752: "Hit", 1863: "PlayerWalking", 1930: "Hit", 1997: "PlayerWalking",
              2130: "stateDead", 2189: "stateDead", 2250: "stateDead", 2291: "stateDead"}
    ghost = {126: "Idle", 1260: "patrol", 1752: "stunned", 1923: "patrol",
             1930: "stunned", 2087: "patrol", 2130: "stunned"}
    raised = (-1024, -1056, -1008, -1008, -736)
    fallen = (-1384, -1416, -1368, -1368, -520)
    floor = {126: raised, 536: (-1384, *raised[1:]), 640: (*fallen[:2], *raised[2:]),
             692: (*fallen[:3], *raised[3:]), 752: (*fallen[:3], -1275, -520),
             792: fallen, 2130: fallen, 2291: fallen, 2344: raised, 3141: raised}
    steps = (positions.keys() | states.keys() | ghost.keys() | floor.keys()
             | {789, 2390, 2577, 2934})
    ticks = [offset + step for step in sorted(steps)]
    route = select_first_slot() + baron_approach() + "idle 1757\n"
    work, text = run(binary, root, "startup", route, offset + 3144, audio=True, size=(640, 480),
                     render_rate=60, checkpoints=ticks, capture=ticks, slot_files=files,
                     progress_frames=6, timeout=1000)
    if (text.count("ChangePage Transient.FESlotPage") != 1
            or text.count("Browse: save0.usa") != 2 or text.count("LoadMap: save0.usa") != 2
            or text.count("Possessed PlayerPawn: Harry save0.Harry1") != 2
            or "Saving game... filename:" in text or "ChangePage Transient.FEStoryBookPage" in text
            or "The Target is " in text):
        raise RuntimeError(f"Wrong dungeon recovery through slot zero in {work}")
    check_moly(work, 1)
    for point in checkpoints(work, ticks):
        step = point["tick"] - offset
        actors = {a["id"]: a for a in point["actors"]["value"]}
        player_at(work, step, actors, positions, states)
        player = actors["save0.Harry1"]
        restored = step >= 2344
        if step == 126:
            origin = player["location"]
        if restored and (player["state"] != "PlayerWalking" or player["location"] != origin):
            raise RuntimeError(f"Wrong respawn position at {step} in {work}")
        if (("save0.Star2" in actors) != (step < 789 or restored)
                or (step == 752 and actors["save0.Star2"]["state"] != "pickupstar")
                or "save0.Star3" in actors or "save0.savepoint3" in actors):
            raise RuntimeError(f"Wrong pickup reset at {step} in {work}")
        if step in ghost or restored:
            if actors["save0.BloodyBaron0"]["state"] != ghost.get(step, "Idle"):
                raise RuntimeError(f"Unexpected ghost state at {step} in {work}")
        if step in floor:
            heights = tuple(xyz(actors[f"save0.Mover{i}"])[2] for i in (19, 20, 15, 22, 27))
            if heights != floor[step]:
                raise RuntimeError(f"Wrong floor or door at {step} in {work}")
    return files


def stones(binary, root):
    third = third_book(binary, root, potions(binary, root))
    return baron_loss(binary, root, fourth_book(binary, root, third))


if __name__ == "__main__":
    stones(*map(Path, sys.argv[1:]))
