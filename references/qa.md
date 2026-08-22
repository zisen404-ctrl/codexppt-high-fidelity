# QA workflow

Use for standalone visual QA or as the final stage of REBUILD/REPAIR.

## Required comparisons

For every changed slide:

1. Reference render
2. Current PPT render
3. Side-by-side comparison
4. 50% overlay
5. Difference image

## Inspect in this order

1. page framing / header / outer boxes
2. major layout blocks
3. text bounding boxes and line breaks
4. icons and images
5. colors
6. lines/connectors
7. fine spacing
8. object-tree coverage against the slide specification

Do not use whole-slide average pixel error as the only metric because white background dominates many slides. Use region-of-interest checks for dense or important areas.

## Connector-specific QA

For logic diagrams, optionally create a connector-only overlay showing course box outlines + connector layer while hiding text. Fail the QA if there are obvious dangling starts/ends, lines through labels, wrong-color connectors, or arrows inserted inside long category bands that are not arrows in the reference.

## Reporting

Report concrete residual defects and severity. Never claim “100% identical” from a flattened source unless it is actually mathematically verified, which is usually impossible due to font/rasterization differences.
