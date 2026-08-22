# REBUILD workflow

Use when the source is flattened images/PDF and no usable editable PPT exists.

## Stage 1 — Reference intake

1. Extract or render every page at a common resolution.
2. Preserve input order exactly unless the user explicitly requests reordering.
3. Record slide aspect ratio and pixel dimensions.
4. Treat source wording, punctuation, colors, and layout as authoritative.

## Stage 2 — Element audit

For each slide, create a complete implementation map. Do not permit omitted visible elements.

- text -> native text box
- table -> native PowerPoint table
- simple line/arrow -> native line/connector
- rectangle/card/border -> native shape
- icon -> native primitives if simple; otherwise SVG
- dense connector network -> SVG candidate
- logo/watermark -> SVG/transparent PNG
- photograph/realistic industrial or campus background -> PNG/JPG

## Stage 3 — Pixel specification stage (mandatory)

Before PPT construction, create per-slide structured specification files. Every visible element must have an explicit pixel-space bounding box or geometry specification before reconstruction.

Minimum fields per element:

- `id`
- `slide`
- `type`
- `text` when applicable
- `bbox_px` or `geometry_px`
- `implementation`
- `z_order`
- `fill/stroke/color/opacity`
- text styling when relevant
- `asset` if external

If the full deck specification is too large, persist it as `slide_specs/slide_XX.json` or equivalent and read slide-by-slide during reconstruction.

## Stage 4 — Asset extraction

Before PPT construction, extract assets that would otherwise force the generator to guess.

Prefer clean, transparent, tightly cropped assets. Keep reference crops and preview sheets for QA. For SVG extraction, preserve viewBox and avoid white background rectangles.

## Stage 5 — Editable reconstruction

Build slide structure from back to front. Restore object identity, not just appearance.

Use readable shape names where possible, e.g. `S03_Title`, `S03_Table`, `S07_Course_05_03`, `S07_ConnectorLayer`.

Never create a slide before its spec is complete enough to place every visible element intentionally.

## Stage 6 — Object-tree QA

After a slide is built, compare the generated object tree against the slide specification:

- expected text elements
- expected shapes
- expected tables
- expected assets
- expected connector layers

Flag omissions before visual QA.

## Stage 7 — Visual QA

Render the deck back to the same reference resolution. Create side-by-side, 50% overlay, and absolute difference images. Correct the largest structural mismatches before typography micro-tuning.

## Stage 8 — Escalation

If a difficult region fails after two native-shape attempts, reassess implementation. Do not keep adding fragile connectors or freeforms. Escalate to SVG when it improves fidelity and stability while preserving the surrounding native editable objects.
