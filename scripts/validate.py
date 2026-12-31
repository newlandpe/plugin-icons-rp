#!/usr/bin/env python3
"""Validate the icon pack manifest and PNG assets."""

from __future__ import annotations

import json
import struct
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def main() -> int:
    manifest = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))
    header = manifest.get("header", {})
    modules = manifest.get("modules", [])
    if manifest.get("format_version") != 2 or not header.get("uuid"):
        raise ValueError("invalid resource pack manifest")
    if not any(module.get("type") == "resources" for module in modules):
        raise ValueError("manifest has no resources module")

    icons = sorted((ROOT / "textures/newland/icons").glob("*.png"))
    if not icons:
        raise ValueError("no form icons found")
    for path in icons:
        data = path.read_bytes()
        if len(data) < 24 or data[:8] != b"\x89PNG\r\n\x1a\n" or data[12:16] != b"IHDR":
            raise ValueError(f"invalid PNG: {path.relative_to(ROOT)}")
        width, height = struct.unpack(">II", data[16:24])
        if (width, height) != (16, 16):
            raise ValueError(f"expected 16x16 icon: {path.relative_to(ROOT)} ({width}x{height})")

    print(f"Validated manifest and {len(icons)} 16x16 form icons.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
