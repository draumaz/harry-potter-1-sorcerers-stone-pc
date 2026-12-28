"""Audit HP1 script inputs before layout recovery. Never emits source or bytecode."""

from collections import Counter, defaultdict
import json
import os
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "Build"))
import package79_reference as package
from prepare_hp1_data import check_tree, load_manifest
from script_port import recovery_order


KINDS = {"Core.Class": "classes", "Core.Function": "functions", "Core.State": "states",
         "Core.Enum": "enums", "Core.Struct": "structs"}
NETWORK = {"System/IpDrv.u", "System/IpServer.u", "System/UBrowser.u", "System/UWeb.u"}


def rust_rows(path):
    packages = {}
    current = None
    with path.open(encoding="utf-8") as report:
        for number, line in enumerate(report, 1):
            columns = line.rstrip("\n").split("\t")
            if columns[0] == "P" and len(columns) == 8:
                name = columns[1]
                if name in packages:
                    raise ValueError(f"Duplicate Rust package {name}")
                header = list(map(int, columns[2:]))
                current = (header, [], [])
                packages[name] = current
            elif current and columns[0] == "I" and len(columns) == 2 and not current[2]:
                current[1].append(columns[1])
            elif current and columns[0] == "E" and len(columns) == 8:
                # Preserve every export index without retaining unrelated asset names.
                current[2].append(columns[1:] if columns[2] in KINDS else None)
            else:
                raise ValueError(f"Malformed Rust package report at line {number}")
    return packages


def inspect(root, rows):
    manifest = load_manifest(root)
    check_tree(root, manifest)
    rust = rust_rows(rows)
    inputs = {e["path"]: e["sha256"] for e in manifest["files"]
              if (root / e["path"]).suffix.lower() in {".u", ".utx", ".unr", ".uax", ".umx"}}
    if len(inputs) != 242 or set(inputs) != set(rust):
        raise ValueError("Installed package set differs from the Rust package reader")

    totals, network = Counter(), Counter()
    by_name = defaultdict(list)
    containers, native, excluded = [], [], []
    for name, digest in sorted(inputs.items()):
        reader = package.PackageReader(name, (root / name).read_bytes())
        parsed = reader.parse()
        resolve = parsed.resolver
        header, rust_imports, rust_definitions = rust[name]
        if header != [parsed.summary[k] for k in ("version", "licensee", "package_flags")] + [
                len(parsed.names), len(parsed.imports), len(parsed.exports)]:
            raise ValueError(f"{name}: package header disagreement")
        paths = [resolve.import_path(i) for i in range(len(parsed.imports))]
        if paths != rust_imports:
            raise ValueError(f"{name}: import identities or order differ")
        imports = sorted({path.split(".")[0] for path in paths})
        counts = dict.fromkeys([*KINDS.values(), "native"], 0)
        actual = []
        for index, export in enumerate(parsed.exports):
            kind = "Core.Class" if export.class_ref == 0 else resolve.ref_path(export.class_ref)
            if kind not in KINDS:
                actual.append(None)
                continue
            counts[KINDS[kind]] += 1
            identity = resolve.export_path(index)
            ordinal = ""
            if kind == "Core.Function":
                terminal = reader.parse_function_terminal(export)
                if terminal["function_flags"] & package.FUNCTION_FLAG_NATIVE:
                    counts["native"] += 1
                    ordinal = str(terminal["native_index"])
                    if name in NETWORK:
                        native.append({"package": name, "identity": identity, "export_index": index,
                                       "native_index": int(ordinal), "flags": terminal["function_flags"]})
            actual.append([identity, kind, str(export.serial_offset), str(export.serial_size),
                           ordinal, resolve.ref_path(export.super_ref) or "", str(export.object_flags)])
        if actual != rust_definitions:
            raise ValueError(f"{name}: script declaration order, span, flags, parent or ordinal differs")
        record = {"path": name, "package": reader.package_name, "sha256": digest,
                  "version": parsed.summary["version"], "imports": imports, "counts": counts}
        by_name[reader.package_name.casefold()].append(name)
        totals.update(counts)
        if name in NETWORK:
            network.update(counts)
        # Only the System package is a script root. Keep the similarly named
        # texture package and its declarations visible in the discrepancy report.
        if name == "Textures/Editor.utx":
            excluded.append(record)
        else:
            containers.append(record)

    collisions = {name: paths for name, paths in by_name.items() if len(paths) > 1}
    if collisions != {"editor": ["System/Editor.u", "Textures/Editor.utx"]}:
        raise ValueError(f"Review ambiguous package identities: {collisions}")
    if totals != {"classes": 1259, "functions": 4933, "states": 560,
                  "structs": 64, "enums": 82, "native": 371}:
        raise ValueError(f"Unexpected US definition count: {totals}")
    if network != {"classes": 73, "functions": 519, "states": 10,
                   "structs": 2, "enums": 5, "native": 31}:
        raise ValueError(f"Incomplete network package census: {network}")
    if (excluded[0]["counts"] != {"classes": 12, "functions": 33, "states": 0,
                                  "structs": 1, "enums": 1, "native": 13}
            or excluded[0]["version"] != 69):
        raise ValueError("Review the separate Editor texture declarations")
    system = [c for c in containers if c["path"].startswith("System/")]
    if len(system) != 29 or any(any(c["counts"].values()) for c in containers if c not in system):
        raise ValueError("Unexpected script containers outside System")
    # The generalized exporter requires an unambiguous package catalog.
    # Exercise the ordering stage only, without manufacturing linked layouts.
    ordered, groups = recovery_order(containers)
    needed = {c["package"] for c in ordered}
    owners = {c["package"] for c in system if any(c["counts"].values())}
    if not owners <= needed or not {"Core", "Engine", "HarryPotter", "HPBase"} <= owners:
        raise ValueError("Incomplete dependency order")
    expected = {c["path"] for c in system} | {"Textures/HPEdit.utx"}
    if ({c["path"] for c in ordered} != expected or len(ordered) != len(expected)
            or groups != [[c["package"]] for c in ordered]):
        raise ValueError("Unexpected US script dependency closure or cycle")
    seen = set()
    for item in ordered:
        deps = (set(item["imports"]) & needed) - {item["package"]}
        if not deps <= seen:
            raise ValueError(f"Out-of-order dependencies for {item['package']}: {sorted(deps - seen)}")
        seen.add(item["package"])
    return {"profile": "data-hp1", "packages_checked": len(inputs), "all": dict(totals),
            "system": dict(totals - Counter(excluded[0]["counts"])), "network": dict(network),
            "network_natives": native, "collisions": collisions, "outside_script_root": excluded,
            "dependency_groups": groups, "ordered_inputs": ordered, "compiled": False}


if __name__ == "__main__":
    result = inspect(Path(sys.argv[1]), Path(sys.argv[2]))
    dest = Path(os.environ["HP2_ARTIFACT_DIR"]) / "hp1-script-inputs.json"
    dest.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print("Matched HP1 script declarations in 242 packages. System totals", result["system"])
    print("Network declarations", result["network"])
    print("Dependency order", len(result["ordered_inputs"]), "inputs in",
          len(result["dependency_groups"]), "groups. No compiled catalog generated.")
