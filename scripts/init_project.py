#!/usr/bin/env python3
"""Create a standard CodexPPT project directory."""
from pathlib import Path
import argparse

DIRS = [
    "reference/pages",
    "input",
    "slide_specs",
    "assets/svg/icons",
    "assets/svg/connectors",
    "assets/png/backgrounds",
    "assets/png/logos",
    "assets/png/watermarks",
    "rendered",
    "comparison",
    "qa",
    "output",
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("path")
    args = ap.parse_args()
    root = Path(args.path)
    for d in DIRS:
        (root / d).mkdir(parents=True, exist_ok=True)
    manifest = root / "assets" / "manifest.csv"
    if not manifest.exists():
        manifest.write_text("slide,element,source,bbox,format,implementation,editable,notes\n", encoding="utf-8")
    # Seed slide specification starter files.
    template_root = Path(__file__).resolve().parents[1] / "assets" / "templates"
    for name in ("slide_spec_template.json", "slide_spec.schema.json"):
        src = template_root / name
        dst = root / "slide_specs" / name
        if src.exists() and not dst.exists():
            dst.write_text(src.read_text(encoding="utf-8"), encoding="utf-8")

    print(root.resolve())


if __name__ == "__main__":
    main()
