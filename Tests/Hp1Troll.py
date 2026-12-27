"""Reach the HP1 chase book through all nine running jumps."""

import sys
from pathlib import Path

from Hp1Bark import check_ingredients
from Hp1Dittany import dittany
from Hp1Flipendo import from_menu
from Hp1Potions import player_at, xyz


def chase_book(binary, root, files):
    route = ("idle 780\nhold Up 397\npress Ctrl\nhold Up 543\npress Ctrl\nhold Up 250\n"
             "press Ctrl\nhold Up 744\npress Ctrl\nhold Up 117\npress Ctrl\nhold Up 465\n"
             "press Ctrl\nhold Up 263\npress Ctrl\nhold Up 307\npress Ctrl\nhold Up 263\n"
             "press Ctrl\nhold Up 183\nidle 200\n")
    offset = 2124
    # Steer while running. Each row below checks takeoff, flight and landing.
    turns = {3350: {"Right"}, 3363: set(), 3590: {"Right"}, 3619: set(),
             3971: {"Right"}, 3987: set(), 4249: {"Left"}, 4279: set()}
    positions = {
        1238: (-2477, -2144, 44), 1272: (-2307, -2144, 44),
        1370: (-1817, -2144, 44), 1400: (-1671, -2144, 103), 1439: (-1478, -2144, 44),
        1916: (879, -2207, 44), 1946: (1025, -2207, 103), 1985: (1218, -2207, 44),
        2169: (2135, -2192, 92), 2199: (2281, -2192, 151), 2238: (2475, -2192, 44),
        2916: (5798, -2155, -212), 2946: (5944, -2155, -153), 2985: (6137, -2155, -212),
        3036: (6392, -2155, -212), 3066: (6538, -2155, -153), 3105: (6731, -2155, -212),
        3504: (8682, -2203, -468), 3528: (8798, -2203, -410), 3573: (9021, -2203, -468),
        3770: (9954, -2189, -468), 3793: (10065, -2189, -411), 3839: (10293, -2189, -468),
        4080: (11488, -2261, -468), 4116: (11664, -2261, -413), 4149: (11827, -2261, -468),
        4346: (12774, -2068, -468), 4374: (12910, -2065, -409), 4415: (13113, -2063, -468),
        4501: (13527, -2149, -468), 4509: (13566, -2153, -468), 4609: (13709, -2154, -468),
    }
    ticks = [offset + step for step in sorted(positions)]
    work, saved, samples = from_menu(
        binary, root, files, route, ticks, ticks, offset + 4616, (), (61, 3, 217, -1),
        keys={offset + k: v for k, v in turns.items()}, pawn="Harry save0.Harry1",
        map_metadata=b"\x0bLEV3_TROLL\0")
    check_ingredients(work, 3, mucus=True, dittany=True, pawn="Harry1", points=217)
    for tick, actors in samples.items():
        step = tick - offset
        player_at(work, step, actors, positions, {})
        enemy = actors["save0.BossTrollChase0"]
        if (xyz(enemy)[0] >= positions[step][0]
                or ("save0.savepoint1" in actors) != (step < 4509)):
            raise RuntimeError(f"Wrong pursuit or save book at {step} in {work}")
    return saved


def troll(binary, root):
    return chase_book(binary, root, dittany(binary, root))


if __name__ == "__main__":
    troll(*map(Path, sys.argv[1:]))
