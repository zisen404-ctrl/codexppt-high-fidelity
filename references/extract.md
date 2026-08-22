# EXTRACT workflow

Use when the user wants reusable assets only.

Do not generate or edit PPTX unless explicitly requested.

## Asset classes

- `icons/` — independent icons, preferably SVG
- `connectors/` — dense line/arrow networks, preferably SVG
- `backgrounds/` — photographic or complex backgrounds, PNG/JPG
- `decorations/` — molecules, grids, wave ribbons, technical line art
- `logos/` — logo lockups / watermarks
- `reference_crops/` — source crops for QA

## Extraction requirements

- remove surrounding text unless the text is intrinsically part of the logo/asset
- use transparent backgrounds
- trim irrelevant whitespace where safe
- retain full-page coordinate SVG variants when precise overlay placement is useful
- for connector networks, provide both full-page coordinate SVG and segmented variants when practical
- produce a contact sheet showing reference / extracted layer / overlay
- provide a manifest with source page, bbox/coordinate system, format, and intended use

Do not pretend a traced raster icon is an original source SVG. Label it as reconstructed/traced SVG when appropriate.
