"""Cross the three HP1 moving light platforms and restore the library checkpoint."""

import re
import sys
from pathlib import Path

from Hp1Bark import check_ingredients
from Hp1Campaign import checkpoints, select_first_slot
from Hp1Flipendo import from_menu
from Hp1Menu import run
from Hp1Mucus import mucus
from Hp1Potions import player_at, xyz


def light_gallery():
    # Wait for the patrol to pass the entrance to the stacks.
    stacks = ("idle 61\nhold Right 45\nidle 29\nhold Up 291\nidle 430\nhold Left 43\nidle 21\n"
              "hold Up 133\nidle 51\nhold Right 43\nidle 21\nhold Up 117\nidle 49\n")
    light = ("hold Left 43\nidle 21\nhold Up 66\nidle 85\nhold Right 43\nidle 18\nhold Up 78\n"
             "idle 112\nhold Right 43\nidle 24\naxis MouseY 3\nidle 21\nhold LeftMouse 59\n")
    return stacks + light


def check_gallery(work, step, actors, *, saved=False):
    cleared = step >= 3644
    for key in ("save0.BloodyBaron1", "save0.DestroyTrigger0"):
        if (key in actors) == cleared:
            raise RuntimeError(f"Wrong gallery patrol removal at {step} in {work}")
    positions = {126: (-2987, 2023, 658), 811: (-3299, 2006, 658),
                 1077: (-3500, 1372, 658), 1230: (-3343, 1028, 658)}
    if step in positions:
        patrol = actors["save0.BloodyBaron1"]
        state = "Idle" if step == 126 else "patrol"
        if xyz(patrol) != positions[step] or patrol["state"] != state:
            raise RuntimeError(f"Unexpected gallery patrol at {step} in {work}")
    if ("save0.savepoint4" in actors or "save0.FlobberwormMucus1" in actors
            or ("save0.savepoint5" in actors) == saved):
        raise RuntimeError(f"Unexpected gallery pickup at {step} in {work}")


def missed_platform(binary, root, files):
    # Take off too early. The fall should restore the third book, the
    # inactive gargoyle and the original position of the moving platform.
    offset = 2124
    positions = {126: (-3816, 736, 413), 692: (-3826, 1646, 668), 1230: (-3483, 1648, 668),
                 1912: (-3207, 2261, 668), 2607: (-3210, 2502, 668), 2663: (-3212, 2688, 692),
                 2680: (-3221, 2708, 617), 2697: (-3233, 2716, 502), 2730: (-3236, 2718, 412)}
    states = {2117: "playeraiming", 2730: "stateDead", 2823: "stateDead", 2912: "stateDead"}
    movement = {126: 3184, 2413: 3001, 2607: 2789, 2663: 2768,
                2730: 2785, 2912: 2976, 2930: 3184, 3176: 3184}
    steps = positions.keys() | states.keys() | movement.keys() | {811, 1077, 2182, 2999, 3101}
    ticks = [offset + step for step in sorted(steps)]
    fall = ("idle 301\nhold Left 43\nidle 26\nhold Up 88\npress Ctrl\nhold Up 73\nidle 400\n")
    route = select_first_slot() + light_gallery() + fall + "idle 180\n"
    work, text = run(binary, root, "startup", route, offset + 3179, audio=True, size=(640, 480),
                     render_rate=60, checkpoints=ticks, capture=ticks, slot_files=files,
                     progress_frames=6, timeout=1000)
    if (text.count("ChangePage Transient.FESlotPage") != 1
            or text.count("Browse: save0.usa") != 2 or text.count("LoadMap: save0.usa") != 2
            or text.count("Possessed PlayerPawn: Harry save0.Harry0") != 2
            or "Saving game... filename:" in text or "ChangePage Transient.FEStoryBookPage" in text
            or re.findall(r"^The Target is (\S+)", text, re.M) != ["save0.spellTrigger2"]):
        raise RuntimeError(f"Unexpected library reload in {work}")
    check_ingredients(work, 3, mucus=True)
    for point in checkpoints(work, ticks):
        step = point["tick"] - offset
        actors = {a["id"]: a for a in point["actors"]["value"]}
        check_gallery(work, step, actors)
        player_at(work, step, actors, positions, states, pawn="Harry0")
        player = actors["save0.Harry0"]
        restored = step >= 2930
        if step == 126:
            origin = player["location"]
        if restored and (player["state"] != "PlayerWalking" or player["location"] != origin
                         or actors["save0.BloodyBaron1"]["state"] != "Idle"):
            raise RuntimeError(f"Unexpected library respawn at {step} in {work}")
        if step in movement and xyz(actors["save0.LoopMover1"])[1] != movement[step]:
            raise RuntimeError(f"Wrong platform after a missed jump at {step} in {work}")
        glow = "lookaround" if restored or step < 2182 else "Green"
        if actors["save0.gargoyle1"]["state"] != glow:
            raise RuntimeError(f"Unexpected light after the fall at {step} in {work}")
    return files


def gallery_book(binary, root, files):
    # Wait for the horizontal platform at the near edge and ride it across.
    ride = ("idle 282\nhold Left 43\nidle 26\nhold Up 106\npress Ctrl\nhold Up 57\nidle 463\n"
            "hold Up 12\npress Ctrl\nhold Up 74\nidle 97\nhold Up 60\nidle 73\nhold Left 43\n"
            "idle 23\nhold Up 254\n")
    # Jump from the rising platform onto the descending one, then pull up.
    steps = ("idle 262\nhold Up 57\nidle 105\nhold LeftMouse 63\nidle 87\nhold Left 43\n"
             "idle 21\nhold Up 66\npress Ctrl\nhold Up 56\nidle 66\nhold Up 18\npress Ctrl\n"
             "hold Up 56\nidle 79\nhold Up 15\npress Ctrl\nhold Up 69\nidle 167\nhold Up 156\n"
             "idle 292\n")
    route = light_gallery() + ride + steps
    offset = 2124
    positions = {
        126: (-3816, 736, 413), 556: (-3824, 1416, 664), 692: (-3826, 1646, 668),
        1230: (-3483, 1648, 668), 1506: (-3406, 2019, 668), 1912: (-3207, 2261, 668),
        2413: (-3207, 2262, 668), 2607: (-3211, 2565, 668), 2642: (-3212, 2680, 727),
        2656: (-3213, 2726, 716), 2680: (-3214, 2788, 716), 2790: (-3214, 2856, 716),
        2991: (-3214, 3100, 716), 3155: (-3214, 3233, 744), 3189: (-3215, 3332, 762),
        3228: (-3217, 3448, 668), 3409: (-3219, 3639, 668), 3737: (-2561, 3642, 787),
        4149: (-2240, 3643, 797), 4483: (-2241, 3467, 797), 4522: (-2241, 3338, 850),
        4547: (-2242, 3258, 790), 4590: (-2242, 3246, 821), 4628: (-2242, 3223, 850),
        4672: (-2242, 3091, 928), 4706: (-2243, 2977, 803), 4733: (-2243, 2961, 777),
        4776: (-2243, 2955, 750), 4807: (-2243, 2884, 789), 4837: (-2244, 2799, 729),
        4848: (-2244, 2799, 720), 4903: (-2231, 2792, 773), 4956: (-2244, 2778, 797),
        5103: (-2244, 2560, 868), 5164: (-2244, 2366, 925), 5184: (-2244, 2306, 925),
        5435: (-2244, 2297, 925),
    }
    states = {2117: "playeraiming", 4228: "playeraiming", 4837: "FallingMount",
              4848: "MountFinish", 4903: "MountFinish"}
    across = {126: 3184, 2413: 3001, 2607: 2789, 2680: 2768,
              2790: 2831, 2991: 3075, 3155: 3184}
    vertical = {4149: (896, 592), 4483: (847, 641), 4547: (806, 682),
                4628: (746, 742), 4672: (713, 775), 4706: (688, 800),
                4776: (642, 846), 4837: (612, 876), 4937: (592, 896)}
    samples_at = (positions.keys() | states.keys() | across.keys() | vertical.keys()
                  | {811, 1077, 2182, 3615, 3644, 4326, 5174})
    ticks = [offset + step for step in sorted(samples_at)]
    work, saved, samples = from_menu(
        binary, root, files, route, ticks, ticks, offset + 5562,
        ("spellTrigger2", "spellTrigger17"), (0, 3, 220, -1),
        pawn="Harry save0.Harry0", map_metadata=b"\x0eLEV3_DUNGEONB\0", same_info=True)
    check_ingredients(work, 3, mucus=True)
    for tick, actors in samples.items():
        step = tick - offset
        check_gallery(work, step, actors, saved=step >= 5174)
        player_at(work, step, actors, positions, states, pawn="Harry0")
        for index, start in ((1, 2182), (3, 4326)):
            glow = "lookaround" if step < start else "Green"
            if actors[f"save0.gargoyle{index}"]["state"] != glow:
                raise RuntimeError(f"Wrong gargoyle {index} at {step} in {work}")
        if step in across and xyz(actors["save0.LoopMover1"])[1] != across[step]:
            raise RuntimeError(f"Unexpected horizontal platform at {step} in {work}")
        if step in vertical:
            heights = tuple(xyz(actors[f"save0.LoopMover{i}"])[2] for i in (2, 5))
            if heights != vertical[step]:
                raise RuntimeError(f"Unexpected vertical platforms at {step} in {work}")
    return saved


def gallery(binary, root):
    restored = missed_platform(binary, root, mucus(binary, root))
    return gallery_book(binary, root, restored)


if __name__ == "__main__":
    gallery(*map(Path, sys.argv[1:]))
