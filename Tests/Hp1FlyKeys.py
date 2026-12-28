"""Catch the winged key in Lev5_FlyKeys and verify arrival in Lev5_Chess."""

from Hp1Flipendo import from_menu
from Hp1Potions import xyz


def fly_keys():
    # Boost along the outer ring to fill the pursuit meter, dive to track the
    # key's drop at step 2100, pull up at 2145 into GameCatch, then tap Ctrl
    # (Jump) at step 2298 when the hand overlaps the key.
    offset = 2124
    return {
        offset + 910: {"A", "Up"},
        offset + 946: {"A"},
        offset + 1070: {"A", "Right"},
        offset + 1112: {"A"},
        offset + 1720: {"A", "Right"},
        offset + 1755: {"A"},
        offset + 1765: {"Right"},
        offset + 1835: {"A"},
        offset + 1955: {"A", "Right", "Up"},
        offset + 1983: {"A", "Up"},
        offset + 1995: {"A"},
        offset + 2065: {"A", "Down"},
        offset + 2100: {"Down"},
        offset + 2120: {"A", "Down", "Right"},
        offset + 2134: {"A", "Down"},
        offset + 2145: {"A", "Up"},
        offset + 2205: {"A"},
        offset + 2265: {"A"},
        offset + 2270: set(),
        offset + 2390: {"Ctrl"},
        offset + 2391: set(),
    }


def check_chess_save(work, *, points=217):
    from smoke_maps import _read_package
    from spell_interaction_audit import active_exports, overrides

    path, = (work / "Home").rglob("Save/Save0.usa")
    raw, package = _read_package(path, path.name, hp1=True)
    player, = (e for e in active_exports(raw, package, path.name)
               if e["class_path"].casefold() == "harrypotter.harry")
    values = overrides(raw, package, path.name, player, hp1_save=True)
    expected = {
        ("numBeans", 0): 49,
        ("numStars", 0): 3,
        ("numHousePointsHarry", 0): points,
        ("numHousePointsGryffindor", 0): points,
        ("bHasMoly", 0): True,
        ("bHasBark", 0): True,
        ("bHasMucus", 0): True,
        ("bHasDittany", 0): True,
    }
    for key, want in expected.items():
        if values.get(key) != want:
            raise RuntimeError(f"Unexpected saved {key[0]}={values.get(key)!r} in {work}")


def flykeys(binary, root, files):
    flight = {
        2255: ("GamePlay", "PlayerWalking", (2195, 1012, 517), (2188, 1081, 385)),
        2265: ("GamePlay", "PlayerWalking", (2159, 1124, 532), (2172, 1172, 397)),
        2275: ("GameCatch", "Pursue", (2129, 1224, 540), (2151, 1263, 403)),
        2385: ("GameCatch", "Pursue", (1554, 1827, 323), (1438, 1894, 281)),
        2395: ("GameWon", "Catching", (1473, 1869, 310), (1391, 1922, 270)),
        2440: ("GameWon", "Catching", (1332, 1941, 277), (1309, 1966, 289)),
        2800: ("GameWon", "Catching", (1527, 2488, 241), (1511, 2494, 275)),
        3600: ("GameWon", "Catching", (1603, 2689, 166), (1588, 2695, 200)),
    }
    arrival = {
        3900: ("CutIdleing", (-384, 5675, -596)),
        4200: ("CutIdleing", (-330, 5375, -596)),
        4700: ("PlayerWalking", (-330, 5375, -596)),
        5299: ("PlayerWalking", (-330, 5375, -596)),
    }
    offset = 2124
    ticks = [offset + k for k in sorted(flight.keys() | arrival.keys())]
    work, saved, samples = from_menu(
        binary, root, files, "idle 5300\n", ticks, ticks, offset + 5300, (),
        (49, 3, 217, -1), keys=fly_keys(), map_metadata=b"\x0bLEV5_CHESS\0",
        progress_frames=3, pawn="Harry Lev5_Chess.Harry0")
    check_chess_save(work)
    for tick, actors in samples.items():
        step = tick - offset
        if step in flight:
            want_ref, want_state, want_bh, want_fk = flight[step]
            ref = actors["save0.FlyingKeyReferee0"]["state"]
            bh = actors["save0.BroomHarry0"]
            fk = actors["save0.FlyingKey0"]
            got = (ref, bh["state"], xyz(bh), xyz(fk))
            if got != (want_ref, want_state, want_bh, want_fk):
                raise RuntimeError(f"Unexpected Lev5_FlyKeys state {got} at {step} in {work}")
            continue
        if any(key.startswith("save0.") for key in actors):
            raise RuntimeError(f"Stale Flying Keys actors in Lev5_Chess at {step} in {work}")
        player = actors["Lev5_Chess.Harry0"]
        got = (player["state"], xyz(player))
        if got != arrival[step]:
            raise RuntimeError(f"Unexpected Lev5_Chess arrival {got} at {step} in {work}")
    return saved
