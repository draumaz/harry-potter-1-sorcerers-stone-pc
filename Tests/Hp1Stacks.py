"""Cross the cloak patrols between the first and second HP1 stealth books."""

from Hp1Flipendo import from_menu
from Hp1Potions import player_at, xyz
from Hp1Sneak import cloak_save


def second_book(binary, root, files):
    # Wait for the stair scene, unlock the door and cross to the first plate.
    stairs = ("idle 32\nhold Left 85\nidle 26\nhold Up 148\nidle 725\nhold Up 199\nidle 42\n"
              "hold LeftMouse 61\nidle 132\nhold Up 103\nidle 232\nhold Left 43\nidle 28\n"
              "hold Up 133\nidle 55\nhold Right 43\nidle 26\nhold Up 63\nidle 30\nhold Left 43\n"
              "idle 25\nhold LeftMouse 61\n")
    # Hide in the recess while the guard turns back. Step out after he
    # passes, cast at the opposite plate and wait for the return patrol.
    crossing = ("idle 1070\nhold Up 43\nidle 1010\nhold Down 66\nidle 28\nhold Right 43\n"
                "idle 24\nhold Up 92\nidle 332\nhold Up 76\nidle 42\nhold Right 43\nidle 24\n"
                "hold Up 46\nidle 46\nhold Right 12\nidle 26\nhold LeftMouse 61\nidle 630\n")
    # Leave through the open door and approach the book after the scene.
    exit_route = ("hold Left 55\nidle 24\nhold Up 112\nidle 46\nhold Left 43\nidle 26\n"
                  "hold Up 174\nidle 486\nhold Left 5\nidle 25\nhold Up 117\nidle 248\n")
    offset = 2124
    positions = {126: (-20, -938, -84), 1169: (358, -933, -25), 1453: (980, -926, 173),
                 1690: (1087, -925, 173), 1982: (1305, -922, 173), 2224: (1306, -1347, 173),
                 2575: (1498, -1345, 173), 2614: (1498, -1345, 172), 3052: (1498, -1345, 172),
                 4111: (1499, -1470, 172), 4975: (1786, -1307, 172), 5388: (2021, -1304, 172),
                 5615: (2019, -1169, 172), 5749: (2019, -1169, 172), 5883: (2019, -1169, 172),
                 6259: (2019, -1169, 172), 6498: (2373, -1165, 172), 6687: (2374, -1391, 172),
                 7089: (2374, -1391, 172), 7223: (2374, -1391, 172), 7366: (2319, -1693, 172),
                 7383: (2310, -1745, 172), 7665: (2308, -1757, 172)}
    states = {1169: "CutIdleing", 1453: "playeraiming", 2575: "playeraiming", 2614: "CutIdleing",
              5615: "playeraiming", 5749: "CutIdleing", 6687: "CutIdleing", 7089: "CutIdleing"}
    guards = {1982: ("patrol", 1325), 2614: ("RuningToStation", 1877), 3052: ("patrol", 2167),
              4111: ("patrol", 1357), 4975: ("patrol", 1980), 5749: ("RuningToStation", 2089),
              5883: ("lookaround", 2173), 6259: ("patrol", 2132), 6687: ("Dormant", 832)}
    rotation = {1690: (10, 21504), 2224: (10, 0), 2575: (4, 47789), 2614: (4, 32768),
                5615: (23, 32768), 5749: (23, 0), 5883: (11, 21504), 6687: (11, 16632),
                7089: (25, 26112), 7223: (25, 32768), 7665: (11, 0)}
    ticks = [offset + step for step in sorted(positions)]
    work, saved, samples = from_menu(
        binary, root, files, stairs + crossing + exit_route, ticks, ticks, offset + 7719,
        ("spellTrigger11", "spellTrigger0", "spellTrigger1"), (64, 3, 217, -1),
        pawn="InvisibleHarry save0.InvisibleHarry0", map_metadata=b"\x0bLEV4_SNEAK\0", same_info=True)
    cloak_save(work)
    for tick, actors in samples.items():
        step = tick - offset
        player_at(work, step, actors, positions, states, pawn="InvisibleHarry0")
        guard = actors["save0.SneakFilch1"]
        if step in guards and (guard["state"], xyz(guard)[0]) != guards[step]:
            raise RuntimeError(f"Wrong second patrol at {step} in {work}")
        if step in rotation:
            mover, angle = rotation[step]
            if actors[f"save0.Mover{mover}"]["rotation"][1] % 65536 != angle:
                raise RuntimeError(f"Wrong library mover at {step} in {work}")
        bar = -1120 if step < 2614 else -1162 if step == 2614 else -1264
        if (xyz(actors["save0.Mover5"])[1] != bar or "save0.savepoint0" in actors
                or ("save0.savepoint1" in actors) != (step < 7383)):
            raise RuntimeError(f"Wrong bar or book at {step} in {work}")
    return saved
