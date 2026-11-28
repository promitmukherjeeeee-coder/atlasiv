# ATLASIV Technology & Industrial Dependency Registry (TIDR) v0.2.0

This is the authoritative machine-readable registry for the TIDR directive (27 Nov 2026), with the follow-up of the same day. Parameters carry adopted values; engine calibration may move them only inside their bounds.

To rebuild and validate:

```
python3 tools/build.py        # validate + write build/ ; exit 1 on any error
python3 tools/hazard_ref.py   # integer discovery/capacity maths, tests TD-01..TD-09
python3 tools/state_ownership_build.py <mech_ids> <mech_text>   # rebuild registries/state_ownership.yaml
python3 tools/register_docs.py   # owner register markdown
python3 tools/calibration_precheck.py 60   # CAL-008 / CAL-009 pre-check
```

Requires Python 3.10+ and PyYAML.

| Path | Content |
| --- | --- |
| content/taxonomy.tsv | 12 domains, 80 disciplines, 252 subtrees |
| content/tech_batch0[1-6]*.tsv | 1,202 technology nodes with typed AND/OR discovery routes |
| content/resources.yaml | observations, competences, materials with quality bands, parts |
| content/industry.yaml | equipment capability states, facilities, services, standards |
| content/recipes*.yaml | 195 implementations (recipes), adopted baseline v1 units |
| registries/state_ownership.yaml | 29 owner systems; owner of every one of the 489 mechanics |
| content/discovery.yaml | discovery-model families, route templates, CAL records, styles, pathways, fixtures |
| content/terminal_channels.yaml | owner tags and terminal effect channels |
| build/tidr_registry.json | canonical bundle with sha256 content hash |
| build/catalogue.md | human-readable catalogue |
| build/dependency_matrix.csv | every edge and recipe dependency |
| build/coverage_manifest.json | counts, status, bootstrap proof, cycles, fixtures, errors, warnings |
| docs/ | specification and the text integrated into the master doc tabs |

## Status at build

- **Errors and warnings:** 0 errors and 0 warnings.
- **Bootstrap reachability:** all 1,202 of 1,202 nodes are reachable in 10 rounds.
- **Recipe chains:** all 195 of 195 recipes are runnable.
- **Subtree coverage:** every one of the 252 subtrees has at least 4 nodes.
- **Cycles:** 4, all bootstrapped industrial loops.
- **Fixture checks:** 12 of 12 pass.
- **Calibration pre-check:** CAL-008 has a median of 106 years and CAL-009 a median of 10,550 years, both inside range.

## Not done yet

- Recipes stand at 195 against the 1,000 planning floor.
- No node is reviewed, engine-calibrated, implemented or benchmarked.
- 419 owner assignments await Pass 2b review.

## v0.3.0 (28 Nov 2026): industrial completion, Phase 0 specifications, handover gate

- **Industrial registry.** It now holds 1,026 recipe records, of which 1,008 are accepted canonical recipes. Validation:
  - `tools/build.py`: 0 errors and 0 warnings; every recipe runnable from 10,000 BCE.
  - `tools/census.py`: 12/12 convergence chains.
  - `tools/negative_tests.py`: 20/20 injected defects detected.
  - Report: `docs/Industrial_Completion_Report.md`.
- **Phase 0.** World-State Schema (document B), interaction contracts (document D), commands, events, invariants and fixtures are in `specs/phase0/`. `tools/phase0_validate.py` gives 0 errors. Report: `docs/Phase0_Engineering_Specification.md`.
- **Toolset, Pass 1, roadmap and handover gate.** See `docs/Toolset_and_Roadmap_Amendment_28Nov2026.md` and `tools/handover_gate.py`.
- **Outstanding items.** Every open item is recorded in `registries/outstanding.yaml`.
