# Creative content

Design content, not engine code. Owner decisions OD-25 to OD-50 (Decision Ledger, 30 Nov 2026). British spelling.
- Creative 01: 40 language family seeds and naming conventions (P40 to P42, Pass 7a).
- Creative 02: culture and religion building blocks, real-world archetypes, S42 matching, the respect policy, the religious founding lifecycle, composite empires and the papacy at full depth (S43 to S46, D24 to D26), political structure templates (S48), 570 historical personas (S47) and 48 great work archetypes (Pass 5, Pass 7a).
- Creative 03: 16 domains, 233 story types, 102 dilemmas, a dilemma card aligned with the owner's reference screens, three chronicle voices, the llama.cpp language engine, the English template format and story arcs (X36); Part B covers player experience: delegation, council summary, pacing, goals, spectacle, rivals and ways in (Pass 5, Pass 8, Pass 10).
- Creative 04: encyclopaedia generated from the TIDR registry plus real-world notes.

Check: `python3 design/creative/tools/check_creative.py design/creative design/registry`
Regenerate Creative 04 after registry changes: `python3 design/creative/tools/build_encyclopaedia.py design/registry/build/tidr_registry.json design/registry/specs/phase0/amcr.yaml design/creative/ATLASIV_Creative_04_Encyclopaedia.md design/creative/ATLASIV_Creative_04_Encyclopaedia.md`
Do not run `tools/apply_creative_30nov.py`. It was a one-off, applied on 30 Nov 2026, and is retired: it now stops before touching any file, because running it again would revert later amendments such as U24 (CARTO-10).

The repository copy of Creative 03 section 14 (Spectacle) was edited on 30 Nov 2026, on the owner's instruction, to match the two-layer map rule (CARTO-10). It therefore differs from the owner's uploaded source until the owner issues the next version.
