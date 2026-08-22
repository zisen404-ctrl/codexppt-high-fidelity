#!/usr/bin/env python3
"""Validate CodexPPT per-slide spec against the high-fidelity reconstruction gate."""
from __future__ import annotations
import argparse
import json
from pathlib import Path
import sys

REQUIRED_ELEMENT_FIELDS = ("id", "type", "implementation", "z_order")


def fail(msg: str, errors: list[str]) -> None:
    errors.append(msg)


def validate(path: Path) -> list[str]:
    errors: list[str] = []
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except Exception as e:
        return [f"Invalid JSON: {e}"]

    for key in ("slide", "reference", "elements", "coverage_audit"):
        if key not in data:
            fail(f"Missing top-level field: {key}", errors)

    ref = data.get("reference", {})
    for key in ("width_px", "height_px"):
        if key not in ref:
            fail(f"reference.{key} is required", errors)

    elements = data.get("elements", [])
    ids: set[str] = set()
    for idx, el in enumerate(elements):
        prefix = f"elements[{idx}]"
        for field in REQUIRED_ELEMENT_FIELDS:
            if field not in el:
                fail(f"{prefix}: missing {field}", errors)
        if "bbox_px" not in el and "geometry_px" not in el:
            fail(f"{prefix}: EVERY visible element needs bbox_px or geometry_px", errors)
        eid = el.get("id")
        if eid:
            if eid in ids:
                fail(f"{prefix}: duplicate id {eid}", errors)
            ids.add(eid)
        if "bbox_px" in el:
            bbox = el["bbox_px"]
            for k in ("x", "y", "w", "h"):
                if k not in bbox:
                    fail(f"{prefix}.bbox_px: missing {k}", errors)
            if bbox.get("w", 0) < 0 or bbox.get("h", 0) < 0:
                fail(f"{prefix}.bbox_px: width/height cannot be negative", errors)
        if el.get("type") == "text" and "text" not in el:
            fail(f"{prefix}: text element missing exact text content", errors)

    audit = data.get("coverage_audit", {})
    expected = audit.get("expected_visible_elements")
    registered = audit.get("registered_elements")
    unreg = audit.get("unregistered_visible_elements", [])
    gate = audit.get("gate_passed")
    if registered is not None and registered != len(elements):
        fail(f"coverage_audit.registered_elements={registered} but elements has {len(elements)} records", errors)
    if expected is not None and registered is not None and expected != registered:
        fail(f"coverage mismatch: expected {expected}, registered {registered}", errors)
    if unreg:
        fail(f"unregistered visible elements remain: {unreg}", errors)
    if gate is not True:
        fail("coverage_audit.gate_passed must be true before reconstruction", errors)

    return errors


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("spec", nargs="+")
    args = ap.parse_args()
    any_error = False
    for raw in args.spec:
        p = Path(raw)
        errors = validate(p)
        if errors:
            any_error = True
            print(f"FAIL {p}")
            for e in errors:
                print(f"  - {e}")
        else:
            print(f"PASS {p}")
    sys.exit(1 if any_error else 0)


if __name__ == "__main__":
    main()
