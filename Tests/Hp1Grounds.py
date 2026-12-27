"""Follow the original grounds route from New Game to the book beyond the snail gates."""

import sys
from pathlib import Path

from Hp1Flipendo import from_menu
from Hp1LowerHall import lower_hall


def snail_gates(binary, root, files):
    # Let both conversations play, pass the first door, then alternate
    # between the switches at opposite ends of each lane. Aim at the
    # snails crossing the line of fire before casting at the next switch.
    approach = ("idle 2240\nhold Up 192\nidle 20\nhold Right 19\nidle 20\nhold Up 370\nidle 716\n"
                "hold Left 32\nidle 25\nhold Up 181\nidle 22\nhold Left 44\nidle 18\nhold Up 184\n"
                "idle 24\nhold Right 43\nidle 15\nhold Up 233\nidle 26\nhold Left 43\nidle 20\n"
                "hold Up 71\nidle 169\n")
    first = ("hold Right 43\nidle 18\nhold Up 59\nidle 15\nhold Left 43\nidle 18\nhold Up 149\nidle 29\n"
             "hold Right 46\nidle 22\naxis MouseY -3\nidle 20\nhold LeftMouse 68\nidle 221\n"
             "hold Left 90\nidle 32\naxis MouseY -3\nidle 21\nhold LeftMouse 65\nidle 120\nhold Up 159\n"
             "idle 55\naxis MouseY -3\nidle 18\nhold LeftMouse 68\nidle 383\n")
    second = ("hold Down 145\nidle 27\nhold Right 45\nidle 20\nhold Up 72\nidle 132\nhold Right 43\n"
              "idle 20\naxis MouseY -3\nidle 18\nhold LeftMouse 70\nidle 98\nhold Up 151\nidle 40\n"
              "axis MouseY -4\nidle 18\nhold LeftMouse 71\nidle 287\nhold Left 87\nidle 25\nhold Up 75\n"
              "idle 31\naxis MouseY -3\nidle 19\nhold LeftMouse 70\nidle 110\nhold Up 163\nidle 29\n"
              "axis MouseY -4\nidle 19\nhold LeftMouse 72\nidle 372\n")
    third = ("hold Down 23\nidle 19\nhold Right 43\nidle 22\nhold Up 67\nidle 261\nhold Left 42\n"
             "idle 26\naxis MouseY -3\nidle 19\nhold LeftMouse 68\nidle 244\nhold Right 85\nidle 32\n"
             "axis MouseY -2\nidle 16\nhold LeftMouse 64\nidle 129\nhold Up 149\nidle 29\n"
             "axis MouseY -3\nidle 21\nhold LeftMouse 69\nidle 125\nhold Up 94\nidle 38\n"
             "axis MouseY -4\nidle 19\nhold LeftMouse 68\nidle 401\n")
    book = ("hold Down 50\nidle 23\nhold Left 42\nidle 22\nhold Up 171\nidle 22\nhold Left 43\nidle 25\n"
            "hold Up 34\nidle 26\nhold Right 43\nidle 22\nhold Up 105\nidle 24\nhold Left 43\nidle 22\n"
            "hold Up 163\nidle 520\n")
    targets = ("spellTrigger11", "Snail0", "spellTrigger4", "Snail1", "spellTrigger10",
               "Snail4", "spellTrigger6", "spellTrigger8", "Snail5", "Snail7", "spellTrigger9")
    offset = 2124
    player = {126: "CutIdleing", 220: "CutMovingTo", 390: "CutAnimating",
              992: "None", 2330: "PlayerWalking", 2870: "CutMovingTo", 3100: "None",
              3730: "PlayerWalking", 5460: "playeraiming", 6280: "playeraiming",
              7700: "playeraiming", 8620: "playeraiming", 9620: "playeraiming",
              10830: "playeraiming", 11550: "PlayerWalking", 12400: "PlayerWalking"}
    stunned = {6080: 0, 7450: 1, 8500: 4, 10180: 5, 10560: 7}
    conversations = {992: "CutHagridClippers0", 3270: "Tut1Hermione0"}
    # The rotating shutters and sliding panels are separate actors.
    # Observe one and then both shutters before walking through each gap.
    shutters = {13: (5460, 5890, 16384), 37: (6280, 6470, 49152),
                12: (7700, 7810, 16384), 15: (8620, 8780, 49152),
                26: (9620, 9910, 49152), 10: (10830, 10950, 16384)}
    panels = {17: (6470, 6730, -1568, -60), 18: (6470, 6730, -1504, 60),
              21: (8780, 9030, -1184, -60), 22: (8780, 9030, -1120, 60),
              23: (10950, 11300, -1568, 60), 24: (10950, 11300, -1632, -60)}
    door = {4380: 19456, 4610: 0}
    steps = sorted(player.keys() | stunned.keys() | conversations.keys() | door.keys()
                   | {t for row in (*shutters.values(), *panels.values()) for t in row[:2]}
                   | {12114, 12140})
    work, saved, samples = from_menu(
        binary, root, files, approach + first + second + third + book, [offset + t for t in steps],
        [offset + t for t in (126, 390, 992, 3270, 4380, 4610, 5460, 6080, 6470, 6730, 7450,
                              7810, 8500, 8780, 9030, 9910, 10180, 10560, 10950, 11300,
                              11550, 12114, 12140, 12400)],
        offset + 12600, targets, (0, 0, 95, -1), map_metadata=b"\x0eLEV2_HOGFRONT\0", same_info=True)
    for tick, actors in samples.items():
        step = tick - offset
        if step in player and actors["save0.Harry0"]["state"] != player[step]:
            raise RuntimeError(f"Unexpected player state on the grounds at {tick} in {work}")
        if step in conversations and actors[f"save0.{conversations[step]}"]["state"] != "CutTalking":
            raise RuntimeError(f"Missing grounds conversation at {tick} in {work}")
        if step in stunned and actors[f"save0.Snail{stunned[step]}"]["state"] != "stateStunned":
            raise RuntimeError(f"Snail still moving after cast at {tick} in {work}")
        if step in door and actors["save0.Mover25"]["rotation"][1] % 65536 != door[step]:
            raise RuntimeError(f"Wrong entrance door rotation at {tick} in {work}")
        for number, (start, end, yaw) in shutters.items():
            if start < step < end:
                continue
            expected = yaw if step <= start else (yaw + 32768) % 65536
            if actors[f"save0.Mover{number}"]["rotation"][1] % 65536 != expected:
                raise RuntimeError(f"Shutter {number} mismatch at {tick} in {work}")
        for number, (start, end, x, shift) in panels.items():
            if start < step < end:
                continue
            expected = x if step <= start else x + shift
            if actors[f"save0.Mover{number}"]["location"][0] != 1024 * expected:
                raise RuntimeError(f"Panel {number} mismatch at {tick} in {work}")
        if ("save0.savepoint11" in actors) != (step < 12140):
            raise RuntimeError(f"Unexpected grounds book lifetime at {tick} in {work}")
    return saved


def grounds(binary, root):
    return snail_gates(binary, root, lower_hall(binary, root))


if __name__ == "__main__":
    grounds(*map(Path, sys.argv[1:]))
