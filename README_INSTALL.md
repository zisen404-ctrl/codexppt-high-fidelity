# CodexPPT High-Fidelity Skill — install and usage

1. Place this folder under your Codex skills directory, typically:
   - macOS/Linux: `~/.codex/skills/codexppt-high-fidelity`
   - Windows: `C:\Users\<you>\.codex\skills\codexppt-high-fidelity`

2. Restart/reload Codex.

3. Invoke explicitly when desired:
   - `$codexppt-high-fidelity REBUILD ...`
   - `$codexppt-high-fidelity REPAIR ...`
   - `$codexppt-high-fidelity EXTRACT ...`
   - `$codexppt-high-fidelity QA ...`

## Important v2 fidelity additions

This skill now enforces:

- completeness over brevity
- per-slide structured specifications when needed
- explicit pixel-space bounding boxes or geometry for EVERY visible element before reconstruction
- a reconstruction gate that must be satisfied before building or repairing slides

## v3 structured specification kit

The package also includes reusable per-slide construction templates:

- `assets/templates/slide_spec_template.json`
- `assets/templates/slide_spec_example.json`
- `assets/templates/slide_spec.schema.json`
- `assets/templates/elements/*.json`
- `scripts/validate_slide_spec.py`

Recommended sequence:

1. Run `scripts/init_project.py <project-folder>`.
2. Create one `slide_specs/slide_XX.json` per slide from the template.
3. Register EVERY visible element with `bbox_px` or `geometry_px`.
4. Set the coverage audit only after all visible elements are registered.
5. Run `python scripts/validate_slide_spec.py slide_specs/slide_XX.json`.
6. Only build/repair a slide after the validator passes.
