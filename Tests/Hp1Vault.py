"""Escape the HP1 weight room and verify the card trade and travel save."""

import hashlib
import sys
from pathlib import Path

from Hp1Bark import check_ingredients
from Hp1Flipendo import from_menu
from Hp1Potions import player_at, xyz
from Hp1Resume import identity, load_checkpoint, save_checkpoint
from Hp1Weights import check_plates, weight_route, weight_targets


def cloak_exit(binary, root, files):
    # Time the crossing for an angled shot. Pass behind the distracted cat.
    escape = ("hold Right 17\nidle 25\nhold LeftMouse 62\nidle 94\nhold Left 22\nidle 22\n"
              "hold Up 130\nidle 23\nhold Left 38\nidle 23\nhold Up 181\nidle 167\n")
    # Descend, trade, pick up the card and ride the lift back up.
    trade = ("hold Up 63\nidle 1761\nhold Up 98\nidle 2325\nhold Up 201\nidle 2218\nhold Left 9\n"
             "idle 25\nhold Up 49\nidle 682\nhold Left 84\nidle 25\nhold Up 257\nidle 1855\n")
    stairs = ("hold Up 390\nidle 186\nhold Right 33\nidle 24\nhold Up 75\nidle 24\nhold Left 35\n"
              "idle 23\nhold Up 75\nidle 35\nhold Left 32\nidle 24\nhold Up 92\nidle 748\n")
    positions = {126: (3891, -3831, 1132), 8588: (4987, -5663, 1036), 12154: (5006, -3846, 1036),
                 16802: (5762, -3871, 1036), 20087: (5767, -5647, 1036), 21532: (5939, -5142, 1036),
                 22848: (5939, -5142, 1036), 22950: (5939, -5142, 1036), 23008: (5939, -5142, 1036),
                 23051: (5939, -5142, 1036), 23115: (5945, -5115, 1036), 23235: (6020, -4741, 1036),
                 23286: (6021, -4736, 1036), 23374: (6191, -4739, 1036), 23437: (6401, -4744, 1036),
                 23588: (6606, -4748, 1036), 23680: (6634, -4749, 1036), 23748: (6847, -4736, 1037),
                 23825: (6847, -4736, 1036), 24149: (6847, -4736, 1036), 24620: (6847, -4736, 1036),
                 25242: (6847, -4736, 1036), 25476: (6847, -4736, 1036), 25572: (7097, -4735, 1036),
                 25692: (7337, -4736, 1029), 25864: (7337, -4736, 856), 26243: (7785, -5504, 168),
                 26542: (7785, -5504, -390), 26799: (8393, -7296, 671), 27073: (8224, -7257, 172),
                 27397: (8203, -7201, 172), 27660: (8203, -7201, 172), 27900: (8203, -7201, 172),
                 28025: (7862, -7260, 172), 28181: (7717, -7286, 172), 28308: (7667, -7294, 172),
                 28524: (7667, -7294, 172), 28764: (7667, -7294, 172), 29312: (7667, -7294, 172),
                 29979: (7667, -7294, 172), 30247: (7667, -7294, 172), 30321: (7667, -7294, 172),
                 30391: (7627, -7292, 172), 30542: (7627, -7292, 172), 30718: (7627, -7292, 172),
                 30946: (7627, -7292, 172), 31087: (7627, -7292, 172), 31282: (7841, -7294, 172),
                 31412: (8272, -7298, 188), 31470: (8393, -7296, 204), 31645: (8393, -7296, 270),
                 31831: (8393, -7296, 771), 32082: (7248, -4736, 1036), 32336: (7248, -4736, 1036),
                 32561: (7248, -4736, 1036), 32781: (7248, -4736, 1036), 33136: (7248, -4736, 1036),
                 33451: (7649, -4736, 1036), 33799: (8156, -4753, 1036), 34012: (8147, -4632, 1036),
                 34315: (8414, -4600, 954)}
    states = {20087: "CutIdleing", 21532: "CutIdleing", 22950: "playeraiming", 23748: "CutMovingTo",
              23825: "CutIdleing", 24149: "CutIdleing", 24620: "CutIdleing", 25572: "CutIdleing",
              25692: "CutIdleing", 25864: "CutAnimating", 26243: "CutAnimating", 26542: "CutIdleing",
              26799: "CutAnimating", 27073: "CutMovingTo", 27397: "CutAnimating",
              28181: "CutMovingTo", 28308: "CutIdleing", 28524: "None", 28764: "None", 29312: "None",
              29979: "None", 30391: "PickingUpWizardCard", 30542: "PickingUpWizardCard",
              30718: "PickingUpWizardCard", 30946: "PickingUpWizardCard", 31470: "CutAnimating",
              31645: "CutAnimating", 31831: "CutIdleing", 32082: "CutTurningTo", 32336: "None"}
    lifts = {26542: 880, 26799: 627, 27073: 160, 31470: 160, 31645: 226, 31831: 727, 32082: 880}
    landing = {34671, 35096, 35210}
    offset = 2124
    ticks = [offset + k for k in sorted(positions.keys() | landing)]
    targets = [None if name == "None" else name.removeprefix("save0.") for name in weight_targets()]
    route = weight_route(crossing=682) + escape + trade + stairs
    work, saved, samples = from_menu(
        binary, root, files, route, ticks, ticks, offset + 35213, targets + ["spellTrigger14"],
        (49, 3, 217, -1), progress_frames=3, pawn="HarryL502 Lev5_fluffy.HarryL0",
        map_metadata=b"\x0cLEV5_FLUFFY\0")
    check_ingredients(work, 3, mucus=True, dittany=True, pawn="HarryL0", points=217)
    for tick, actors in samples.items():
        step = tick - offset
        if step in landing:
            player = actors["Lev5_fluffy.HarryL0"]
            if (any(key.startswith("save0.") for key in actors)
                    or xyz(player) != (2082, -871, 108) or player["state"] != "CutIdleing"):
                raise RuntimeError(f"Wrong landing after the stairs at {step} in {work}")
            continue
        player_at(work, step, actors, positions, states, pawn="InvisibleHarry0")
        check_plates(work, step, actors, crossing=682)
        if step in (22950, 23008, 23235):
            guard = {22950: "Idle", 23008: "RuningToStation", 23235: "lookaround"}[step]
            if (("save0.FlipendoVaseGreen1" in actors) != (step == 22950)
                    or actors["save0.SneakNorris3"]["state"] != guard):
                raise RuntimeError(f"Wrong distraction at {step} in {work}")
        if step in lifts and xyz(actors["save0.Mover4"])[2] != lifts[step]:
            raise RuntimeError(f"Wrong trade lift at {step} in {work}")
        card = actors.get("save0.WCRavenclaw0")
        expected = "Wait" if 29312 <= step <= 30321 else "Rising" if 30391 <= step <= 30718 else None
        if (card["state"] if card else None) != expected:
            raise RuntimeError(f"Wrong card trade at {step} in {work}")
    return saved


def verify(binary, root, checkpoint, producer=None):
    stage, files = load_checkpoint(producer or binary, root, checkpoint)
    if stage != "mirror":
        raise ValueError(f"Expected the fifth cloak book, got {stage}")
    print(f"Checking cloak exit from {checkpoint} with {identity(binary, root)}", flush=True)
    saved = cloak_exit(binary, root, files)
    save_checkpoint(binary, root, "fluffy", saved,
                    source=hashlib.sha256(checkpoint.read_bytes()).hexdigest())


if __name__ == "__main__":
    verify(*map(Path, sys.argv[1:]))
