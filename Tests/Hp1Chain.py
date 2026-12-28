"""Check each campaign save in order, with a verifiable path back to New Game."""

import hashlib
import json
import os
from pathlib import Path
import sys

import Hp1Bark
import Hp1Bathroom
import Hp1Bridges
import Hp1BroomSchool
import Hp1Campaign
import Hp1CampaignMatch
import Hp1CaveReturn
import Hp1Chase
import Hp1Chess
import Hp1Dittany
import Hp1Final
import Hp1FireCaves
import Hp1FireSeeds
import Hp1Flipendo
import Hp1Fluffy
import Hp1FlyKeys
import Hp1Forest
import Hp1Fountain
import Hp1Gallery
import Hp1Gargoyles
import Hp1Greenhouse
import Hp1Grounds
import Hp1Herbology
import Hp1Incendio
import Hp1Library
import Hp1LowerHall
import Hp1Lumos
import Hp1LumosExit
import Hp1Menu
import Hp1Mirror
import Hp1Mucus
import Hp1Potions
import Hp1Rain
import Hp1Resume
import Hp1Return
import Hp1SchoolBooks
import Hp1SchoolExit
import Hp1SecondMatch
import Hp1Snare
import Hp1Sneak
import Hp1Stacks
import Hp1Stones
import Hp1Tower
import Hp1Troll
import Hp1Vault
import Hp1Vines
import Hp1Wall


def opening(binary, root, files):
    if files is not None:
        raise ValueError("New Game requires an empty slot")
    return Hp1Menu.opening_save(binary, root)[1]


def challenge_recovery(binary, root, files):
    # This test deliberately falls and reloads the same second book.
    Hp1Flipendo.fall_resume(binary, root, files)
    return files


# Each group uses the regular campaign tests and writes a receipt only after
# every check in the group succeeds. Death/reload tests remain part of the run.
ROUTE = (
    ("opening", opening),
    ("challenge", Hp1Campaign.leave_tutorial),
    ("second_book", Hp1Flipendo.first_book, Hp1Flipendo.second_book),
    ("third_book", challenge_recovery, Hp1Flipendo.third_book),
    ("broom_school", Hp1Flipendo.finish_challenge),
    ("school", Hp1BroomSchool.broom_school),
    ("levitation", Hp1SchoolBooks.locks, Hp1SchoolBooks.levitation),
    ("school_exit", Hp1SchoolExit.third_book, Hp1SchoolExit.across_courtyard),
    ("lower_hall", Hp1LowerHall.hall_book, Hp1LowerHall.hall_exit),
    ("grounds", Hp1Grounds.snail_gates),
    ("greenhouse", Hp1Greenhouse.through_garden),
    ("incendio", Hp1Incendio.lesson_book),
    ("herbology", Hp1Herbology.star_book, Hp1Herbology.flying_pests),
    ("rain", Hp1Rain.tree_book, Hp1Rain.courtyard),
    ("vines", Hp1Vines.vine_book, Hp1Vines.upper_book),
    ("fountain", Hp1Fountain.grounds_return),
    ("chase", Hp1Chase.takeoff, Hp1Chase.chase_win),
    ("forest", Hp1Forest.leave_grounds, Hp1Forest.climb_logs),
    ("bridges", Hp1Bridges.second_book, Hp1Bridges.forest_exit),
    ("fire_caves", Hp1FireCaves.first_book, Hp1FireCaves.second_book),
    ("fire_seeds", Hp1FireSeeds.third_book, Hp1FireSeeds.fourth_book),
    ("cave_return", Hp1CaveReturn.fifth_book, Hp1CaveReturn.cave_exit),
    ("first_match", Hp1CampaignMatch.win_match),
    ("lumos", Hp1Lumos.stair_book, Hp1Lumos.learn_lumos),
    ("gargoyles", Hp1Gargoyles.first_book, Hp1Gargoyles.second_book,
     Hp1Gargoyles.encounter_loss, Hp1Gargoyles.third_book),
    ("lumos_exit", Hp1LumosExit.fourth_book, Hp1LumosExit.final_crossing,
     Hp1LumosExit.dungeon_entrance),
    ("potions", Hp1Potions.trapdoor, Hp1Potions.block_room),
    ("stones", Hp1Stones.third_book, Hp1Stones.fourth_book, Hp1Stones.baron_loss),
    ("bark", Hp1Bark.second_ingredient),
    ("wall", Hp1Wall.wall_book, Hp1Wall.upper_book),
    ("mucus", Hp1Mucus.third_ingredient),
    ("gallery", Hp1Gallery.missed_platform, Hp1Gallery.gallery_book),
    ("dittany", Hp1Dittany.fourth_ingredient, Hp1Dittany.enter_chase),
    ("troll", Hp1Troll.chase_book),
    ("bathroom", Hp1Bathroom.bathroom_fight),
    ("second_match", Hp1SecondMatch.second_win),
    ("sneak", Hp1Sneak.caught, Hp1Sneak.first_book),
    ("stacks", Hp1Stacks.second_book),
    ("library", Hp1Library.third_book),
    ("tower", Hp1Tower.tower),
    ("return_book", Hp1Return.fourth_book),
    ("mirror", Hp1Mirror.fifth_book),
    ("fluffy", Hp1Vault.cloak_exit),
    ("fluffy_book", Hp1Fluffy.fluffy_book),
    ("snare", Hp1Fluffy.fluffy_fight),
    ("flykeys", Hp1Snare.snare),
    ("chess", Hp1FlyKeys.flykeys),
    ("chess_book", Hp1Chess.chess_book),
    ("final", Hp1Chess.chess),
    ("potion_book", Hp1Final.potion_book),
    ("quirrell_book", Hp1Final.potion_puzzle),
    ("mirror_book", Hp1Final.block_chamber),
)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def verify_history(folder, path, stages, identity):
    """Require every predecessor back to New Game, including both saved files."""
    if path.parent.parent != folder or path.name != "checkpoint.json":
        raise ValueError("Use a checkpoint in this build's hp1_campaign_chain artifacts")
    receipts = {digest(p): p for p in folder.glob("checkpoint-*/checkpoint.json")}
    previous = digest(path)
    for expected in reversed(stages):
        if previous not in receipts:
            raise ValueError(f"Missing receipt for {expected}")
        checkpoint = receipts[previous]
        record = json.loads(checkpoint.read_bytes())
        slot = {name: (checkpoint.parent / name).read_bytes() for name in Hp1Resume.SLOT}
        if (record["stage"] != expected or record["files"] != Hp1Resume.hashes(slot)
                or any(record[key] != value for key, value in identity.items())):
            raise ValueError(f"Invalid {expected} checkpoint in {checkpoint}")
        previous = record["source"]
    if previous is not None:
        raise ValueError("New Game has an unexpected predecessor")


def recover(binary, root, path):
    folder = Path(os.environ["HP2_ARTIFACT_DIR"]).resolve()
    path = path.resolve()
    stage, files = Hp1Resume.load_checkpoint(binary, root, path)
    stages = [group[0] for group in ROUTE]
    start = stages.index(stage) + 1
    if start == len(stages):
        raise ValueError("The supplied chain has no remaining segments")
    verify_history(folder, path, stages[:start], Hp1Resume.identity(binary, root))
    return start, files, digest(path)


def campaign(binary, root, path=None):
    start, files, source = recover(binary, root, path) if path else (0, None, None)
    for stage, *segments in ROUTE[start:]:
        for segment in segments:
            print(f"HP1 chain to {stage} via {segment.__module__}.{segment.__name__}", flush=True)
            files = segment(binary, root, files)
        receipt = Hp1Resume.save_checkpoint(binary, root, stage, files, source=source)
        source = digest(receipt)
        restored, files = Hp1Resume.load_checkpoint(binary, root, receipt)
        if restored != stage:
            raise RuntimeError(f"Unexpected stage in {receipt}")
    stages = [group[0] for group in ROUTE]
    verify_history(Path(os.environ["HP2_ARTIFACT_DIR"]).resolve(), receipt.resolve(), stages,
                   Hp1Resume.identity(binary, root))
    print(f"HP1 campaign verified from New Game through {stages[-1]} in {len(stages)} stages")


if __name__ == "__main__":
    campaign(*map(Path, sys.argv[1:]))
