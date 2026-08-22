# Connector strategy

## When native connectors are appropriate

Use native PowerPoint lines/connectors for:

- A -> B
- a few elbow connectors
- timelines
- small flow diagrams
- simple dependency chains

## When SVG is preferred

Prefer an SVG connector layer when the reference contains:

- roughly >20 relationship lines in one region
- shared vertical/horizontal trunks
- frequent branch/merge junctions
- many tiny arrowheads
- dense orthogonal routing
- routes that repeatedly become unstable when native nodes move

## Hybrid pattern

Best-practice hybrid for dense curriculum logic diagrams:

- course nodes, labels, semester headers -> native PowerPoint
- dense middle relationship network -> transparent SVG
- a handful of simple end arrows -> native PowerPoint if convenient

## Extraction outputs

For a dense page, preferably create:

- `PXX_connectors_full.svg` in the full reference coordinate system
- `PXX_conn_S1_S2.svg` ... segmented transition SVGs when useful
- transparent PNG fallback
- preview image
- overlay inspection image
- contact sheet

## Layer order

Connector SVG goes below native course rectangles and text. This prevents lines from cutting through labels while retaining editable nodes.

## Fidelity rule

Do not infer graph relationships semantically. Trace the visible reference topology. If a connection is ambiguous, preserve uncertainty and flag it instead of inventing a route.
