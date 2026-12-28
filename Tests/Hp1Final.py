"""Play the final chambers through the original occupied slot."""

from Hp1Flipendo import from_menu
from Hp1FlyKeys import check_chess_save
from Hp1Potions import xyz


def final_book(binary, root, files, route, positions, book, collected, *, targets=(), extra=()):
    offset = 2124
    ticks = [offset + step for step in sorted(positions.keys() | set(extra))]
    work, saved, samples = from_menu(
        binary, root, files, route, ticks, ticks, ticks[-1] + 10, targets, (49, 3, 217, -1),
        pawn="Harry save0.Harry1", map_metadata=b"\x0bLEV5_FINAL\0", same_info=True)
    check_chess_save(work)
    records = {tick - offset: actors for tick, actors in samples.items()}
    for step, actors in records.items():
        if step in positions:
            player = actors["save0.Harry1"]
            if (player["state"], xyz(player)) != positions[step]:
                raise RuntimeError(f"Unexpected final chamber player at {step} in {work}")
        for index in (1, 2, 3):
            expected = index > book or (index == book and step < collected)
            if (f"save0.savepoint{index}" in actors) != expected:
                raise RuntimeError(f"Unexpected book {index} at {step} in {work}")
    return work, saved, records


def potion_book(binary, root, files):
    # Follow both bends in the ascending walkway and cross the upper landing.
    route = ("idle 140\nhold Right 34\nidle 22\nhold Up 195\nidle 20\n"
             "hold Left 35\nidle 20\nhold Up 67\nidle 22\n"
             "hold Left 22\nidle 20\nhold Up 67\nidle 22\n"
             "hold Right 20\nidle 20\nhold Up 100\nidle 22\n"
             "hold Right 43\nidle 20\nhold Up 170\nidle 210\n")
    positions = {
        330: ("PlayerWalking", (-1908, 3634, -148)),
        570: ("PlayerWalking", (-1369, 3490, -90)),
        750: ("PlayerWalking", (-1299, 3270, -59)),
        870: ("PlayerWalking", (-1437, 3130, -34)),
        1050: ("PlayerWalking", (-1456, 2811, 13)),
        1230: ("PlayerWalking", (-1106, 2797, 44)),
        1280: ("PlayerWalking", (-939, 2790, 44)),
        1290: ("PlayerWalking", (-918, 2789, 44)),
        1470: ("PlayerWalking", (-911, 2789, 44)),
    }
    work, saved, records = final_book(binary, root, files, route, positions, 1, 1290)
    for step, actors in records.items():
        if actors["save0.PotionPuzzleControler1"]["state"] != "Idle":
            raise RuntimeError(f"Puzzle triggered before the first book at {step} in {work}")
    return saved
