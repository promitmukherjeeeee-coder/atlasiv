---
name: atlasiv-registry
description: Use when editing the TIDR technology and industrial registry or the Phase 0 specifications under design/registry.
---
# Registry authoring
- Technologies are in `content/tech_batch*.tsv`. Recipes are in the legacy `recipes*.yaml` plus `content/recipes_dsl/NN_FAMILY.tsv` (16 columns, documented in `tools/dsl.py`). The catalogue is in `content/catalogue_dsl/*.tsv`.
- A recipe counts only if it is a substantive transformation. Configurations, cultivars, inspections and services are not new recipes.
- Hazardous content stays abstract (no formulations, no pathogens, no weapons detail).
- After every edit run `tools/build.py` (0 errors and 0 warnings), then `census.py`, `industrial_reports.py`, `negative_tests.py` and `phase0_validate.py`.
- Never change the 15 discovery parameters or the fC adjustment without an ADR and a calibration rerun (`tools/calibration_precheck.py`).
