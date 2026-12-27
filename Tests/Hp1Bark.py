"""Follow the HP1 Potions slot through the gnome and levitation rooms."""

import sys
from pathlib import Path

from Hp1Flipendo import from_menu
from Hp1Potions import dungeon_save, player_at, xyz
from Hp1Stones import baron_approach, stones


def dungeon_route():
    # Keep moving after the ghost enters the corridor.
    wind = ("idle 161\nhold Left 24\nidle 7\nhold Up 65\nidle 17\nhold Right 24\nidle 12\n"
            "hold Up 211\nidle 43\nhold Right 43\nidle 21\nhold Up 316\n")
    # Check the impact separately from the target lock. The second cast
    # selects a gnome behind the statue. It reaches the player before
    # the later cast stuns it in the open.
    battle = ("idle 87\nhold Right 14\nidle 14\naxis MouseY -17\nidle 31\nhold LeftMouse 43\n"
              "idle 68\nhold Right 10\nidle 13\naxis MouseY -1\nidle 18\nhold LeftMouse 43\n"
              "idle 65\nhold Left 30\nidle 134\nhold LeftMouse 45\nidle 80\nhold Right 49\n"
              "idle 19\nhold Up 108\nidle 10\nhold Right 10\nidle 12\naxis MouseY -12\nidle 15\n"
              "hold LeftMouse 35\nidle 91\nhold Left 48\nidle 13\naxis MouseY -12\nidle 19\n"
              "hold LeftMouse 44\nidle 89\nhold Left 1\nidle 15\naxis MouseY -5\nidle 14\n"
              "hold LeftMouse 41\nidle 218\nhold Right 3\nidle 47\nhold LeftMouse 40\nidle 503\n"
              "hold Left 3\nidle 19\n")
    bark = ("hold Up 170\nidle 23\nhold Left 17\nidle 19\nhold Up 110\nidle 22\nhold Right 13\n"
            "idle 19\nhold Up 154\nidle 324\n")
    # Exchange the blocks between the two cages and the exit switch.
    first = ("hold Right 16\nidle 23\naxis MouseY -6\nidle 24\nhold LeftMouse 178\nidle 205\n"
             "hold Left 104\nidle 25\nhold Down 67\nidle 85\npress LeftMouse\nidle 253\n")
    second = ("hold Right 24\nidle 22\nhold Up 87\nidle 16\nhold Left 57\nidle 19\n"
              "axis MouseY -5\nidle 23\nhold LeftMouse 172\nidle 194\nhold Right 73\nidle 17\n"
              "hold Down 52\nidle 71\npress LeftMouse\nidle 205\n")
    third = ("hold Left 15\nidle 16\nhold Up 63\nidle 27\nhold Left 52\nidle 21\n"
             "axis MouseY -9\nidle 16\nhold LeftMouse 179\nidle 192\nhold Down 21\nidle 29\n"
             "hold Right 246\nidle 48\npress LeftMouse\nidle 249\n")
    leave = "hold Left 18\nidle 27\nhold Up 203\nidle 1633\n"
    return baron_approach() + wind + battle + bark + first + second + third + leave


def check_ingredients(work, stars, *, mucus=False, dittany=False, pawn="Harry0", points=220):
    values = dungeon_save(work, stars, pawn=pawn, points=points)
    expected = {"bHasMoly": True, "bHasBark": True, "bHasMucus": mucus, "bHasDittany": dittany}
    for name, present in expected.items():
        if values.get((name, 0)) is not present:
            raise RuntimeError(f"Wrong saved ingredient {name} in {work}")


def second_ingredient(binary, root, files):
    offset = 2124
    positions = {126: (-1406, -1703, -916), 752: (-2748, -1752, -916),
                 1316: (-3033, -1656, -916), 1752: (-2927, -1557, -916),
                 1999: (-2927, -1046, -916), 2515: (-3941, -1043, -787),
                 3337: (-3938, -1387, -787), 4409: (-3941, -1391, -788),
                 4844: (-4476, -1469, -820), 4985: (-4776, -1314, -788),
                 5063: (-4923, -1314, -766), 5114: (-5091, -1314, -774),
                 5257: (-5264, -1313, -787), 7699: (-5540, -1121, -787),
                 8849: (-5530, -804, -787), 8980: (-5505, -518, -679)}
    states = {1316: "CutIdleing", 1662: "PlayerWalking", 3337: "Hit",
              4246: "CutIdleing", 4350: "CutIdleing", 8922: "CutMovingTo", 8980: "CutMovingTo"}
    states.update(dict.fromkeys((2605, 2766, 3010, 3370, 3566, 3771, 4058, 5634, 6733, 7792),
                                "playeraiming"))
    states.update(dict.fromkeys((5829, 7043, 7998), "wingspell"))
    impacts = {2665: 1, 3082: 0, 3442: 2, 3648: 3, 3802: 5, 4109: 4}
    stuns = {2766: 1, 3196: 0, 3566: 2, 3771: 3, 3978: 5, 4246: 4}
    names = ("tut1gnome0", "tut1gnome1", "tut1gnome2", "tut1gnome3", "tut1gnome4", "Tut1Gnome5")
    # Both gates must stay shut until the last stun.
    gate = {2515: (-768, -736), 4109: (-768, -736), 4246: (-752, -718),
            4302: (-632, -583), 4350: (-576, -520)}
    bark_door = {5063: -736, 5114: -685, 5153: -583, 5195: -520}
    blocks = {5829: (0, -5511, -1474, -700), 6182: (0, -5381, -1169, -676),
              6437: (0, -5382, -1174, -790), 7043: (1, -5327, -955, -667),
              7296: (1, -5623, -1187, -667), 7573: (1, -5627, -1192, -790),
              7998: (0, -5382, -1174, -676), 8310: (0, -5500, -957, -676),
              8524: (0, -5712, -892, -757)}
    # Each pressure plate controls its own cage or door.
    switches = {5634: (-816, -688, -800, -688, -784, -736),
                6437: (-840, -448, -800, -688, -784, -736),
                7573: (-840, -448, -824, -448, -784, -736),
                8126: (-816, -688, -824, -448, -784, -736),
                8524: (-816, -688, -824, -448, -808, -734),
                8655: (-816, -688, -824, -448, -808, -520)}
    arrived = {9068, 9160, 10455, 10667}
    steps = (positions.keys() | states.keys() | impacts.keys() | stuns.keys() | gate.keys()
             | bark_door.keys() | blocks.keys() | switches.keys() | arrived | {789, 2833, 3290})
    ticks = [offset + step for step in sorted(steps)]
    targets = (*(names[i] for i in (1, 3, 0, 2, 3, 5, 4)),
               "WingardiumBlock0", *([None] * 22), "WingardiumBlock1", *([None] * 16),
               "WingardiumBlock0", *([None] * 26))
    work, saved, samples = from_menu(
        binary, root, files, dungeon_route(), ticks, ticks, offset + 10670, targets,
        (0, 2, 220, -1), pawn="Harry save0.Harry1", progress_frames=6,
        map_metadata=b"\x0eLEV3_DUNGEONB\0")
    check_ingredients(work, 2)
    for tick, actors in samples.items():
        step = tick - offset
        if step in arrived:
            player = actors["Lev3_DungeonB.Harry0"]
            if (any(key.startswith("save0.") for key in actors)
                    or player["state"] != "PlayerWalking" or xyz(player) != (-5503, -715, -676)):
                raise RuntimeError(f"Unexpected second dungeon arrival at {tick} in {work}")
            continue
        player_at(work, step, actors, positions, states)
        if (("save0.Star2" in actors) != (step < 789)
                or (step == 752 and actors["save0.Star2"]["state"] != "pickupstar")
                or "save0.Star3" in actors or "save0.savepoint3" in actors
                or ("save0.WiggentreeBark0" in actors) != (step < 5114)):
            raise RuntimeError(f"Wrong star, book or bark at {step} in {work}")
        if step == 1752 and actors["save0.BloodyBaron0"]["state"] != "patrol":
            raise RuntimeError(f"Inactive ghost in {work}")
        gnomes = [actors["save0." + name]["state"] for name in names]
        if (step in impacts and gnomes[impacts[step]] != "knockback"
                or step in stuns and gnomes[stuns[step]] != "stunned"
                or step == 2833 and gnomes[3] != "waitforAttack"
                or step == 3290 and gnomes[3] != "attackHarry"
                or step == 3337 and gnomes[3] != "PickupBeans"
                or step == 4246 and gnomes != ["stunned"] * 6):
            raise RuntimeError(f"Wrong gnome response at {step} in {work}")

        def heights(*indices):
            return tuple(xyz(actors[f"save0.Mover{i}"])[2] for i in indices)

        if (step in gate and heights(29, 52) != gate[step]
                or step in bark_door and heights(13) != (bark_door[step],)
                or step in switches and heights(11, 14, 23, 28, 31, 53) != switches[step]):
            raise RuntimeError(f"Wrong door or plate at {step} in {work}")
        if step in blocks:
            block, x, y, z = blocks[step]
            if xyz(actors[f"save0.WingardiumBlock{block}"]) != (x, y, z):
                raise RuntimeError(f"Missed block {block} at {step} in {work}")
    return saved


def bark(binary, root):
    return second_ingredient(binary, root, stones(binary, root))


if __name__ == "__main__":
    bark(*map(Path, sys.argv[1:]))
