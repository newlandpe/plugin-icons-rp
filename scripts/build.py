#!/usr/bin/env python3
"""Build reproducible NewLand Plugin Icons .mcpack and .zip archives."""

from __future__ import annotations

import hashlib
import shutil
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BUILD = ROOT / "build"
ICON_DIR = ROOT / "textures/newland/icons"
FILES = [ROOT / "manifest.json", ROOT / "pack_icon.png", *sorted(ICON_DIR.glob("*.png"))]


def build_archive(path: Path) -> None:
    with zipfile.ZipFile(path, "w", compression=zipfile.ZIP_STORED) as archive:
        for file in FILES:
            entry = zipfile.ZipInfo(file.relative_to(ROOT).as_posix(), (1980, 1, 1, 0, 0, 0))
            entry.compress_type = zipfile.ZIP_STORED
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            entry.extra = b""
            archive.writestr(entry, file.read_bytes())


def main() -> int:
    BUILD.mkdir(parents=True, exist_ok=True)
    mcpack = BUILD / "newland-plugin-icons.mcpack"
    zipped = BUILD / "newland-plugin-icons.zip"
    build_archive(mcpack)
    shutil.copyfile(mcpack, zipped)
    digest = hashlib.sha256(mcpack.read_bytes()).hexdigest()
    (BUILD / "SHA256SUMS.txt").write_text(
        f"{digest}  newland-plugin-icons.mcpack\n{digest}  newland-plugin-icons.zip\n",
        encoding="utf-8",
    )
    print(f"Built {mcpack} ({len(FILES)} files, sha256={digest})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
