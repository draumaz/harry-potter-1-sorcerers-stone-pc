"""Install the optional open fonts for the Linux player's current profile."""
import hashlib
import os
from pathlib import Path
import tempfile
import urllib.request


# Use fixed upstream versions and retain the original notices with each face.
SOURCE = "https://raw.githubusercontent.com/google/fonts/d50d12f162efc7bde4ce60f64b03949c56c9f317/ofl"
FILES = {
    "Cinzel-OFL.txt": ("cinzel/OFL.txt",
                       "f2b3029aba64c378bf0963b62945eee15e564fe4330b934c8f2eb058282b5e83"),
    "SourceSans3-OFL.txt": ("sourcesans3/OFL.txt",
                            "09746787287a289323b0ec3cff4d1a4a801331b82b7207c1e186f5d26619a392"),
    "Cinzel.ttf": ("cinzel/Cinzel%5Bwght%5D.ttf",
                   "f4d83d34d1f6c741193e4acf4b3dff9531e5a67b6aa65228d00a7db72a4e0f34"),
    "SourceSans3.ttf": ("sourcesans3/SourceSans3%5Bwght%5D.ttf",
                        "042fe2cc0b933e328410d7acbd0aa6a1873dca5aef81875f4bc214b08825c7b9"),
}
MAX_BYTES = 4 * 1024 * 1024


def install(directory: Path) -> None:
    directory.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=directory) as tmp:
        pending = []
        for name, (source, expected) in FILES.items():
            dest = directory / name
            if dest.is_symlink() or dest.exists():
                if (not dest.is_symlink() and dest.is_file() and dest.stat().st_size <= MAX_BYTES
                        and hashlib.sha256(dest.read_bytes()).hexdigest() == expected):
                    continue
                raise ValueError(f"Move the existing file aside before installing fonts: {dest}")
            with urllib.request.urlopen(f"{SOURCE}/{source}", timeout=30) as response:
                payload = response.read(MAX_BYTES + 1)
            if len(payload) > MAX_BYTES or hashlib.sha256(payload).hexdigest() != expected:
                raise ValueError(f"Unexpected contents for {name}. No fonts were installed.")
            (Path(tmp) / name).write_bytes(payload)
            pending.append(name)
        # Install only verified files. Never replace an existing user font.
        for name in pending:
            (directory / name).hardlink_to(Path(tmp) / name)


if __name__ == "__main__":
    home = Path(os.environ.get("XDG_DATA_HOME", ""))
    if not home.is_absolute():
        home = Path.home() / ".local/share"
    target = home / "harry-potter-1/User/MenuArt"
    try:
        install(target)
    except (OSError, ValueError) as error:
        raise SystemExit(f"Could not install menu fonts. {error}") from error
    print(f"Cinzel and Source Sans 3 are ready in {target}")
