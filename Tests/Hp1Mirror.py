"""Follow the ghost through the second cloak map and return from the mirror."""

from Hp1Flipendo import from_menu
from Hp1Potions import player_at, xyz
from Hp1Sneak import cloak_save


def mirror_route():
    # Take cover while the patrol passes. Aim at the upper switch.
    patrol = ("hold Right 86\nidle 25\nhold Up 32\nidle 24\nhold Left 43\nidle 26\nhold Up 76\n"
              "idle 27\nhold Left 43\nidle 21\nhold Up 62\nidle 31\nhold Right 43\nidle 25\n"
              "hold Up 135\nidle 395\nhold Down 31\nidle 26\nhold Right 43\nidle 23\nhold Up 48\n"
              "idle 29\nhold Left 43\nidle 27\nhold Up 265\nidle 962\nhold Right 43\nidle 23\n"
              "hold Up 59\nidle 23\nhold Left 43\nidle 23\nhold Up 49\nidle 25\nhold Right 43\n"
              "idle 24\nhold Up 98\nidle 27\nhold Left 43\nidle 25\nhold Up 124\nidle 213\n"
              "hold Down 68\nidle 23\nhold Right 43\nidle 24\nhold Up 101\nidle 43\n"
              "axis MouseY 9\nidle 23\nhold LeftMouse 62\nidle 2148\n")
    # Climb the rail and follow the ghost around the column.
    balcony = ("hold Right 23\nidle 26\nhold Up 118\nidle 27\nhold Left 43\nidle 24\nhold Up 20\n"
               "press Ctrl\nhold Up 94\nidle 252\nhold Up 25\nidle 65\nhold Left 45\nidle 23\n"
               "hold Up 227\nidle 227\nhold Right 45\nidle 24\nhold Up 46\nidle 26\n"
               "hold Left 43\nidle 24\nhold Up 45\nidle 25\nhold Left 43\nidle 23\nhold Up 45\n"
               "idle 23\nhold Right 43\nidle 23\nhold Up 62\nidle 473\n")
    # Jump across both rows. Stay on the ledges while the guard moves.
    shelves = ("hold Up 21\nidle 27\nhold Left 43\nidle 25\nhold Up 12\npress Ctrl\nhold Up 76\n"
               "idle 241\npress Ctrl\nhold Up 78\nidle 53\nhold Up 44\npress Ctrl\nhold Up 81\n"
               "idle 258\nhold Up 166\nidle 504\nhold Left 43\nidle 24\nhold Up 51\nidle 26\n"
               "hold Right 43\nidle 24\nhold Up 45\nidle 26\nhold Right 43\nidle 24\nhold Up 48\n"
               "idle 26\nhold Left 43\nidle 23\nhold Up 45\nidle 716\nhold Up 65\nidle 33\n"
               "hold Right 43\nidle 23\nhold Up 209\nidle 463\nhold Up 16\npress Ctrl\n"
               "hold Up 59\nidle 71\nhold Up 13\npress Ctrl\nhold Up 68\nidle 236\nhold Up 18\n"
               "idle 69\nhold Right 43\nidle 24\nhold Up 95\nidle 209\n")
    # Round the next column and cross above the guard.
    arch = ("hold Left 43\nidle 24\nhold Up 34\nidle 26\nhold Right 43\nidle 23\nhold Up 58\n"
            "idle 26\nhold Right 43\nidle 24\nhold Up 44\nidle 26\nhold Left 43\nidle 24\n"
            "hold Up 48\nidle 652\nhold Up 53\nidle 185\npress Ctrl\nhold Up 78\nidle 51\n"
            "hold Up 42\npress Ctrl\nhold Up 87\nidle 243\n")
    # Pass under the arch and climb the two narrow shelves.
    aisle = ("hold Up 15\nidle 26\nhold Left 43\nidle 24\nhold Up 105\nidle 28\nhold Right 43\n"
             "idle 24\nhold Up 48\nidle 24\nhold Left 43\nidle 25\nhold Up 50\nidle 101\n"
             "hold Left 55\nidle 24\nhold Up 60\nidle 29\nhold Right 43\nidle 25\nhold Up 89\n"
             "idle 552\nhold Up 18\nidle 25\nhold Left 44\nidle 23\nhold Up 12\npress Ctrl\n"
             "hold Up 78\nidle 177\npress Ctrl\nhold Up 72\nidle 64\nhold Up 34\npress Ctrl\n"
             "hold Up 86\nidle 257\n")
    # Jump along the shelves and return to the far balcony.
    return_jump = ("hold Right 43\nidle 24\nhold Up 30\npress Ctrl\nhold Up 84\nidle 114\n"
                   "hold Up 43\nidle 156\nhold Right 43\nidle 23\nhold Up 13\npress Ctrl\n"
                   "hold Up 51\nidle 51\nhold Up 11\npress Ctrl\nhold Up 76\nidle 255\n"
                   "hold Up 15\nidle 26\nhold Left 56\nidle 24\nhold Up 159\nidle 711\n")
    # Go down the stairs, unlock the door and enter from the side.
    lock = ("hold Right 19\nidle 23\nhold Up 53\nidle 25\nhold Left 19\nidle 24\nhold Up 56\n"
            "idle 31\nhold Left 43\nidle 25\nhold Up 183\nidle 44\nhold Left 6\nidle 28\n"
            "hold LeftMouse 62\nidle 393\nhold Up 150\nidle 28\nhold Right 49\nidle 25\n"
            "hold Up 94\nidle 233\nhold Left 43\nidle 24\nhold Up 130\nidle 721\n")
    # Approach the mirror. Wait for the camera and player to return.
    mirror = ("hold Right 25\nidle 26\nhold Up 161\nidle 446\nhold Left 43\nidle 25\n"
              "hold Up 235\nidle 5102\n")
    # Open the door from inside. Clear the railing before casting uphill.
    landing = ("hold Right 33\nidle 26\nhold LeftMouse 62\nidle 271\nhold Right 12\nidle 24\n"
               "hold Up 74\nidle 27\nhold Left 43\nidle 24\nhold Up 295\nidle 65\nhold Right 12\n"
               "idle 25\naxis MouseY 10\nidle 3\naxis MouseY 7\nidle 25\nhold LeftMouse 63\n"
               "idle 369\n")
    # Walk between the moving cases and through the save book.
    book = ("hold Up 43\nidle 25\nhold Left 11\nidle 24\nhold Up 307\nidle 402\n")
    return (patrol + balcony + shelves + arch + aisle + return_jump + lock + mirror + landing + book)


def fifth_book(binary, root, files):
    positions = {126: (1051, -2003, 940), 503: (1250, -1915, 940), 886: (1654, -2063, 940),
                 1516: (1663, -1921, 940), 1921: (2158, -1921, 940), 2492: (2158, -1921, 940),
                 3093: (2302, -1743, 940), 3491: (2692, -1434, 940), 3955: (2552, -1127, 940),
                 4058: (2552, -1116, 940), 4123: (2552, -1116, 940), 4281: (2552, -1116, 940),
                 4931: (2552, -1116, 940), 5591: (2552, -1116, 940), 6129: (2552, -1116, 940),
                 6428: (2550, -741, 940), 6654: (2728, -742, 1130), 6795: (2765, -742, 1196),
                 7210: (2824, -1167, 1132), 7892: (2823, -1297, 1132), 8014: (2821, -1427, 1132),
                 8430: (2820, -1485, 1132), 8679: (2783, -1532, 1162), 9017: (2622, -1531, 1164),
                 9277: (2243, -1538, 1185), 9391: (2234, -1532, 1196), 9694: (1937, -1532, 1132),
                 10793: (1677, -1522, 1132), 10914: (1677, -1522, 1132), 11879: (1496, -1702, 1132),
                 12341: (1496, -1921, 1132), 12643: (1496, -2086, 1196), 12968: (1786, -2174, 1132),
                 13809: (2109, -2138, 1132), 14575: (2237, -2137, 1196), 14689: (2433, -2137, 1164),
                 14857: (2737, -2137, 1131), 15049: (2758, -2137, 1196), 15343: (2926, -2452, 1132),
                 16008: (2802, -2647, 1132), 16401: (2817, -2775, 1132), 16813: (2777, -2815, 1172),
                 17137: (2553, -2813, 1132), 17193: (2447, -2812, 1075), 17410: (2426, -2813, 1132),
                 17628: (2428, -2981, 1190), 17768: (2429, -3141, 1133), 17979: (2429, -3266, 1132),
                 18164: (2624, -3264, 1132), 18431: (2758, -3263, 1196), 18779: (2815, -3654, 1132),
                 19321: (2815, -3678, 1132), 19760: (2896, -3894, 1135), 20061: (2335, -3893, 940),
                 20148: (2335, -3893, 940), 20264: (2335, -3893, 940), 20418: (2335, -3893, 940),
                 20729: (1866, -3807, 940), 20937: (1864, -4101, 940), 21417: (1699, -4072, 940),
                 21883: (1699, -4072, 940), 22225: (1386, -4081, 940), 22991: (1148, -3427, 940),
                 23056: (1140, -3410, 940), 23488: (1140, -3410, 940), 23734: (1140, -3410, 940),
                 24092: (1140, -3410, 940), 24603: (1140, -3410, 940), 26092: (1140, -3410, 940),
                 26244: (1140, -3410, 940), 26426: (1699, -4072, 949), 26943: (1699, -4072, 949),
                 27318: (1699, -4072, 949), 27629: (1699, -4072, 949), 27781: (1885, -4091, 940),
                 27927: (1885, -4091, 940), 28073: (1885, -4091, 940), 28245: (1885, -4091, 940),
                 28453: (1885, -4091, 940), 28649: (1890, -3868, 940), 28883: (2343, -3876, 940),
                 29023: (2780, -3888, 1122), 29218: (2827, -3890, 1135), 29256: (2827, -3890, 1135),
                 29336: (2827, -3890, 1135), 29428: (2827, -3890, 1135), 29612: (2842, -3883, 1135),
                 29731: (3001, -3838, 1132), 29813: (3275, -3836, 1132), 29932: (3671, -3833, 1132),
                 29966: (3785, -3832, 1132), 29987: (3855, -3831, 1132), 30010: (3931, -3830, 1132),
                 30038: (3949, -3830, 1132), 30124: (3950, -3830, 1132), 30302: (3950, -3830, 1132)}
    states = {4058: "playeraiming", 4123: "playeraiming", 4281: "None", 4931: "None",
              5591: "CutAnimating", 6654: "MountFinish", 8679: "FallingMount", 9277: "MountFinish",
              14857: "MountFinish", 16813: "MountFinish", 17193: "MountFinish", 17768: "MountFinish",
              20148: "playeraiming", 21417: "None", 22991: "CutMovingTo", 23056: "CutIdleing",
              23488: "CutAnimating", 23734: "CutAnimating", 24092: "None", 24603: "None",
              26092: "CutAnimating", 26244: "None", 26426: "None", 26943: "None", 27318: "None",
              27629: "None", 27781: "CutIdleing", 28245: "playeraiming", 29218: "playeraiming",
              29256: "playeraiming"}
    ghost = {4931: ("CutTalking", (2825, -871, 1142)), 8014: ("CutMovingTo", (1975, -1411, 1142)),
             10914: ("CutAnimating", (1539, -2156, 1142)),
             13809: ("CutAnimating", (2820, -2148, 1142)),
             16401: ("CutMovingTo", (2817, -3312, 1142)), 18164: ("CutMovingTo", (2817, -3520, 1142))}
    guard = {1921: ("lookaround", (2306, -1713, 950)), 10914: ("lookaround", (1666, -1898, 950)),
             13809: ("lookaround", (2306, -1713, 950)), 16401: ("lookaround", (2399, -2659, 950)),
             19760: ("patrol", (2495, -3118, 950)), 21417: ("Dormant", (3392, -1600, 886))}
    offset = 2124
    ticks = [offset + k for k in sorted(positions)]
    work, saved, samples = from_menu(
        binary, root, files, mirror_route(), ticks, ticks, offset + 30503,
        ("spellTrigger5", "spellTrigger4", "spellTrigger10", "spellTrigger1"), (74, 3, 217, -1),
        pawn="InvisibleHarry save0.InvisibleHarry0", map_metadata=b"\x0cLEV4_SNEAK2\0")
    cloak_save(work)
    for tick, actors in samples.items():
        step = tick - offset
        player_at(work, step, actors, positions, states, pawn="InvisibleHarry0")
        if step in ghost:
            guide = actors["save0.NHNick1"]
            if (guide["state"], xyz(guide)) != ghost[step]:
                raise RuntimeError(f"Wrong ghost at {step} in {work}")
        if step in guard:
            patrol = actors["save0.SneakFilch2"]
            if (patrol["state"], xyz(patrol)) != guard[step]:
                raise RuntimeError(f"Wrong patrol at {step} in {work}")
        if step in (19760, 20418, 21417, 27927, 28453):
            outer = 49152 if step in (20418, 28453) else 0
            inner = 55296 if step < 27927 else 32768
            if (actors["save0.Mover57"]["rotation"][1] % 65536 != outer
                    or actors["save0.Mover58"]["rotation"][1] % 65536 != inner):
                raise RuntimeError(f"Wrong mirror room doors at {step} in {work}")
        if step in (23056, 23488, 24092):
            yaw, height = (55296, 960) if step == 23488 else (6144, 768)
            if (actors["save0.Mover1"]["rotation"][1] % 65536 != yaw
                    or xyz(actors["save0.Mover2"])[2] != height):
                raise RuntimeError(f"Wrong mirror scene at {step} in {work}")
        if step in (29218, 29428, 30302):
            doors = tuple(actors[f"save0.Mover{i}"]["rotation"][1] % 65536 for i in (53, 54))
            if doors != ((19456, 46080) if step == 29428 else (32768, 32768)):
                raise RuntimeError(f"Wrong bookcase passage at {step} in {work}")
        if ("save0.savepoint4" in actors) != (step < 30010):
            raise RuntimeError(f"Wrong fifth book at {step} in {work}")
    return saved
