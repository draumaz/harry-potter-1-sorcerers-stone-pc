"""Join US package declarations with live HP1 linker evidence, retaining gaps."""

import csv
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile


def reconcile(worker):
    artifacts = Path(os.environ["HP2_ARTIFACT_DIR"])
    tests = artifacts.parents[1]
    inventory = tests / "hp1_native_inventory/Artifacts/inventory.tsv"
    with inventory.open(encoding="utf-8") as stream:
        rows = list(csv.DictReader(stream, delimiter="\t"))
    bound = {}
    loaded = set()

    def collect(layout):
        for cls in json.loads(layout.read_bytes())["classes"]:
            package = cls["package_path"]
            loaded.add(package)
            bound[package, cls["identity"].lower()] = cls["super"] or ""
            for function in cls["functions"]:
                if function["function_flags"] & 0x400:
                    bound[package, function["identity"].lower()] = str(function["native_index"])

    for test in ("hp1_map_class_bind", "hp1_auxiliary_class_bind"):
        folder = tests / test / "Artifacts"
        layout = folder / (folder / "layout.txt").read_text(encoding="utf-8")
        collect(layout)

    # A failed bind invalidates the current owner. Start fresh for each
    # remaining script package and keep its complete first failure.
    probes = Path(tempfile.mkdtemp(dir=artifacts))
    gaps = {}
    for package in sorted({r["package"] for r in rows} - loaded):
        if package == "Textures/Editor.utx":
            gaps[package] = "DUPLICATE_EDITOR_TEXTURE_EXPORT"
            continue
        output = probes / (Path(package).stem + ".json")
        subprocess.run([worker, "--ignored", "--exact", "hp1_package_probe"], check=True,
                       env=dict(os.environ, HP1_PROBE_PACKAGE=package, HP1_PROBE_OUTPUT=str(output)))
        if package == "System/Editor.u":
            collect(output)
            if package not in loaded:
                raise ValueError("Editor layout missing")
            continue
        error = output.with_suffix(".log")
        if not error.exists():
            raise ValueError(f"Review new successful layout for {package}")
        gaps[package] = error.read_text(encoding="utf-8").splitlines()[0]
    expected = {
        "System/IpDrv.u": "InternetLink.Validate",
        "System/IpServer.u": "InternetLink.Validate",
        "System/UBrowser.u": "InternetLink.Validate",
        "System/UWeb.u": "InternetLink.Validate",
    }
    blockers = {name: f"Core native function has no Rust binding: {method}"
                for name, method in expected.items()}
    blockers["Textures/Editor.utx"] = "DUPLICATE_EDITOR_TEXTURE_EXPORT"
    if gaps != blockers:
        raise ValueError(f"Unexpected HP1 package blockers {gaps}")
    if len(bound) != 1174 + 327:
        raise ValueError(f"Incomplete HP1 reflection census {len(bound)}")
    print(f"Bound {len(bound)} declarations, package gaps {gaps}", flush=True)

    with (artifacts / "bindings.tsv").open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream, delimiter="\t")
        writer.writerow([*rows[0], "binding", "package_blocker"])
        for row in rows:
            package = row["package"]
            if package in gaps:
                reason = "OUTSIDE_SCRIPT_ROOT" if package.endswith(".utx") else "PACKAGE_LOAD_FAILED"
            else:
                value = bound.pop((package, row["identity"].lower()))
                if value.lower() != row["parent_or_ordinal"].lower():
                    raise ValueError(f"Layout disagrees with export {row['identity']} ({value})")
                reason = "BOUND"
            writer.writerow([*row.values(), reason, gaps.get(package, "")])
    if bound:
        raise ValueError(f"Missing declaration for {next(iter(bound))}")


if __name__ == "__main__":
    reconcile(sys.argv[1])
