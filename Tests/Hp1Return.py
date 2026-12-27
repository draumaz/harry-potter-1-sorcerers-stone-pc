"""Check the route back across the library in the second HP1 cloak map."""

from Hp1Flipendo import from_menu
from Hp1Potions import player_at, xyz
from Hp1Sneak import cloak_save


def return_route():
    # Stay behind the first patrol. Wait on the bridge until both
    # guards have left for the next room, then follow down the stairs.
    bridge = ("idle 723\nhold Up 213\nidle 1855\nhold Up 169\nidle 41\nhold Left 43\nidle 25\n"
              "hold LeftMouse 62\nidle 303\nhold Up 85\nidle 26\nhold Right 43\nidle 25\n"
              "hold Up 195\nidle 481\n")
    # Unlock the first room and wait for the patrol to move away.
    # Aim above the bookshelf to turn it into a ramp.
    shelf = ("hold Left 41\nidle 25\nhold Up 209\nidle 68\nhold LeftMouse 61\nidle 245\n"
             "hold Up 178\nidle 1386\nhold Up 112\nidle 29\nhold Right 41\nidle 24\n"
             "axis MouseY 7\nidle 23\nhold LeftMouse 62\n")
    # Let the cat leave the walkway. Climb the rail, jump to the
    # middle bookshelf and then to the opposite balcony.
    crossing = ("idle 333\nhold Up 84\nidle 26\nhold Left 43\nidle 23\nhold Up 20\npress Ctrl\n"
                "hold Up 86\nidle 261\nhold Up 32\nidle 169\nhold Up 55\nidle 1495\n"
                "hold Right 46\nidle 26\nhold Up 219\nidle 138\nhold Right 19\nidle 26\n"
                "hold Up 22\npress Ctrl\nhold Up 76\nidle 236\nhold Right 11\nidle 21\n"
                "press Ctrl\nhold Up 73\nidle 170\nhold Left 11\nidle 23\nhold Up 13\n"
                "press Ctrl\nhold Up 127\nidle 179\nhold Up 23\nidle 43\nhold Left 50\nidle 24\n"
                "hold Up 109\n")
    # Descend the side stairs. Unlock the second door and let the
    # scene end before approaching the book.
    stairs = ("idle 177\nhold Left 36\nidle 23\nhold Up 168\nidle 114\nhold Up 49\nidle 25\n"
              "hold Right 43\nidle 24\nhold Up 69\nidle 38\nhold Right 43\nidle 25\nhold Up 190\n"
              "idle 42\nhold LeftMouse 62\nidle 211\nhold Up 130\nidle 89\nhold Left 43\n"
              "idle 22\nhold Up 96\nidle 1012\nhold Up 121\nidle 193\n")
    return bridge + shelf + crossing + stairs


def fourth_book(binary, root, files):
    positions = {126: (2300, 2172, 1197), 394: (2209, 1925, 1196), 1202: (2206, 1247, 1249),
                 1285: (2206, 1212, 1234), 2973: (2206, 1212, 1234), 3303: (2204, 666, 1197),
                 3718: (1953, 669, 1197), 4047: (1936, 58, 1068), 4866: (1280, 18, 941),
                 5074: (1280, 18, 941), 5312: (751, -15, 940), 6975: (396, -37, 940),
                 7130: (396, -37, 940), 7899: (210, -295, 1132), 8315: (79, -295, 1132),
                 9560: (79, -295, 1132), 9889: (145, -855, 1132), 10417: (182, -967, 1196),
                 10646: (348, -896, 1132), 10954: (705, -899, 1177), 11369: (725, -1228, 1132),
                 11944: (59, -1218, 1133), 12102: (57, -1439, 1135), 12479: (641, -1440, 941),
                 12768: (874, -1440, 941), 13308: (1054, -1693, 940), 13854: (1054, -1693, 940),
                 14182: (1051, -1990, 940), 14265: (1050, -2060, 940), 14384: (1050, -2060, 940)}
    states = {126: "CutMovingTo", 1285: "CutIdleing", 3303: "playeraiming", 4866: "playeraiming",
              5312: "CutIdleing", 6975: "playeraiming", 7899: "MountFinish", 10954: "MountFinish",
              12479: "playeraiming", 13308: "CutIdleing"}
    doors = {3303: (128, 0), 3718: (128, 44032), 4866: (55, 0), 5074: (55, 44032),
             12479: (56, 0), 12768: (56, 19456), 14182: (56, 0)}
    patrol = {8315: ("lookaround", (126, -815, 1110)), 9560: ("stateJump", (184, -841, 1174)),
              9889: ("patrol", (579, -895, 1111))}
    offset = 2124
    ticks = [offset + k for k in sorted(positions)]
    work, saved, samples = from_menu(
        binary, root, files, return_route(), ticks, ticks, offset + 14487,
        ("spellTrigger9", "spellTrigger8", "spellTrigger0", "spellTrigger7"), (70, 3, 217, -1),
        pawn="InvisibleHarry save0.InvisibleHarry0", map_metadata=b"\x0cLEV4_SNEAK2\0")
    cloak_save(work)
    for tick, actors in samples.items():
        step = tick - offset
        player_at(work, step, actors, positions, states, pawn="InvisibleHarry0")
        if step in doors:
            number, yaw = doors[step]
            if actors[f"save0.Mover{number}"]["rotation"][1] % 65536 != yaw:
                raise RuntimeError(f"Wrong return door at {step} in {work}")
        if step in (1285, 2973):
            expected = "CutMovingTo" if step == 1285 else "CutIdle"
            if any(actors[f"save0.{name}"]["state"] != expected for name in ("SneakFilch0", "SneakNorris0")):
                raise RuntimeError(f"Wrong bridge patrol at {step} in {work}")
        if step in (6975, 7130, 9889):
            if actors["save0.Mover134"]["rotation"][0] != (0 if step == 6975 else 8832):
                raise RuntimeError(f"Wrong second bookcase at {step} in {work}")
        if step in patrol:
            cat = actors["save0.SneakNorris1"]
            if (cat["state"], xyz(cat)) != patrol[step]:
                raise RuntimeError(f"Wrong cat patrol at {step} in {work}")
        if ("save0.savepoint3" in actors) != (step < 14265):
            raise RuntimeError(f"Wrong fourth book at {step} in {work}")
    return saved
