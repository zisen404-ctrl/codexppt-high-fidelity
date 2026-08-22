# CodexPPT High-Fidelity

A Codex skill for rebuilding, repairing, extracting assets from, and visually QA'ing PowerPoint presentations against flattened references such as PNG, JPG, and PDF files.

## What it does

- Rebuilds reference slides as editable PowerPoint content.
- Repairs an existing deck without discarding usable work.
- Extracts reusable SVG and raster assets.
- Produces render, overlay, and diff artifacts for visual QA.
- Requires explicit per-slide pixel specifications before reconstruction.
- Prefers native PowerPoint objects, then SVG, and uses raster images only when necessary.

## Install

Copy this repository into your Codex skills directory:

```text
~/.codex/skills/codexppt-high-fidelity
```

On Windows, the typical location is:

```text
C:\Users\<you>\.codex\skills\codexppt-high-fidelity
```

Restart or reload Codex after installation.

## Usage

Invoke the skill explicitly with one of its four modes:

```text
$codexppt-high-fidelity REBUILD ...
$codexppt-high-fidelity REPAIR ...
$codexppt-high-fidelity EXTRACT ...
$codexppt-high-fidelity QA ...
```

See [`SKILL.md`](SKILL.md) for the complete workflow and [`README_INSTALL.md`](README_INSTALL.md) for the structured-specification quick start.

## Validation

Validate a slide specification before reconstruction:

```bash
python scripts/validate_slide_spec.py assets/templates/slide_spec_example.json
```

The bundled example should return `PASS`.

## License

MIT License. See [`LICENSE`](LICENSE).
