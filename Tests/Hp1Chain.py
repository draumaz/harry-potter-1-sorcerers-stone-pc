"""Check each campaign save in order, with a verifiable path back to New Game."""

import filecmp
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
import Hp1Ending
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
    ("third_school_book", Hp1SchoolExit.third_book),
    ("school_exit", Hp1SchoolExit.across_courtyard),
    ("hall_book", Hp1LowerHall.hall_book),
    ("lower_hall", Hp1LowerHall.hall_exit),
    ("grounds", Hp1Grounds.snail_gates),
    ("greenhouse", Hp1Greenhouse.through_garden),
    ("incendio", Hp1Incendio.lesson_book),
    ("greenhouse_book", Hp1Herbology.star_book),
    ("herbology", Hp1Herbology.flying_pests),
    ("tree_book", Hp1Rain.tree_book),
    ("rain", Hp1Rain.courtyard),
    ("vine_book", Hp1Vines.vine_book),
    ("vines", Hp1Vines.upper_book),
    ("fountain", Hp1Fountain.grounds_return),
    ("takeoff", Hp1Chase.takeoff),
    ("chase", Hp1Chase.chase_win),
    ("forest_entry", Hp1Forest.leave_grounds),
    ("forest", Hp1Forest.climb_logs),
    ("forest_book", Hp1Bridges.second_book),
    ("bridges", Hp1Bridges.forest_exit),
    ("first_cave_book", Hp1FireCaves.first_book),
    ("fire_caves", Hp1FireCaves.second_book),
    ("third_cave_book", Hp1FireSeeds.third_book),
    ("fire_seeds", Hp1FireSeeds.fourth_book),
    ("fifth_cave_book", Hp1CaveReturn.fifth_book),
    ("cave_return", Hp1CaveReturn.cave_exit),
    ("first_match", Hp1CampaignMatch.win_match),
    ("stair_book", Hp1Lumos.stair_book),
    ("lumos", Hp1Lumos.learn_lumos),
    ("first_lumos_book", Hp1Gargoyles.first_book),
    ("second_lumos_book", Hp1Gargoyles.second_book),
    ("gargoyles", Hp1Gargoyles.encounter_loss, Hp1Gargoyles.third_book),
    ("fourth_lumos_book", Hp1LumosExit.fourth_book),
    ("last_lumos_book", Hp1LumosExit.final_crossing),
    ("lumos_exit", Hp1LumosExit.dungeon_entrance),
    ("trapdoor", Hp1Potions.trapdoor),
    ("potions", Hp1Potions.block_room),
    ("third_dungeon_book", Hp1Stones.third_book),
    ("stones", Hp1Stones.fourth_book, Hp1Stones.baron_loss),
    ("bark", Hp1Bark.second_ingredient),
    ("wall_book", Hp1Wall.wall_book),
    ("wall", Hp1Wall.upper_book),
    ("mucus", Hp1Mucus.third_ingredient),
    ("gallery", Hp1Gallery.missed_platform, Hp1Gallery.gallery_book),
    ("fourth_ingredient", Hp1Dittany.fourth_ingredient),
    ("dittany", Hp1Dittany.enter_chase),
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
    ("office", Hp1Ending.office_save),
)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def verify_history(folder, path, stages, identity):
    """Require every predecessor back to New Game, including both saved files."""
    if path.parent.parent != folder or path.name != "checkpoint.json":
        raise ValueError("Use a checkpoint in this build's hp1_campaign_chain artifacts")
    receipts = {digest(p): p for p in folder.glob("checkpoint-*/checkpoint.json")}
    previous = digest(path)
    verified = {}
    for expected in reversed(stages):
        if previous not in receipts:
            raise ValueError(f"Missing receipt for {expected}")
        checkpoint = receipts[previous]
        record = json.loads(checkpoint.read_bytes())
        slot = {name: (checkpoint.parent / name).read_bytes() for name in Hp1Resume.SLOT}
        if (record["stage"] != expected or record["files"] != Hp1Resume.hashes(slot)
                or any(record[key] != value for key, value in identity.items())):
            raise ValueError(f"Invalid {expected} checkpoint in {checkpoint}")
        verified[expected] = checkpoint.parent
        previous = record["source"]
    if previous is not None:
        raise ValueError("New Game has an unexpected predecessor")
    return verified


def compare_saves(binary, root, path, peer_binary, peer_path):
    """Read both chains independently with their own executable identities."""
    artifacts = Path(os.environ["HP2_ARTIFACT_DIR"]).resolve()
    local = artifacts.parents[1] / "hp1_campaign_chain" / "Artifacts"
    path, peer_path = path.resolve(), peer_path.resolve()
    peer = peer_path.parents[1]
    if peer.name != "Artifacts" or peer.parent.name != "hp1_campaign_chain" or local.samefile(peer):
        raise ValueError("Use a second build's hp1_campaign_chain artifacts")
    last = json.loads(path.read_bytes())["stage"]
    route = [group[0] for group in ROUTE]
    stages = route[:route.index(last) + 1]
    first = Hp1Resume.identity(binary, root)
    second = Hp1Resume.identity(peer_binary, root)
    if first["manifest"] != second["manifest"]:
        raise ValueError("The data manifest changed during comparison")
    left = verify_history(local, path, stages, first)
    right = verify_history(peer, peer_path, stages, second)
    report = [f'player {first["player"]}', f'peer {second["player"]}', f'manifest {first["manifest"]}']
    for stage in stages:
        for name in Hp1Resume.SLOT:
            a, b = left[stage] / name, right[stage] / name
            if a.samefile(b) or not filecmp.cmp(a, b, shallow=False):
                raise ValueError(f"Expected separate, byte-identical {name} files at {stage}")
            report.append(f"{stage} {name} {a.stat().st_size} {digest(a)}")
    log = artifacts / f"comparison-{digest(path)[:12]}-{digest(peer_path)[:12]}.txt"
    log.write_text("\n".join(report) + "\n", encoding="utf-8")
    print(f"Compared both slot files at {len(stages)} stages from New Game through {last}")


def read_chain(binary, root, path, folder):
    path = path.resolve()
    stage, files = Hp1Resume.load_checkpoint(binary, root, path)
    stages = [group[0] for group in ROUTE]
    start = stages.index(stage) + 1
    if start == len(stages) and stage != "office":
        raise ValueError("The supplied chain has no remaining segments")
    verify_history(folder, path, stages[:start], Hp1Resume.identity(binary, root))
    return start, files, digest(path)


def recover(binary, root, path):
    return read_chain(binary, root, path, Path(os.environ["HP2_ARTIFACT_DIR"]).resolve())


def compare(binary, root, path, mode):
    # Only read the campaign test's verified saves. Write comparison runs
    # and reports into the separately registered test's own artifacts.
    folder = Path(os.environ["HP2_ARTIFACT_DIR"]).resolve().parents[1]
    start, files, _ = read_chain(binary, root, path, folder / "hp1_campaign_chain" / "Artifacts")
    stage = ROUTE[start - 1][0]
    print(f"Validated {start} stages from New Game through {stage}", flush=True)
    if stage == "broom_school" and mode in ("--timing", "--aspect"):
        Hp1BroomSchool.compare_lesson(binary, root, files, mode)
    elif stage == "cave_return" and mode == "--match":
        Hp1CampaignMatch.compare_matches(binary, root, files)
    else:
        raise ValueError(f"Invalid comparison {mode} at {stage}")


def campaign(binary, root, path=None):
    start, files, source = recover(binary, root, path) if path else (0, None, None)
    receipt = path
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
    Hp1Ending.credits(binary, root, files)
    print(f"HP1 campaign verified from New Game through {len(stages)} saves and the credits")


if __name__ == "__main__":
    if len(sys.argv) == 7 and sys.argv[-1] == "--compare-saves":
        compare_saves(*map(Path, sys.argv[1:6]))
    elif len(sys.argv) == 5:
        compare(*map(Path, sys.argv[1:4]), sys.argv[4])
    else:
        campaign(*map(Path, sys.argv[1:]))
