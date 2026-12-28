"""Reach the Fluffy save book in Lev5_fluffy from the cloak-exit checkpoint."""

from Hp1Bark import check_ingredients
from Hp1Flipendo import from_menu
from Hp1Potions import player_at, xyz


def fluffy_book(binary, root, files):
    # Wait through Fluffy's intro sequence, then turn slightly left into the save book.
    route = "idle 6033\nhold Left 6\nidle 27\nhold Up 155\nidle 351\n"
    positions = {
        126: (2082, -871, 108),
        220: (2082, -871, 108),
        2508: (2082, -871, 108),
        2677: (1705, -955, 108),
        4116: (925, -951, 108),
        4261: (771, -1038, 108),
        4922: (3286, 4625, 44),
        5506: (3276, 4517, 44),
        5682: (3555, 4099, 45),
        5812: (3555, 4099, 44),
        6000: (3555, 4099, 44),
        6216: (3555, 4099, 44),
        6308: (3523, 3974, 44),
        6370: (3468, 3759, 44),
        6401: (3440, 3651, 44),
        6457: (3423, 3585, 60),
        6537: (3423, 3585, 60),
        6854: (3423, 3585, 60),
    }
    states = {
        126: "CutIdleing",
        220: "CutIdleing",
        2508: "CutIdleing",
        2677: "CutIdleing",
        4116: "CutIdleing",
        4261: "CutIdleing",
        4922: "None",
        5506: "CutMovingTo",
        5682: "CutMovingTo",
        5812: "None",
        6000: "PlayerWalking",
        6216: "PlayerWalking",
        6308: "PlayerWalking",
        6370: "PlayerWalking",
        6401: "PlayerWalking",
        6457: "PlayerWalking",
        6537: "PlayerWalking",
        6854: "PlayerWalking",
    }
    offset = 2124
    ticks = [offset + k for k in sorted(positions)]
    work, saved, samples = from_menu(
        binary, root, files, route, ticks, ticks, offset + 6857, (), (49, 3, 217, -1),
        map_metadata=b"\x0cLEV5_FLUFFY\0", progress_frames=2,
        pawn="HarryL502 save0.HarryL0", same_info=True)
    check_ingredients(work, 3, mucus=True, dittany=True, pawn="HarryL0", points=217)
    for tick, actors in samples.items():
        step = tick - offset
        player_at(work, step, actors, positions, states, pawn="HarryL0")
        expected_fluffy = ("attacking", ("stateAttack", "awake", "awake")) if step in (126, 220) else (
            "awake", ("awake", "awake", "awake"))
        fluffy_state = actors["save0.fluffy0"]["state"]
        head_states = tuple(actors[f"save0.FluffyHead{side}0"]["state"] for side in ("L", "M", "R"))
        if (fluffy_state, head_states) != expected_fluffy:
            raise RuntimeError(f"Unexpected Fluffy state {(fluffy_state, head_states)} at {step} in {work}")
        if ("save0.savepoint0" in actors) != (step < 6457):
            raise RuntimeError(f"Unexpected Fluffy save book presence at {step} in {work}")
    return saved


def fluffy_fight(binary, root, files):
    # Enter the Fluffy chamber, wait for the cutscene, and play the flute in R -> M -> L order.
    route = (
        "hold Right 21\nidle 23\nhold Up 81\nidle 23\nhold Left 14\nidle 24\n"
        "hold Up 241\nidle 1972\nhold Up 146\nidle 27\nhold Left 43\nidle 25\n"
        "hold Up 571\nidle 2427\nhold Up 36\nidle 20\nhold Left 19\nidle 20\n"
        "axis MouseY 2\nidle 19\nhold LeftMouse 942\nidle 10\nhold Right 22\nidle 14\n"
        "hold LeftMouse 600\nidle 9\nhold Right 21\nidle 12\nhold LeftMouse 450\nidle 3100\n"
    )
    fluffy_positions = {
        126: (3440, 3648, 44),
        6000: (1072, 2185, 12),
        6800: (1072, 2185, 12),
        6882: (1072, 2185, 12),
        6960: (1071, 2108, 12),
        7120: (1071, 2108, 12),
        7200: (1071, 2108, 12),
        7520: (1071, 2108, 12),
        7568: (1071, 2080, 12),
        7600: (1071, 2035, 12),
        7680: (1071, 2035, 12),
        7760: (1071, 2035, 12),
        7840: (1071, 2035, 12),
        8000: (1071, 2035, 12),
        8080: (1071, 2035, 12),
        8160: (916, 2164, 12),
        8254: (916, 2164, 12),
        9800: (799, 2116, -217),
    }
    fluffy_states = {
        126: "PlayerWalking",
        6000: "fluteplay",
        6800: "fluteplay",
        6882: "fluteplay",
        6960: "fluteplay",
        7120: "fluteplay",
        7200: "fluteplay",
        7520: "fluteplay",
        7568: "PlayerWalking",
        7600: "fluteplay",
        7680: "fluteplay",
        7760: "fluteplay",
        7840: "fluteplay",
        8000: "fluteplay",
        8080: "PlayerWalking",
        8160: "CutMovingTo",
        8254: "None",
        9800: "CutIdleing",
    }
    head_expectations = {
        126: ("awake", ("awake", "awake", "awake")),
        6000: ("awake", ("awake", "awake", "awake")),
        6800: ("awake", ("awake", "awake", "listening")),
        6882: ("awake", ("awake", "awake", "fall_asleep")),
        7120: ("attacking", ("awake", "stateAttack", "fall_asleep")),
        7200: ("awake", ("awake", "listening", "fall_asleep")),
        7520: ("awake", ("awake", "fall_asleep", "fall_asleep")),
        7600: ("attacking", ("stateAttack", "fall_asleep", "fall_asleep")),
        7760: ("awake", ("listening", "fall_asleep", "fall_asleep")),
        7840: ("asleep", ("all_asleep", "all_asleep", "all_asleep")),
        8254: ("asleep", ("all_asleep", "all_asleep", "all_asleep")),
        9800: ("asleep", ("all_asleep", "all_asleep", "all_asleep")),
    }
    landing_positions = {
        10000: (1344, -192, 44),
        11000: (1344, -192, 44),
        11100: (192, 561, -448),
        11195: (192, 561, -448),
    }
    landing_states = {
        10000: "CutIdleing",
        11000: "CutIdleing",
        11100: "CutTurningTo",
        11195: "PlayerWalking",
    }
    offset = 2124
    ticks = [offset + k for k in sorted(fluffy_positions.keys() | landing_positions.keys())]
    work, saved, samples = from_menu(
        binary, root, files, route, ticks, ticks, offset + 11200, (), (49, 3, 217, -1),
        map_metadata=b"\x0bLEV5_SNARE\0", progress_frames=6,
        pawn="Harry Lev5_Snare.Harry0")
    check_ingredients(work, 3, mucus=True, dittany=True, pawn="Harry0", points=217)
    for tick, actors in samples.items():
        step = tick - offset
        if step in landing_positions:
            if any(key.startswith("save0.") for key in actors):
                raise RuntimeError(f"Stale Fluffy actors left in Lev5_Snare at {step} in {work}")
            player = actors["Lev5_Snare.Harry0"]
            if xyz(player) != landing_positions[step] or player["state"] != landing_states[step]:
                raise RuntimeError(f"Wrong landing after Fluffy at {step} in {work}")
            continue
        player_at(work, step, actors, fluffy_positions, fluffy_states, pawn="HarryL0")
        if step in head_expectations:
            fluffy_state = actors["save0.fluffy0"]["state"]
            head_states = tuple(actors[f"save0.FluffyHead{side}0"]["state"] for side in ("L", "M", "R"))
            if (fluffy_state, head_states) != head_expectations[step]:
                raise RuntimeError(f"Unexpected Fluffy state {(fluffy_state, head_states)} at {step} in {work}")
    return saved
