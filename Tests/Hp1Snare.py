"""Clear Devil's Snare in Lev5_Snare and verify the arrival save in Lev5_FlyKeys."""

from Hp1Campaign import checkpoints
from Hp1Flipendo import from_menu
from Hp1Potions import player_at, xyz


def check_broom_save(work):
    from smoke_maps import _read_package
    from spell_interaction_audit import active_exports, overrides

    path, = (work / "Home").rglob("Save/Save0.usa")
    raw, package = _read_package(path, path.name, hp1=True)
    player, = (e for e in active_exports(raw, package, path.name)
               if e["class_path"].casefold() == "harrypotter.broomharry")
    values = overrides(raw, package, path.name, player, hp1_save=True)
    expected = {
        ("numBeans", 0): 49,
        ("numStars", 0): 3,
        ("numHousePointsHarry", 0): 217,
        ("numHousePointsGryffindor", 0): 217,
        ("bHasMoly", 0): True,
        ("bHasBark", 0): True,
        ("bHasMucus", 0): True,
        ("bHasDittany", 0): True,
    }
    for key, want in expected.items():
        if values.get(key) != want:
            raise RuntimeError(f"Unexpected saved {key[0]}={values.get(key)!r} in {work}")


def snare(binary, root, files):
    # Pitch up into the arena, release DevilKidHead0 from x=-50 (16 casts),
    # then strafe right and release DevilKidHead1 (21 casts).
    route = (
        "idle 1400\naxis MouseY 12\nidle 10\nhold Left 72\nidle 10\n"
        + "hold LeftMouse 60\nidle 48\n" * 16
        + "hold Right 79\nidle 10\n"
        + "hold LeftMouse 60\nidle 48\n" * 21
        + "idle 3000\n"
    )
    snare_positions = {
        1400: (192, 561, -448),
        1700: (-50, 561, -440),
        2150: (-50, 561, -440),
        2450: (-50, 561, -440),
        2750: (-50, 561, -440),
        3050: (-50, 561, -440),
        3400: (-50, 561, -440),
        3600: (242, 561, -448),
        3800: (257, 559, -448),
        4000: (257, 559, -448),
        4400: (257, 559, -448),
        4600: (257, 561, -448),
        4800: (257, 561, -448),
        5000: (1346, -190, 50),
    }
    snare_states = {
        1400: "PlayerWalking",
        1700: "playeraiming",
        2150: "playeraiming",
        2450: "playeraiming",
        2750: "playeraiming",
        3050: "playeraiming",
        3400: "playeraiming",
        3600: "Hit",
        3800: "playeraiming",
        4000: "playeraiming",
        4400: "playeraiming",
        4600: "Hit",
        4800: "playeraiming",
        5000: "CutIdleing",
    }
    kid_anims = {
        1400: ("idle1", "idle1"),
        2150: ("Idle2", "idle1"),
        2450: ("idle4", "idle1"),
        2750: ("idle5", "idle1"),
        3050: ("idle6", "idle1"),
        4000: ("idle6", "idle3"),
        4400: ("idle6", "idle5"),
        5000: ("idle6", "idle6"),
    }
    landing = {
        6000: ("CutIdleing", (7082, -418, -46), "GameIntro3"),
        6400: ("CutAnimating", (-2465, -397, 45), "GameIntro3"),
        6800: ("PlayerWalking", (-2173, -1072, 44), "GamePlay"),
        8200: ("PlayerWalking", (-1543, -300, 44), "GamePlay"),
    }
    targets = (
        "DevilsSnareHead0", "DevilsSnareHead3", "DevilsSnareHead0", "DevilKidHead0",
        "DevilsSnareHead3", "DevilsSnareHead0", "DevilKidHead0", "DevilKidHead0",
        "DevilsSnareHead0", "DevilKidHead0", "DevilsSnareHead0", "Target12",
        "DevilsSnareHead3", "Target14", "Target15", "DevilsSnareHead3",
        "DevilKidHead1", "DevilKidHead1", "DevilsSnareHead2", "DevilsSnareHead3",
        "DevilKidHead1", "DevilKidHead1", "DevilsSnareHead1", "DevilsSnareHead4",
        "DevilKidHead1",
    )
    offset = 2124
    ticks = [offset + k for k in sorted(snare_positions.keys() | landing.keys())]
    work, saved, samples = from_menu(
        binary, root, files, route, ticks, ticks, offset + 8300, targets, (49, 3, 217, -1),
        map_metadata=b"\rLEV5_FLYKEYS\0", progress_frames=3,
        pawn="BroomHarry Lev5_FlyKeys.BroomHarry0")
    check_broom_save(work)
    anim_by_tick = {
        row["tick"] - offset: {
            item["id"].split(".")[-1]: item["sequence"]
            for item in row["animation"]["value"]
            if "SausageRollKidOnAStick" in item["id"]
        }
        for row in checkpoints(work, ticks)
    }
    for tick, actors in samples.items():
        step = tick - offset
        if step in landing:
            if any(key.startswith("save0.") for key in actors):
                raise RuntimeError(f"Stale Devil's Snare actors in Lev5_FlyKeys at {step} in {work}")
            want_state, want_pos, want_ref = landing[step]
            broom = actors["Lev5_FlyKeys.BroomHarry0"]
            ref = actors["Lev5_FlyKeys.FlyingKeyReferee0"]
            if (broom["state"], xyz(broom), ref["state"]) != (want_state, want_pos, want_ref):
                raise RuntimeError(
                    f"Unexpected Lev5_FlyKeys arrival {(broom['state'], xyz(broom), ref['state'])} "
                    f"at {step} in {work}")
            continue
        player_at(work, step, actors, snare_positions, snare_states, pawn="Harry0")
        if step in kid_anims:
            got = (anim_by_tick[step]["SausageRollKidOnAStick0"],
                   anim_by_tick[step]["SausageRollKidOnAStick1"])
            if got != kid_anims[step]:
                raise RuntimeError(f"Unexpected SausageRollKid anims {got} at {step} in {work}")
    return saved
