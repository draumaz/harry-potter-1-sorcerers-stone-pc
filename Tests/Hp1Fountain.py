"""Follow slot 0 through the greenhouse maze and fountain in the HP1 reference player."""

import sys
from pathlib import Path

from Hp1Flipendo import from_menu
from Hp1Vines import vines


# Each wilt has to outlast our passage around the corner. Follow the
# seventh plant with the wall switch that raises the gate to the star.
MAZE = ("idle 51\naxis MouseY -3\nidle 23\nhold LeftMouse 67\nidle 93\nhold Up 116\nidle 20\n"
        "hold Right 50\nidle 17\naxis MouseY -5\nidle 17\nhold LeftMouse 67\nidle 71\nhold Left 7\n"
        "idle 12\nhold Up 104\nidle 23\nhold Left 43\nidle 19\nhold Up 87\nidle 24\nhold Left 30\n"
        "idle 22\naxis MouseY -5\nidle 15\nhold LeftMouse 61\nidle 103\nhold Left 13\nidle 15\n"
        "hold LeftMouse 61\nidle 83\nhold Up 84\nidle 21\naxis MouseY -3\nidle 21\nhold LeftMouse 54\n"
        "idle 51\nhold Up 115\nidle 7\nhold Right 50\nidle 13\naxis MouseY -2\nidle 12\n"
        "hold LeftMouse 53\nidle 62\nhold Left 7\nidle 13\nhold Up 39\nidle 19\nhold Left 16\nidle 14\n"
        "hold LeftMouse 61\nidle 61\nhold Right 16\nidle 8\nhold Up 103\nidle 11\nhold Right 42\n"
        "idle 12\nhold LeftMouse 54\nidle 51\nhold Up 103\nidle 23\nhold Left 42\nidle 20\nhold Up 103\n"
        "idle 174\nhold Right 43\nidle 22\nhold Up 206\nidle 33\nhold Left 43\nidle 35\n")
PLANTS = {
    # Number, aim, wilt and recovery ticks in the order of the casts.
    15: (283, 389, 808),
    13: (657, 753, 1176),
    27: (1193, 1270, 1693),
    39: (1394, 1505, 1927),
    41: (1662, 1753, 2180),
    29: (1955, 2064, 2466),
    43: (2184, 2303, 2708),
}
MAZE_GATE = {2320: (16384, 192), 2633: (7152, 192), 2680: (49152, 197),
             2740: (49152, 373), 2794: (49152, 488)}


def check_maze(samples, offset, work):
    for number, (aim, wilt, recover) in PLANTS.items():
        name = f"save0.VenomousTent{number}"
        if samples[offset + aim]["save0.Harry0"]["state"] != "playeraiming":
            raise RuntimeError(f"Expected aim at {name} in {work}")
        for step, state in ((aim, "patrol"), (wilt, "stateWiltAndComeBack"), (recover, "patrol")):
            if samples[offset + step][name]["state"] != state:
                raise RuntimeError(f"Expected {name} in {state} at {offset + step} in {work}")
    for step, (angle, height) in MAZE_GATE.items():
        actors = samples[offset + step]
        if (actors["save0.Mover48"]["rotation"][1] % 65536 != angle
                or round(actors["save0.Mover52"]["location"][2] / 1024) != height):
            raise RuntimeError(f"Unexpected maze switch or gate at {offset + step} in {work}")
    if (samples[offset + 2794]["save0.Star2"]["state"] != "None"
            or samples[offset + 2893]["save0.Star2"]["state"] != "pickupstar"
            or "save0.Star2" in samples[offset + 2915]):
        raise RuntimeError(f"Failed to collect the sixth star in {work}")


def grounds_return(binary, root, files):
    # Open both channels on each side. Walk around the fountain,
    # through the paired gates and into the end-of-challenge scene.
    taps = ("idle 27\nhold Up 31\nidle 25\nhold Left 28\nidle 22\nhold LeftMouse 64\nidle 257\n"
            "hold Right 14\nidle 24\nhold LeftMouse 62\nidle 255\nhold Right 42\nidle 20\n"
            "hold LeftMouse 65\nidle 261\nhold Left 14\nidle 24\nhold LeftMouse 67\nidle 290\n")
    exit_path = ("hold Right 29\nidle 23\nhold Up 47\nidle 24\nhold Left 43\nidle 25\nhold Up 181\n"
                 "idle 26\nhold Left 43\nidle 25\nhold Up 45\nidle 26\nhold Right 43\nidle 23\n"
                 "hold Up 226\nidle 45\nhold Right 43\nidle 21\nhold Up 248\nidle 2470\n")
    offset = 2124
    rolls = {3460: (0, 0, 0, 0), 3705: (61998, 0, 0, 0), 3816: (49152, 0, 0, 0),
             4112: (49152, 50148, 0, 0), 4400: (49152, 49152, 0, 0),
             4700: (49152, 49152, 49152, 0), 4815: (49152, 49152, 49152, 65523),
             4889: (49152, 49152, 49152, 49152)}
    levels = {3460: (32, 80, 96), 3953: (37, 80, 96), 4112: (48, 80, 96),
              4334: (48, 84, 96), 4400: (48, 88, 96), 4700: (48, 88, 100),
              4768: (48, 88, 104)}
    doors = {(34, 35): {4889: (0, 0), 4963: (59374, 6162), 5000: (49152, 16384)},
             (36, 37): {5825: (32768, 32768), 6200: (32976, 32560), 6275: (49152, 16384)}}
    final = {5984: "PlayerWalking", 6200: "CutIdleing", 6275: "CutIdleing",
             6940: "CutMovingTo", 7059: "CutIdleing"}
    arrival = (7178, 8814)
    maze = {t for events in PLANTS.values() for t in events}
    steps = sorted(maze | MAZE_GATE.keys() | {2893, 2915} | rolls.keys() | levels.keys()
                   | doors[34, 35].keys() | doors[36, 37].keys() | final.keys() | set(arrival))
    targets = tuple(f"VenomousTent{n}" for n in PLANTS) + tuple(
        f"spellTrigger{n}" for n in (10, 5, 6, 7, 8))
    work, saved, samples = from_menu(
        binary, root, files, MAZE + taps + exit_path, [offset + t for t in steps],
        [offset + t for t in (389, 753, 1270, 1505, 1753, 2064, 2303, 2680, 2740, 2893,
                              3460, 3816, 4112, 4400, 4700, 4889, 5000, 6200, 6275, 6940,
                              7178, 8814)],
        offset + 8817, targets, (0, 0, 155, -1), progress_frames=6,
        map_metadata=b"\x10Lev2_HogFront_2\0")
    check_maze(samples, offset, work)
    for tick, actors in samples.items():
        step = tick - offset
        if step in rolls:
            angles = tuple(actors[f"save0.Mover{n}"]["rotation"][2] % 65536 for n in (2, 12, 56, 55))
            if angles != rolls[step]:
                raise RuntimeError(f"Unexpected paddle rolls {angles} at {tick} in {work}")
        if step in levels:
            heights = tuple(round(actors[f"save0.Mover{n}"]["location"][2] / 1024) for n in (59, 60, 61))
            if heights != levels[step]:
                raise RuntimeError(f"Unexpected fountain heights {heights} at {tick} in {work}")
        for pair, positions in doors.items():
            if step in positions:
                angles = tuple(actors[f"save0.Mover{n}"]["rotation"][1] % 65536 for n in pair)
                if angles != positions[step]:
                    raise RuntimeError(f"Unexpected angles {angles} for {pair} at {tick} in {work}")
        if step in final and actors["save0.Harry0"]["state"] != final[step]:
            raise RuntimeError(f"Expected {final[step]} at {tick} in {work}")
        if step in arrival:
            player = actors["Lev2_HogFront_2.Harry0"]
            if player["state"] != "PlayerWalking" or any(key.startswith("save0.") for key in actors):
                raise RuntimeError(f"Unexpected return to the grounds at {tick} in {work}")
    return saved


def fountain(binary, root):
    return grounds_return(binary, root, vines(binary, root))


if __name__ == "__main__":
    fountain(*map(Path, sys.argv[1:]))
