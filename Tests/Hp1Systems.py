"""US retail dependency and input evidence. Never count a map import as a boot."""
import json
import os
from pathlib import Path
import sys


def inventory(rows: Path, root: Path):
    maps = {}
    spells = set()
    references = set()
    with rows.open(encoding="utf-8") as stream:
        for line in stream:
            fields = line.rstrip("\n").split("\t")
            if fields[0] == "P":
                package = fields[1]
                if package.endswith(".unr"):
                    maps[package] = set()
            elif fields[0] == "I":
                references.add(fields[1])
                if package in maps:
                    maps[package].add(fields[1].split(".")[0])
            elif fields[0] == "E" and fields[2] == "Core.Class" and fields[6] == "HPBase.baseSpell":
                spells.add(fields[1])
    if len(maps) != 41 or len(spells) != 22 or "HPBase.baseHarry.bBroomAction" not in references:
        raise ValueError("incomplete HP1 map, spell or broom evidence")
    for house in ("Huffle", "Raven", "Slyth"):
        for suffix in "ABC":
            if "HarryPotter" not in maps[f"Maps/Quid_{house}{suffix}.unr"]:
                raise ValueError(f"missing game import in {house}{suffix}")
    bindings = {}
    for line in (root / "System/DefUser.ini").read_bytes().decode("latin1").splitlines():
        key, _, value = line.partition("=")
        bindings[key] = value.lower()
    for key, action in (("Aliases[8]", "bbroomaction"), ("RightMouse", "bbroomboost"),
                        ("LeftMouse", "bbroombrake"), ("Up", "bbroompitchup"), ("Down", "bbroompitchdown")):
        if f"button {action}" not in bindings[key]:
            raise ValueError(f"missing HP1 default action {action} for {key}")
    return {"profile": "data-hp1", "direct_spell_subclasses": sorted(spells),
            "imported_spells": sorted(spells & references),
            "maps": {p: {"imports": sorted(names)} for p, names in maps.items()}}


if __name__ == "__main__":
    if sys.argv[1] == "--spells":
        sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "Build"))
        from collections import Counter
        from spell_interaction_audit import hp1_triggers

        report = hp1_triggers(Path(sys.argv[2]))
        print(report["summary"], flush=True)
        if len(report["maps"]) != 41 or report["summary"] != {
                "hpbase.spelltrigger": 216, "hpbase.spelllearntrigger": 5}:
            raise ValueError("incorrect HP1 active spell trigger inventory")
        actors = [actor for group in report["maps"].values() for actor in group]
        vulnerabilities = Counter(actor["vulnerability_override"] for actor in actors
                                  if actor["class"].casefold() == "hpbase.spelltrigger")
        if vulnerabilities != {"SPELL_Flipendo": 118, "SPELL_Alohomora": 80,
                                "SPELL_Lumos": 17, "SPELL_Incendio": 1}:
            raise ValueError("incorrect HP1 spell vulnerability overrides")
        lessons = {actor["spell_class_override"] for actor in actors
                   if actor["class"].casefold() == "hpbase.spelllearntrigger"}
        if lessons != {"HPBase.spellIncendio", "HPBase.spelllumas", "HPBase.spellFlip",
                       "HPBase.spellAloho", "HPBase.SPELLLEV"}:
            raise ValueError("incorrect HP1 spell learning classes")
    else:
        report = inventory(Path(sys.argv[1]), Path(sys.argv[2]))
    path = Path(os.environ["HP2_ARTIFACT_DIR"]) / "systems.json"
    path.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
