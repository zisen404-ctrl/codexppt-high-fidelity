# Pixel specification and reconstruction gate

## Governing rules

- Do not optimize for prompt brevity.
- Fidelity specifications may be arbitrarily detailed.
- Never omit an element, coordinate, color, text run, line, or visual relationship solely to reduce token count.
- If the complete specification is too large, persist it into per-slide structured files and read them lazily during reconstruction.
- EVERY visible element must receive an explicit pixel-space bounding box or geometry specification before reconstruction.

## Recommended per-element schema

Each element entry should include as many of the following as relevant:

- `id`
- `slide`
- `type`
- `text`
- `bbox_px`
- `geometry_px` / `points_px`
- `ppt_inches`
- `fill`
- `stroke`
- `opacity`
- `font`
- `alignment`
- `rotation`
- `z_order`
- `implementation`
- `asset`
- `notes`

## Reconstruction gate checklist

Before building or repairing a slide, verify:

- [ ] every visible text block is registered
- [ ] every visible shape/card/box is registered
- [ ] every visible icon is registered
- [ ] every image/background asset is registered
- [ ] every table is registered
- [ ] every visible line/connector or connector layer is registered
- [ ] every registered element has `bbox_px` or `geometry_px`
- [ ] every element has an implementation type
- [ ] every element has layer/z-order guidance
- [ ] every text element has exact text content
- [ ] every visually important color has been sampled or specified

If the checklist is not satisfied, stop and refine the specification before continuing.
