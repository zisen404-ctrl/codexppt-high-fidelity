#!/usr/bin/env python3
"""Create side-by-side, overlay, and absolute-difference images for two slide renders."""
from __future__ import annotations
import argparse
from pathlib import Path
from PIL import Image, ImageChops


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("reference")
    ap.add_argument("rendered")
    ap.add_argument("--out-dir", default="comparison")
    ap.add_argument("--prefix", default="slide")
    args = ap.parse_args()

    ref = Image.open(args.reference).convert("RGBA")
    cur = Image.open(args.rendered).convert("RGBA")
    if cur.size != ref.size:
        cur = cur.resize(ref.size, Image.Resampling.LANCZOS)

    out = Path(args.out_dir)
    out.mkdir(parents=True, exist_ok=True)

    side = Image.new("RGBA", (ref.width * 2, ref.height), "white")
    side.paste(ref, (0, 0))
    side.paste(cur, (ref.width, 0))
    side.convert("RGB").save(out / f"{args.prefix}_side_by_side.png")

    overlay = Image.blend(ref, cur, 0.5)
    overlay.convert("RGB").save(out / f"{args.prefix}_overlay.png")

    diff = ImageChops.difference(ref.convert("RGB"), cur.convert("RGB"))
    diff.save(out / f"{args.prefix}_diff.png")


if __name__ == "__main__":
    main()
