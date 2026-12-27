"""Advance from the Lev_Tut3b autosave through the lower hall through normal input."""

import sys
from pathlib import Path

from Hp1Flipendo import from_menu
from Hp1SchoolExit import school_exit


def hall_book(binary, root, files):
    # Approach the encounter, wait for each attack and aim at the next
    # station. The middle cast misses and the player takes a second hit.
    approach = ("idle 295\nhold Up 388\nidle 850\nhold Up 353\nidle 370\naxis MouseY -6\nidle 13\n"
                "hold LeftMouse 65\nidle 279\naxis MouseY -6\nidle 13\nhold LeftMouse 65\nidle 200\n"
                "axis MouseY -7\nidle 13\nhold LeftMouse 53\nidle 251\naxis MouseY -8\nidle 13\n"
                "hold LeftMouse 65\nidle 201\naxis MouseY -6\nidle 13\nhold LeftMouse 65\n")
    descent = ("idle 460\nhold Left 16\nidle 20\nhold Up 203\nidle 25\nhold Left 6\nidle 21\n"
               "hold Up 594\nidle 216\nhold Right 17\nidle 16\nhold Up 236\nidle 462\nhold Left 34\n"
               "idle 18\nhold Up 281\nidle 1410\nhold Right 17\nidle 26\nhold Up 281\nidle 29\n"
               "hold Right 45\nidle 17\nhold Up 293\nidle 623\n")
    offset = 2124
    hits = {2581, 2940, 3524, 3823}
    enemy = {1670: "waitforTrigger", 2020: "attackCamera", 2220: "attackCamera",
             2510: "attackHarry", 3190: "attackHarry", 3869: "dieing", 3892: "dieing",
             4100: "patrol", **dict.fromkeys(hits, "shot")}
    states = {126: "CutIdleing", 181: "CutMovingTo", 370: "PlayerWalking", 839: "CutIdleing",
              1670: "PlayerWalking", 2400: "Hit", 2510: "playeraiming", 3190: "playeraiming",
              3317: "Hit", 3892: "CutIdleing", 4380: "PlayerWalking", 4728: "CutIdleing",
              4870: "CutIdleing", 5290: "PlayerWalking", 5680: "CutIdleing", 5840: "PlayerWalking",
              6420: "CutTurningTo", 7730: "PlayerWalking", 8500: "PlayerWalking", 8990: "PlayerWalking"}
    floors = {370: 540, 4490: 540, 4728: 411, 5290: 412, 5680: 284,
              6420: 156, 7730: 156, 8220: 29, 8520: 29, 8990: 29}
    steps = sorted(states.keys() | floors.keys() | enemy.keys())
    work, saved, samples = from_menu(
        binary, root, files, approach + descent, [offset + t for t in steps],
        [offset + t for t in (370, 839, 2220, 2400, 2581, 2940, 3190, 3524, 3823, 3892,
                              4380, 4728, 4870, 5680, 6420, 7730, 8220, 8500, 8520, 8990)],
        offset + 9100, (), (0, 0, 95, -1), map_metadata=b"\x0aLEV_TUT3B\0", same_info=True)
    for tick, actors in samples.items():
        step = tick - offset
        player = actors["save0.Harry0"]
        if step in states and player["state"] != states[step]:
            raise RuntimeError(f"Unexpected player state at {tick} in {work}")
        if step in floors and abs(player["location"][2] / 1024 - floors[step]) > 1:
            raise RuntimeError(f"Unexpected stair height at {tick} in {work}")
        if step in enemy and actors["save0.tut3peeves2"]["state"] != enemy[step]:
            raise RuntimeError(f"Wrong encounter state at {tick} in {work}")
        if step == 3190 and actors["save0.spellFlip2"]["state"] != "Flying":
            raise RuntimeError(f"Missing projectile at {tick} in {work}")
        if step != 2020:
            heights = [actors[f"save0.Mover{i}"]["location"][2] / 1024 for i in range(14, 18)]
            expected = [896] * 4 if step < 2220 else [504, 504, 504, 896 if step >= 4100 else 504]
            if heights != expected:
                raise RuntimeError(f"Encounter door mismatch at {tick} in {work}")
        for name, speaking in (("Tut1Fred0", 4728), ("Tut1George0", 4870)):
            if step == speaking and actors[f"save0.{name}"]["state"] != "CutTalking":
                raise RuntimeError(f"Missing landing dialogue at {tick} in {work}")
        if ("save0.savepoint10" in actors) != (step < 8520):
            raise RuntimeError(f"Unexpected lower hall book lifetime at {tick} in {work}")
    return saved


def hall_exit(binary, root, files):
    # Step back between catches and throw with Space. The first return misses.
    # Turn away from the steps after the fight and leave through the front doors.
    returns = ("idle 227\nhold Left 43\nidle 30\nhold Up 394\nidle 1490\nhold Down 31\nidle 53\n"
               "hold Up 30\nhold Left 11\nidle 75\npress Space\nidle 90\nhold Up 15\nidle 16\n"
               "press Space\nidle 136\nhold Down 27\nidle 47\nhold Up 31\nidle 16\npress Space\n"
               "idle 22\nhold Down 27\nidle 39\nhold Up 26\nidle 13\npress Space\nidle 980\n"
               "hold Right 86\nidle 27\nhold Up 153\nidle 3990\n")
    offset = 2124
    throws = [(2455, 2505, 2610), (2667, 2695, 2730), (2920, 2950, 2990), (3060, 3100, 3120)]
    projectiles = {step: (number, state) for number, times in enumerate(throws)
                   for step, state in zip(times, ("OnSurface", "HarryCarrying", "Flying"))}
    enemy = {126: "stateIdle", 720: "CutMovingTo", 1360: "Emoting", 2360: "throwing",
             2667: "PatrolForHarry", 2770: "stateHit", 2980: "throwing", 3020: "stateHit",
             3100: "throwing", 3155: "stateHit", 3300: "stateIdle", 3450: "CutTalking",
             4200: "CutIdle"}
    player = {126: "PlayerWalking", 720: "CutMovingTo", 1360: "None", 2360: "PlayerWalking",
              3170: "Hit", 3250: "PlayerWalking", 3300: "CutMovingTo", 3450: "CutIdleing",
              3940: "PlayerWalking", 4320: "CutMovingTo"}
    arrival = {4450: "CutMovingTo", 4520: "CutAnimating", 5120: "CutTurningTo",
               5710: "CutAnimating", 6550: "PlayerWalking", 8250: "PlayerWalking"}
    steps = sorted(projectiles.keys() | enemy.keys() | player.keys() | arrival.keys())
    work, saved, samples = from_menu(
        binary, root, files, returns, [offset + t for t in steps],
        [offset + t for t in (126, 720, 1360, 2360, 2505, 2610, 2695, 2770, 2950, 3020, 3100,
                              3155, 3170, 3450, 3940, 4320, 4450, 4520, 5120, 6550, 8250)],
        offset + 8400, (), (0, 0, 95, -1), map_metadata=b"\x0eLEV2_HOGFRONT\0", progress_frames=6)
    for tick, actors in samples.items():
        step = tick - offset
        if step in arrival:
            if (any(name.startswith("save0.") for name in actors)
                    or actors["Lev2_HogFront.Harry0"]["state"] != arrival[step]
                    or "Lev2_HogFront.savepoint11" not in actors):
                raise RuntimeError(f"Unexpected transition to the grounds at {tick} in {work}")
            continue
        if "save0.savepoint10" in actors or actors["save0.Mover17"]["location"][2] != 896 * 1024:
            raise RuntimeError(f"Encounter or book reset on reload at {tick} in {work}")
        if step in player and actors["save0.Harry0"]["state"] != player[step]:
            raise RuntimeError(f"Unexpected player state during duel at {tick} in {work}")
        if step in enemy and actors["save0.BossRailMove0"]["state"] != enemy[step]:
            raise RuntimeError(f"Unexpected duel state at {tick} in {work}")
        if step in projectiles:
            number, expected = projectiles[step]
            if actors[f"save0.spellFireCracker{number}"]["state"] != expected:
                raise RuntimeError(f"Unexpected projectile state at {tick} in {work}")
    return saved


def lower_hall(binary, root):
    return hall_exit(binary, root, hall_book(binary, root, school_exit(binary, root)))


if __name__ == "__main__":
    lower_hall(*map(Path, sys.argv[1:]))
