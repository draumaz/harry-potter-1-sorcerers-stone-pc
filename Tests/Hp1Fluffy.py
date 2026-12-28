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
    # Enter the Fluffy chamber, wait for the cutscene, and play the flute in L -> M -> R order
    # (matching the 20s / 9s / 4s per-head sleep timers).
    route = (
        "hold Right 21\nidle 23\nhold Up 81\nidle 23\nhold Left 14\nidle 24\n"
        "hold Up 241\nidle 1972\nhold Up 146\nidle 27\nhold Left 43\nidle 25\n"
        "hold Up 571\nidle 2427\nhold Up 36\nidle 20\nhold Right 24\nidle 20\n"
        "axis MouseY 2\nidle 19\nhold LeftMouse 1200\nidle 10\nhold Left 21\nidle 14\n"
        "hold LeftMouse 620\nidle 9\nhold Left 22\nidle 12\nhold LeftMouse 450\nidle 3200\n"
    )
    fluffy_positions = {
        126: (3440, 3648, 44),
        6000: (1071, 2028, 12),
        6600: (1071, 2028, 12),
        7000: (1071, 2028, 12),
        7200: (1071, 2098, 12),
        7400: (1071, 2102, 12),
        7700: (1071, 2102, 12),
        7900: (1072, 2178, 12),
        8000: (1072, 2178, 12),
        8100: (1072, 2178, 12),
        8200: (1072, 2178, 12),
        8400: (1072, 2178, 12),
        8600: (916, 2164, 12),
        10000: (799, 2116, -217),
    }
    fluffy_states = {
        126: "PlayerWalking",
        6000: "fluteplay",
        6600: "fluteplay",
        7000: "fluteplay",
        7200: "PlayerWalking",
        7400: "fluteplay",
        7700: "fluteplay",
        7900: "fluteplay",
        8000: "fluteplay",
        8100: "fluteplay",
        8200: "fluteplay",
        8400: "PlayerWalking",
        8600: "None",
        10000: "CutIdleing",
    }
    head_expectations = {
        126: ("awake", ("awake", "awake", "awake")),
        6000: ("awake", ("awake", "awake", "awake")),
        6600: ("awake", ("listening", "awake", "awake")),
        7000: ("awake", ("fall_asleep", "awake", "awake")),
        7400: ("awake", ("fall_asleep", "listening", "awake")),
        7700: ("awake", ("fall_asleep", "fall_asleep", "awake")),
        8000: ("attacking", ("fall_asleep", "fall_asleep", "stateAttack")),
        8100: ("awake", ("fall_asleep", "fall_asleep", "listening")),
        8200: ("asleep", ("all_asleep", "all_asleep", "all_asleep")),
        8600: ("asleep", ("all_asleep", "all_asleep", "all_asleep")),
        10000: ("asleep", ("all_asleep", "all_asleep", "all_asleep")),
    }
    landing_positions = {
        10200: (1344, -192, 44),
        11200: (1344, -192, 44),
        11400: (192, 561, -448),
        11595: (192, 561, -448),
    }
    landing_states = {
        10200: "CutIdleing",
        11200: "CutIdleing",
        11400: "CutTurningTo",
        11595: "PlayerWalking",
    }
    offset = 2124
    ticks = [offset + k for k in sorted(fluffy_positions.keys() | landing_positions.keys())]
    work, saved, samples = from_menu(
        binary, root, files, route, ticks, ticks, offset + 11600, (), (49, 3, 217, -1),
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
