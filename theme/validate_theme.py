#!/usr/bin/env python3
"""Structural validation for the experimental NULLARCH MTZ package."""
from __future__ import annotations

import sys
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path

PACKAGE = Path(sys.argv[1] if len(sys.argv) > 1 else "Plasma_Core_Nullarch.mtz")
REQUIRED = {
    "description.xml",
    "wallpaper/default_wallpaper.jpg",
    "wallpaper/default_lock_wallpaper.jpg",
    "preview/preview_launcher_0.jpg",
    "preview/preview_lockscreen_0.jpg",
}


def main() -> int:
    if not PACKAGE.is_file():
        raise SystemExit(f"FAIL: package not found: {PACKAGE}")

    with zipfile.ZipFile(PACKAGE) as archive:
        bad = archive.testzip()
        if bad:
            raise SystemExit(f"FAIL: corrupt ZIP member: {bad}")

        names = archive.namelist()
        if len(names) != len(set(names)):
            raise SystemExit("FAIL: duplicate paths found in package")

        missing = sorted(REQUIRED - set(names))
        if missing:
            raise SystemExit("FAIL: missing package entries: " + ", ".join(missing))

        try:
            root = ET.fromstring(archive.read("description.xml"))
        except ET.ParseError as exc:
            raise SystemExit(f"FAIL: description.xml is invalid: {exc}")

        if root.tag not in {"MIUI-Theme", "theme"}:
            raise SystemExit(f"FAIL: unexpected description root: {root.tag}")

        for name in sorted(REQUIRED):
            if name.endswith(".jpg"):
                data = archive.read(name)
                if not data.startswith(b"\\xff\\xd8\\xff"):
                    raise SystemExit(f"FAIL: not a JPEG image: {name}")

    print("PASS: MTZ is a readable ZIP archive.")
    print("PASS: package paths are unique and required entries are present.")
    print("PASS: description.xml is well-formed.")
    print("PASS: wallpaper and preview files have JPEG signatures.")
    print("NOTE: This does not certify Xiaomi/HyperOS import compatibility.")
    print("NOTE: SystemUI, MAML lockscreen and icon overlays are not included yet.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
