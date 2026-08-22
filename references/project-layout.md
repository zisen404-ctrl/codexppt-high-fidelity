# Suggested project layout

```text
project/
├── reference/
│   ├── source.pdf
│   └── pages/
├── input/
│   └── current.pptx
├── slide_specs/
│   ├── slide_01.json
│   ├── slide_02.json
│   └── ...
├── assets/
│   ├── svg/
│   │   ├── icons/
│   │   └── connectors/
│   ├── png/
│   │   ├── backgrounds/
│   │   ├── logos/
│   │   └── watermarks/
│   └── manifest.csv
├── scripts/
├── rendered/
├── comparison/
├── qa/
└── output/
```

Use `slide_specs/` for complete per-slide structured specifications whenever the full fidelity plan is too large to keep comfortably in a single prompt or working note.
