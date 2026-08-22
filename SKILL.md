---
name: codexppt-high-fidelity
description: Use when reconstructing, repairing, extracting assets from, or visually QA'ing PowerPoint presentations from reference images or PDFs. Prioritize editable native PowerPoint objects, use SVG for complex vector content such as dense connector networks, use raster images only for inherently raster/photographic content, and require render-overlay-diff validation before completion.
---

# CodexPPT High-Fidelity

## Purpose

Turn flattened reference slides (PNG/JPG/PDF) into high-fidelity editable PowerPoint, or repair an existing PPT against a visual reference, without repeatedly re-explaining the workflow.

## Invocation modes

Infer the mode from the user's request. If ambiguous, choose the smallest mode that satisfies the task.

- **REBUILD** — reference images/PDF -> editable PPTX.
- **REPAIR** — reference images/PDF + existing PPTX -> modify the existing PPTX in place or create a versioned successor.
- **EXTRACT** — extract reusable SVG/PNG assets only; do not create or modify PPTX.
- **QA** — render/compare an existing PPTX against reference; produce overlays, diffs, and an actionable defect list; do not redesign.

The user can explicitly invoke a mode with phrases such as `CodexPPT REBUILD`, `CodexPPT REPAIR`, `CodexPPT EXTRACT`, or `CodexPPT QA`.

## Core doctrine

1. **Reference is visual ground truth.** Never redesign, normalize, beautify, or silently “fix” the reference.
2. **Completeness over brevity.** Do not optimize for prompt brevity. Fidelity specifications may be arbitrarily detailed. Never omit an element, coordinate, color, text run, line, or visual relationship solely to reduce token count.
3. **Structured specs beat over-compressed prompts.** If the complete specification is too large for one context window, persist it into per-slide structured files and read them lazily during reconstruction instead of compressing it into vague prose.
4. **Editable first, but not dogmatically.** Use native PowerPoint objects for text, tables, rectangles, lines, arrows, simple diagrams, timelines, page numbers, and other shapes whenever fidelity remains high.
5. **SVG is the preferred escape hatch.** Use SVG for complex vector objects that become fragile or inaccurate as many native shapes: dense connector networks, intricate line icons, molecular networks, or complex technical decoration.
6. **Raster is last resort.** Use PNG/JPG only for photographs, realistic backgrounds, textured/photographic effects, or vector content that cannot be recovered faithfully.
7. **Minimum-granularity imaging.** Never rasterize a larger region than necessary. Do not capture editable text or surrounding shapes together with a difficult icon/background.
8. **Never use a full-page screenshot as the final slide.** A reference image may be used temporarily for alignment but must be removed before final delivery.
9. **Preserve existing work during repair.** In REPAIR mode, modify named existing objects where possible. Do not regenerate the whole deck unless the current deck is structurally unusable.
10. **Validate visually.** Every completed slide must pass render -> overlay -> diff -> correction. Do not declare completion after generation alone.
11. **No reconstruction before specification.** EVERY visible element must receive an explicit pixel-space bounding box or geometry specification before reconstruction.

## Decision ladder for implementation

For every visible element, choose the first implementation that can match the reference accurately:

1. Native PowerPoint object
2. Native freeform / grouped native primitives
3. SVG
4. Transparent PNG
5. JPG/PNG photograph/background

If an element requires more than ~20 connectors, shared trunks, many elbow routes, branching/merging, or repeated fine arrowheads, evaluate an SVG connector layer before building it from native connectors. See `references/connector-strategy.md`.

## Required startup workflow

Before editing or generating:

1. Inventory all input files and identify the visual reference, current PPTX (if any), and asset packs.
2. Render/extract reference pages to a common pixel coordinate system, preferably 1600x900 for 16:9 unless the source resolution should be preserved.
3. Build a complete per-slide element inventory. Every visible element must be registered.
4. Create explicit per-slide structured specification files before reconstruction. At minimum each element record must include:
   - stable element id
   - slide number
   - type
   - text content if any
   - `bbox_px` or `geometry_px`
   - intended implementation type
   - source asset if any
   - z-order / layer role
   - color / stroke / fill / opacity when visible
   - font / size / weight / alignment when text is involved
5. If one monolithic instruction set becomes too large, store the specs as per-slide JSON/CSV/Markdown files under `slide_specs/` and read only the relevant slide spec during build/repair.
6. Read only the relevant detailed workflow reference:
   - REBUILD -> `references/rebuild.md`
   - REPAIR -> `references/repair.md`
   - EXTRACT -> `references/extract.md`
   - QA -> `references/qa.md`
7. If a slide contains dense relationship arrows or technical networks, also read `references/connector-strategy.md`.
8. Do not start PPT construction until the specification gate is satisfied. See `references/pixel-specification.md`.

## Coordinate discipline

Use a single reference coordinate system for a project. For 1600x900 reference images and 13.333333x7.5 inch slides:

- `x_in = x_px / 1600 * 13.333333`
- `y_in = y_px / 900 * 7.5`
- `w_in = w_px / 1600 * 13.333333`
- `h_in = h_px / 900 * 7.5`

Do not position important objects by vague visual guessing when pixel references exist.

## Pixel specification discipline

Every visible element must receive an explicit pixel-space specification before build:

- **Text** -> `bbox_px`, exact text, font candidate, size, weight, color, alignment, line breaks.
- **Shapes** -> `bbox_px`, shape type, fill, stroke, line width, corner radius if applicable.
- **Lines/connectors** -> explicit `geometry_px` or `points_px`, stroke color/width, arrowhead type and location.
- **Tables** -> table `bbox_px`, row heights, column widths, cell text specs.
- **SVG/PNG assets** -> asset path, placement `bbox_px`, coordinate system, preserve-aspect-ratio behavior.
- **Groups/layers** -> layer order and parent-child relationship.

If a visible element cannot yet be fully specified, pause reconstruction and refine the spec. Never "just approximate now and fix later" for unspecified elements.

## Structured specification templates

Use the bundled templates instead of inventing an ad-hoc format:

- `assets/templates/slide_spec_template.json` — blank per-slide specification
- `assets/templates/slide_spec_example.json` — example populated specification
- `assets/templates/slide_spec.schema.json` — machine-readable schema
- `assets/templates/elements/text_element_template.json`
- `assets/templates/elements/shape_element_template.json`
- `assets/templates/elements/table_element_template.json`
- `assets/templates/elements/connector_element_template.json`
- `assets/templates/elements/connector_layer_template.json`
- `assets/templates/elements/asset_element_template.json`

Before reconstruction, run `scripts/validate_slide_spec.py` on every slide spec. A failing specification gate means the slide is not ready to build.

## Typography discipline

Flattened PDFs/images often do not preserve the original font name. Do not claim the original font was recovered unless metadata proves it.

Match typography by rendered geometry:

- left/right bounds
- cap/character height
- baseline
- stroke weight
- line breaks
- character spacing

Prefer changing font family/weight/character spacing before distorting text horizontally.

## Layering discipline

Typical slide order:

1. background
2. watermark / decorative background
3. complex SVG networks/connectors
4. native lines/connectors when needed
5. native boxes/tables/cards
6. icons
7. text
8. page number / logo / foreground UI

For course logic diagrams, connectors should normally sit behind course rectangles and labels.

## Output and versioning

- Never overwrite the user's previous good version unless explicitly asked.
- Use versioned filenames such as `_v2`, `_v3_repair`, or `_final`.
- Preserve or emit a build script when the deck is programmatically generated.
- Keep QA outputs in a dedicated `comparison/` or `qa/` folder.
- Preserve the per-slide specification files as project artifacts.

## Mandatory final QA

Before completion, verify:

- no full-page reference screenshot remains in the final PPTX
- all editable text remains native text
- tables remain native tables where feasible
- simple shapes remain native
- complex SVGs are isolated to only the difficult vector content
- no text overflow or clipped objects
- no unintended object outside the slide
- render exists for every changed slide
- overlay exists for every changed slide
- major geometry, color, and typography deviations are corrected
- in logic diagrams: no dangling connector fragments, unintended arrows, or lines through text
- object tree coverage matches the element specification closely; any intentional deviation is reported

Report any residual mismatch explicitly instead of claiming perfect fidelity.
