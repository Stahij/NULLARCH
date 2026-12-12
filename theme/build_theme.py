#!/usr/bin/env python3
"""Build an experimental, wallpaper-first NULLARCH MTZ package.

Only package structure and static wallpaper assets are generated here.
SystemUI, lockscreen MAML and icon overlays are intentionally not fabricated.
"""
from __future__ import annotations

import math
import random
import shutil
import zipfile
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter

ROOT = Path(__file__).resolve().parent
ASSETS = ROOT / "assets" / "theme"
OUTPUT = ROOT / "Plasma_Core_Nullarch.mtz"
WORK = ROOT / ".theme-build"
W, H = 1080, 2400


def make_wallpaper(destination: Path, source_name: str) -> None:
    source = ASSETS / source_name
    if source.is_file():
        shutil.copy2(source, destination)
        return

    image = Image.new("RGB", (W, H), (5, 5, 8)).convert("RGBA")
    rng = random.Random(42)
    stars = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw = ImageDraw.Draw(stars)
    for _ in range(260):
        x, y = rng.randrange(18, W - 18), rng.randrange(30, H - 30)
        r = rng.choice((1, 1, 2))
        a = rng.randrange(45, 145)
        color = (255, 216, 117, a) if rng.random() < .22 else (225, 230, 245, a)
        draw.ellipse((x-r, y-r, x+r, y+r), fill=color)
    image = Image.alpha_composite(image, stars)

    cx, cy = W // 2, int(H * .47)
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    for radius, color in [
        (430, (150, 5, 30, 34)),
        (330, (255, 25, 45, 58)),
        (235, (255, 30, 45, 92)),
        (145, (245, 196, 81, 105)),
        (72, (255, 225, 150, 165)),
    ]:
        gd.ellipse((cx-radius, cy-radius, cx+radius, cy+radius), fill=color)
    glow = glow.filter(ImageFilter.GaussianBlur(58))
    image = Image.alpha_composite(image, glow)

    rings = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    rd = ImageDraw.Draw(rings)
    for radius, color, width in [
        (235, (245, 196, 81, 185), 3),
        (295, (255, 30, 45, 150), 2),
        (365, (255, 216, 117, 105), 2),
    ]:
        rd.ellipse((cx-radius, cy-radius, cx+radius, cy+radius),
                   outline=color, width=width)
    for start, end, radius, color in [
        (18, 88, 255, (255, 216, 117, 220)),
        (194, 278, 255, (255, 30, 45, 220)),
        (112, 170, 325, (245, 196, 81, 165)),
        (290, 350, 325, (255, 30, 45, 175)),
    ]:
        rd.arc((cx-radius, cy-radius, cx+radius, cy+radius),
               start=start, end=end, fill=color, width=4)
    image = Image.alpha_composite(image, rings.filter(ImageFilter.GaussianBlur(1)))
    image.convert("RGB").save(destination, "JPEG", quality=94, subsampling=0)


def write_description(path: Path) -> None:
    # MIUI-Theme is the format emitted by Xiaomi's official editor guide.
    xml = """<?xml version="1.0" encoding="UTF-8"?>
<MIUI-Theme>
  <title>NULLARCH Plasma Core</title>
  <designer>NULLARCH</designer>
  <author>NULLARCH</author>
  <version>0.1.0</version>
  <uiVersion>15</uiVersion>
  <description>Obsidian, crimson plasma and warm gold. Experimental wallpaper package.</description>
</MIUI-Theme>
"""
    path.write_text(xml, encoding="utf-8")


def build() -> Path:
    if WORK.exists():
        shutil.rmtree(WORK)
    package = WORK / "package"
    wallpaper = package / "wallpaper"
    preview = package / "preview"
    wallpaper.mkdir(parents=True)
    preview.mkdir(parents=True)

    write_description(package / "description.xml")
    home = wallpaper / "default_wallpaper.jpg"
    lock = wallpaper / "default_lock_wallpaper.jpg"
    make_wallpaper(home, "default_wallpaper.jpg")
    make_wallpaper(lock, "default_lock_wallpaper.jpg")

    for name in ("preview_launcher_0.jpg", "preview_lockscreen_0.jpg"):
        shutil.copy2(home, preview / name)

    if OUTPUT.exists():
        OUTPUT.unlink()
    with zipfile.ZipFile(OUTPUT, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for item in sorted(package.rglob("*")):
            if item.is_file():
                archive.write(item, item.relative_to(package).as_posix())

    shutil.rmtree(WORK)
    return OUTPUT


if __name__ == "__main__":
    result = build()
    print(f"Built experimental MTZ: {result.name} ({result.stat().st_size} bytes)")
