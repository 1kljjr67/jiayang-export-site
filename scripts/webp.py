#!/usr/bin/env python3
"""Refresh images/*.webp from the jpg or png with the same name.

Overwrite images/<name>.jpg (or .png), then run:
    python3 scripts/webp.py
"""
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[1] / "images"

def main():
    n = 0
    for src in sorted(ROOT.iterdir()):
        if src.suffix.lower() not in {".jpg", ".jpeg", ".png"}:
            continue
        if src.name.startswith("."):
            continue
        im = Image.open(src)
        if im.mode not in ("RGB", "RGBA"):
            im = im.convert("RGBA" if "A" in im.mode else "RGB")
        dest = src.with_suffix(".webp")
        im.save(dest, "WEBP", quality=76, method=4)
        n += 1
        print(f"{dest.name}  {im.size[0]}x{im.size[1]}")
    print(f"{n} webp files")

if __name__ == "__main__":
    main()
