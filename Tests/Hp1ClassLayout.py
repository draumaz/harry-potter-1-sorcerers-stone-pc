"""Check live US HP1 reflection against the shared native field layout."""
import gzip
import json
import sys
from collections import Counter
from pathlib import Path


def check(report: Path) -> None:
    classes = json.loads(report.read_bytes())["classes"]
    counts = Counter(c["identity"].split(".")[0] for c in classes)
    if counts != {"Core": 7, "Engine": 110, "HarryPotter": 132, "HPBase": 105}:
        raise ValueError(f"incomplete HP1 base class census {counts}")
    # This is a test-only ABI comparison. No HP2 default or script data is loaded by the player.
    fixture = Path(__file__).resolve().parents[1] / "Build/ScriptInputs/retail-v1/layouts.json.gz"
    with gzip.open(fixture) as stream:
        shared = {c["identity"]: c for c in json.load(stream)["classes"]}
    actor = next(c for c in classes if c["identity"] == "Engine.Actor")
    field = "engine.actor.bpersistent"
    if (any(f["identity"].lower() == field for f in actor["fields"])
            or not any(f["identity"].lower() == field for f in shared["Engine.Actor"]["fields"])):
        raise ValueError("Unexpected persistent actor cache capability")
    # Compare native call shapes independently from storage. A successful
    # name/ordinal bind alone cannot detect a shorter argument list.
    differences = {}
    for cls in classes:
        functions = {f["identity"].lower(): f for f in shared.get(cls["identity"], {}).get("functions", [])}
        for function in cls["functions"]:
            if not function["function_flags"] & 0x400:
                continue
            name = function["identity"]
            other = functions.get(name.lower())
            if other is None:
                raise ValueError(f"{name} missing native counterpart")
            kinds = [f["kind"] for f in function["fields"]]
            target = [f["kind"] for f in other["fields"]]
            if kinds != target or function["num_parms"] != other["num_parms"]:
                differences[name] = [function["num_parms"], other["num_parms"]]
    report.with_suffix(".signatures.json").write_text(
        json.dumps(differences, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    if differences != {
        "Engine.Pawn.ClientHearSound": [5, 7],
        "Engine.Actor.StopSound": [2, 3],
        "Engine.Actor.PlaySound": [6, 8],
        "Engine.Actor.PlayOwnedSound": [6, 8],
        "Engine.Actor.DemoPlaySound": [6, 8],
        "Engine.Actor.CreateAnimChannel": [5, 6],
        "Engine.Canvas.DrawText": [2, 4],
    }:
        raise ValueError(f"unreviewed native parameter differences {differences}")
    adapted = {"Engine." + name for name in (
        "Actor", "Pawn", "ZoneInfo", "LevelInfo", "PlayerPawn", "Engine"
    )}
    keys = ("kind", "offset", "element_size", "array_dim", "bit_mask", "type_identity")
    matched = 0
    extended = 0
    for cls in classes:
        name = cls["identity"]
        if name not in adapted:
            continue
        native = shared[name]
        fields = {f["identity"].lower(): f for f in native["fields"]}
        for field in cls["fields"]:
            identity = field["identity"]
            other = fields.get(identity.lower())
            if other is None or other["kind"] != field["kind"]:
                start = field["offset"]
                end = start + field["array_dim"] * field["element_size"]
                if not native["properties_size"] <= start < end <= cls["properties_size"]:
                    raise ValueError(f"{identity} overlaps native storage or exceeds allocation")
                extended += 1
                continue
            for key in keys:
                if field[key] != other[key]:
                    raise ValueError(f"{identity} {key} differs from native layout")
            matched += 1
    if (matched, extended) != (620, 7):
        raise ValueError(f"unexpected shared/extension field counts {matched}/{extended}")


def check_auxiliary(report: Path) -> None:
    classes = json.loads(report.read_bytes())["classes"]
    expected = {
        "HPPuzzle.transPuzzle": "HPBase.basePuzzle",
        "HPSounds.WavSounds": "Engine.Actor",
        "HPSounds.PackSounds": "Engine.Actor",
        "UnrealShare.Eightball": "Engine.Weapon",
        "UnrealShare.BabyCowCarcass": "Engine.Pawn",
    }
    if len(classes) != len(expected) or {c["identity"]: c["super"] for c in classes} != expected:
        raise ValueError("Unexpected auxiliary classes or parent identities")


if __name__ == "__main__":
    if sys.argv[2:] == ["--auxiliary"]:
        check_auxiliary(Path(sys.argv[1]))
    else:
        check(Path(sys.argv[1]))
