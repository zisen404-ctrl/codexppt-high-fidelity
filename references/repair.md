# REPAIR workflow

Use when both a reference and an existing PPTX are available.

## Preserve-first principle

Do not rebuild the whole presentation by default. Inspect the existing object tree and keep any correct editable work.

## Procedure

1. Render the existing PPT and reference at the same dimensions.
2. Produce a baseline overlay/diff before editing.
3. Build or refresh a complete per-slide specification of the target state. EVERY visible element must receive an explicit pixel-space bounding box or geometry specification before repair actions begin.
4. Rank defects:
   - structural/layout
   - missing/wrong elements
   - typography
   - color
   - micro-spacing
5. Freeze correct regions.
6. Modify existing named objects wherever possible.
7. Only delete/rebuild a layer when the layer itself is structurally wrong (e.g. a bad dense connector layer).
8. Render each repaired slide immediately and compare again.
9. Version the output; preserve the previous PPTX.

## Dense logic diagrams

When course/node layout is already good but connectors are bad:

- freeze course nodes and labels
- remove incorrect connector layer
- replace complex relationship network with an extracted SVG layer when needed
- keep simple native arrows only where they are genuinely simple and stable
- place connector SVG below course rectangles/text

Never move already-correct nodes merely to make automatic connector routing easier.

## Specification completeness rule

Do not summarize away detail to keep instructions short. If the repair specification is too large, persist it into per-slide structured files and apply repairs slide-by-slide.
