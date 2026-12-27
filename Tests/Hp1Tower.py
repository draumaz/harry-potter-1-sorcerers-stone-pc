"""Use the tower lift and carry the campaign slot into the second stealth map."""

from Hp1Flipendo import from_menu
from Hp1Potions import player_at, xyz
from Hp1Sneak import cloak_save


def tower(binary, root, files):
    # Cross the remaining light platforms and climb to the bridge
    # switch. Let the first patrol turn away before crossing its path.
    climb = ("hold Down 25\nidle 24\nhold Left 43\nidle 23\nhold Up 138\npress Ctrl\nhold Up 62\n"
             "idle 218\nhold Right 22\nidle 26\nhold Up 16\npress Ctrl\nhold Up 69\nidle 115\n"
             "hold Left 22\nidle 21\nhold Up 31\npress Ctrl\nhold Up 59\nidle 233\nhold Left 26\n"
             "idle 24\nhold Up 25\npress Ctrl\nhold Up 55\nidle 114\nhold Left 53\nidle 23\n"
             "hold Up 26\npress Ctrl\nhold Up 56\nidle 213\nhold Left 29\nidle 25\nhold Up 16\n"
             "press Ctrl\nhold Up 62\nidle 134\nhold Right 17\nidle 24\nhold Up 32\npress Ctrl\n"
             "hold Up 86\nidle 552\nhold Up 157\nidle 28\nhold Right 43\nidle 23\n"
             "hold LeftMouse 62\n")
    # Wait for the bridge to finish rotating. Run through the arch
    # while the second guard is looking away on the left.
    crossing = ("idle 1340\nhold Right 43\nidle 26\nhold Up 320\nidle 1149\nhold Up 225\n"
                "idle 2552\n")
    positions = {126: (2156, 520, 684), 672: (2189, 1177, 716), 954: (2086, 1275, 844),
                 1185: (2085, 1502, 962), 1648: (2299, 1657, 972), 1913: (2360, 1407, 972),
                 2135: (2276, 1325, 1067), 2394: (2221, 1167, 1121), 2679: (2221, 1146, 1196),
                 2986: (2221, 1121, 1196), 3256: (2221, 641, 1196), 3761: (2221, 641, 1196),
                 4603: (2221, 641, 1196), 4737: (2219, 748, 1196), 5020: (2206, 1530, 1276),
                 6013: (2206, 1530, 1276), 6286: (2200, 1889, 1196), 6333: (2198, 2046, 1196),
                 6371: (2209, 2168, 1197), 6413: (2303, 2188, 1196), 6649: (5133, 3865, 309),
                 6813: (5133, 3865, 309), 7240: (5026, 4113, 333), 8259: (4992, 4240, 332)}
    states = {1185: "MountFinish", 2135: "MountFinish", 2394: "MountFinish", 3256: "playeraiming",
              3761: "CutIdleing", 5020: "CutIdleing", 6371: "CutMovingTo", 6413: "CutIdleing",
              6649: "CutIdleing", 6813: "CutIdleing", 7240: "CutMovingTo", 8259: "CutIdleing"}
    landing = {8474: ("CutAnimating", "Dormant", (1857, 896, 1206)),
               8601: ("PlayerWalking", "patrol", (2208, 1498, 1286)),
               8907: ("PlayerWalking", "patrol", (2208, 1245, 1268))}
    lifts = {6413: 1184, 6649: 2128, 6813: 2512}
    offset = 2124
    ticks = [offset + k for k in sorted(positions.keys() | landing.keys())]
    work, saved, samples = from_menu(
        binary, root, files, climb + crossing, ticks, ticks, offset + 9032, ("spellTrigger21",),
        (68, 3, 217, -1), progress_frames=3, pawn="InvisibleHarry Lev4_Sneak2.InvisibleHarry0",
        map_metadata=b"\x0cLEV4_SNEAK2\0")
    cloak_save(work)
    for tick, actors in samples.items():
        step = tick - offset
        if step in landing:
            player = actors["Lev4_Sneak2.InvisibleHarry0"]
            guard = actors["Lev4_Sneak2.SneakFilch0"]
            if (any(key.startswith("save0.") for key in actors) or xyz(player) != (2209, 1925, 1196)
                    or (player["state"], guard["state"], xyz(guard)) != landing[step]):
                raise RuntimeError(f"Wrong return from the tower at {step} in {work}")
            continue
        player_at(work, step, actors, positions, states, pawn="InvisibleHarry0")
        if step in (3256, 3761):
            bridge, switch = (actors[f"save0.Mover{i}"]["rotation"][1] % 65536 for i in (16, 46))
            patrol = actors["save0.SneakFilch3"]["state"]
            expected = (49152, 16384, "patrol") if step == 3256 else (32768, 49152, "Dormant")
            if (bridge, switch, patrol) != expected:
                raise RuntimeError(f"Wrong bridge or patrol at {step} in {work}")
        if step in (6286, 6371):
            guard = actors["save0.SneakFilch7"]
            if guard["state"] != "statePatrolPointPause" or xyz(guard) != (2267, 1985, 1206):
                raise RuntimeError(f"Wrong guard crossing at {step} in {work}")
        if step in lifts and xyz(actors["save0.Mover22"])[2] != lifts[step]:
            raise RuntimeError(f"Wrong tower lift height at {step} in {work}")
    return saved
