"""Compare a Rust package census against the independent schema-v2 HP1 audit."""
import json
import os
import sys
from pathlib import Path


def texture_rows(root, packages):
    """Locate the start of the mip arrays with the shared property reader."""
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "Build"))
    from smoke_maps import _package79, _tagged_properties

    for package in packages:
        relative = package["path"]
        data = None
        for index, export in enumerate(package["exports"]):
            if export["class_path"] != "Engine.Texture":
                continue
            if data is None:
                data = (root / relative).read_bytes()
                reader = _package79.PackageReader(relative, data)
                names = [{"text": n.text} for n in reader.parse_names(reader.parse_summary())[0]]
            info = export["payload"]
            payload = data[info["offset"]:info["end"]]
            tags, start = _tagged_properties(payload, names, relative, export["object_path"])
            props = {name.lower(): value for name, _, value in tags}
            compressed = "bhascomp" in props
            if ("palette" not in props or props.get("format", b"\x00") != b"\x00"
                    or props.get("compformat") != (b"\x03" if compressed else None)):
                raise ValueError(f"unexpected HP1 texture type in {export['object_path']}")
            yield f"{relative}\t{index}\t{start}\t{int(compressed)}\n"


def compare(oracle: Path, report: Path) -> None:
    audit = json.loads(oracle.read_bytes())
    if audit["schema_version"] != 2 or len(audit["packages"]) != 242:
        raise ValueError("expected a complete HP1 schema-v2 audit")
    with report.open(encoding="utf-8") as stream:
        def check(*fields):
            actual = stream.readline().rstrip("\n").split("\t")
            if actual != list(map(str, fields)):
                raise ValueError(f"{package['path']}: {actual!r} differs from {fields!r}")

        for package in audit["packages"]:
            check("P", package["path"], package["version"], package["licensee"],
                  package["package_flags"], package["name_count"], package["import_count"],
                  package["export_count"])
            for _ in range(package["import_count"]):
                if not stream.readline().startswith("I\t"):
                    raise ValueError(f"{package['path']}: missing import")
            natives = iter(package["native_functions"])
            for export in package["exports"]:
                fields = stream.readline().rstrip("\n").split("\t")
                payload = export["payload"] or {}
                if (len(fields) != 8 or fields[:3] != [
                    "E", export["object_path"], export["class_path"]
                ] or int(fields[4]) != payload.get("size", 0)
                        or (payload and int(fields[3]) != payload["offset"])):
                    raise ValueError(f"{package['path']}: export mismatch {fields!r} for {export['object_path']}")
                if fields[5] and next(natives, None) != {
                    "object_path": fields[1], "native_index": int(fields[5])
                }:
                    raise ValueError(f"{fields[1]}: native mismatch")
            if next(natives, None) is not None:
                raise ValueError(f"{package['path']}: missing native")
        if stream.read(1):
            raise ValueError("extra Rust package rows")


    with report.with_name("textures.tsv").open("w", encoding="utf-8") as out:
        out.writelines(texture_rows(Path(os.environ["HP1_TEST_DATA_ROOT"]), audit["packages"]))


if __name__ == "__main__":
    compare(Path(sys.argv[1]), Path(sys.argv[2]))
