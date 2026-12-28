"""Reach and reload the last save book before Wizard's Chess."""

from Hp1Flipendo import from_menu
from Hp1FlyKeys import check_chess_save
from Hp1Potions import xyz


def chess_book(binary, root, files):
    # Climb the stairs east of the railing, then turn back toward the book.
    route = ("idle 1020\nhold Up 160\nidle 25\nhold Right 43\nidle 25\n"
             "hold Up 270\nidle 25\nhold Left 43\nidle 25\nhold Up 250\nidle 160\n")
    positions = {
        1050: (-330, 5375, -596),
        1400: (-306, 4861, -596),
        1600: (89, 4883, -531),
        1750: (557, 4909, -475),
        1900: (569, 4725, -452),
        2000: (585, 4396, -411),
        2050: (596, 4250, -411),
        2200: (610, 4247, -411),
    }
    offset = 2124
    ticks = [offset + k for k in positions]
    work, saved, samples = from_menu(
        binary, root, files, route, ticks, ticks, offset + 2220, (), (49, 3, 217, -1),
        map_metadata=b"\x0bLEV5_CHESS\0", same_info=True)
    check_chess_save(work)
    for tick, actors in samples.items():
        step = tick - offset
        player = actors["save0.Harry0"]
        if player["state"] != "PlayerWalking" or xyz(player) != positions[step]:
            raise RuntimeError(f"Unexpected stairs position at {step} in {work}")
        if ("save0.savepoint0" in actors) != (step < 2050):
            raise RuntimeError(f"Unexpected Chess book presence at {step} in {work}")
        if actors["save0.ChessBoard0"]["state"] != "NormalTrigger":
            raise RuntimeError(f"Chess started before reaching the board at {step} in {work}")
    return saved


def chess(binary, root, files):
    # Enter on the fifth file. Face east, north and northeast in successive
    # turns, stepping only when the highlighted square is the intended one.
    route = ("hold Left 43\nidle 25\nhold Up 215\nidle 25\nhold Right 43\nidle 25\n"
             "hold Up 240\nidle 1450\nhold Up 68\nidle 1100\n"
             "hold Right 43\nidle 25\nhold Up 15\nidle 1160\n"
             "hold Left 43\nidle 25\nhold Up 15\nidle 505\n"
             "hold Right 21\nidle 25\nhold Up 15\nidle 1205\n")
    battles = {
        2460: ("RookBlack0", "PawnWhite0", (68, 3899, -339)),
        3640: ("KingWhite0", "KingBlack0", (194, 3901, -339)),
        4120: ("PawnBlack0", "BishopWhite0", (194, 3901, -339)),
        5480: ("RookWhite0", "BishopBlack0", (323, 3644, -339)),
    }
    choices = {
        3480: (1, (193, 3901, -374)),
        4740: (2, (193, 3774, -374)),
        5300: (3, (321, 3646, -374)),
    }
    walking = {
        190: ("PlayerWalking", (588, 4333, -411)),
        2140: ("PlayerWalking", (-1, 4124, -344)),
        2320: ("ChessMode", (9, 3970, -339)),
        5720: ("CutMovingTo", (314, 3640, -339)),
        6040: ("CutMovingTo", (-35, 3460, -340)),
        6160: ("CutMovingTo", (-1927, 3926, -147)),
        6460: ("PlayerWalking", (-1908, 3634, -148)),
    }
    offset = 2124
    ticks = [offset + k for k in sorted(battles.keys() | choices.keys() | walking.keys() | {2440})]
    work, saved, samples = from_menu(
        binary, root, files, route, ticks, ticks, offset + 6480, (), (49, 3, 217, -1),
        map_metadata=b"\x0bLEV5_FINAL\0", progress_frames=6, pawn="Harry Lev5_Final.Harry1")
    check_chess_save(work)
    pieces = {f"save0.{name}" for attack, defense, _ in battles.values() for name in (attack, defense)}
    remaining = pieces.copy()
    for tick, actors in samples.items():
        step = tick - offset
        if pieces.intersection(actors) != remaining:
            raise RuntimeError(f"Unexpected surviving Chess pieces at {step} in {work}")
        if step >= 6160:
            if any(key.startswith("save0.") for key in actors):
                raise RuntimeError(f"Stale Chess actors in Lev5_Final at {step} in {work}")
            player = actors["Lev5_Final.Harry1"]
        else:
            player = actors["save0.Harry0"]
            if "save0.savepoint0" in actors or ("save0.ChessBoard0" in actors) != (step < 5720):
                raise RuntimeError(f"Unexpected book or board at {step} in {work}")
        if step in walking:
            if (player["state"], xyz(player)) != walking[step]:
                raise RuntimeError(f"Wrong Chess approach or exit at {step} in {work}")
            if step == 2320 and actors["save0.ChessBoard0"]["state"] != "GameActive":
                raise RuntimeError(f"Chess board did not activate in {work}")
            continue
        if player["state"] != "ChessMode" or player["velocity"] != [0, 0, 0]:
            raise RuntimeError(f"Harry did not finish the move at {step} in {work}")
        state = actors["save0.ChessBoard0"]["state"]
        if step == 2440:
            # The pawn must settle before the rook starts its attack.
            pawn = actors["save0.PawnWhite0"]
            if (state != "ChessPiecesMove" or xyz(player) != (68, 3899, -339)
                    or pawn["state"] != "Idle" or pawn["velocity"] != [0, 0, 0]
                    or xyz(pawn) != (190, 3901, -359)
                    or actors["save0.RookBlack0"]["state"] != "Idle"):
                raise RuntimeError(f"Chess pawn failed to settle at {step} in {work}")
        elif step in choices:
            index, position = choices[step]
            square = actors[f"save0.ChessSelectFlaredSquare{index}"]
            if state != "HarrysMove" or xyz(square) != position:
                raise RuntimeError(f"Wrong square selected at {step} in {work}")
        else:
            attack, defense, position = battles[step]
            if (state != "ChessPiecesMove" or xyz(player) != position
                    or actors[f"save0.{attack}"]["state"] != "PieceAttacking"
                    or actors[f"save0.{defense}"]["state"] != "PieceDefending"):
                raise RuntimeError(f"Wrong Chess battle at {step} in {work}")
            remaining.difference_update((f"save0.{attack}", f"save0.{defense}"))
    return saved


def verify(binary, root, checkpoint, producer=None):
    import hashlib
    from Hp1Resume import identity, load_checkpoint, save_checkpoint

    stage, files = load_checkpoint(producer or binary, root, checkpoint)
    if stage != "chess_book":
        raise ValueError(f"Expected the Chess save book, got {stage}")
    print(f"Playing Chess from {checkpoint} with {identity(binary, root)}", flush=True)
    saved = chess(binary, root, files)
    save_checkpoint(binary, root, "final", saved,
                    source=hashlib.sha256(checkpoint.read_bytes()).hexdigest())


if __name__ == "__main__":
    import sys
    from pathlib import Path

    verify(*map(Path, sys.argv[1:]))
