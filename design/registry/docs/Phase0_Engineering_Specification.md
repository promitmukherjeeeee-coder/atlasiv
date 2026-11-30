# ATLASIV Phase 0 closure and engineering specifications

Version 0.1.0, 28 Nov 2026. Commission: *Phase 0 and Engineering Specifications Master Prompt*.

The canonical machine-readable files are in `specs/phase0/`. This document explains them; when the two disagree, the YAML files win. Every figure below comes from `python3 tools/phase0_validate.py`. This is a specification closure. **No system is implemented, calibrated or benchmarked.**

## 1. Source reconciliation (WP 0A)

`specs/phase0/manifest.yaml` is the source and authority manifest. It records:
- the sources read and their versions;
- the sources that were unavailable, and what that means;
- the ID conventions;
- the unit dictionary, which maps to the ADR-004 fixed-point scales;
- the four decision classes: DC1 confirmed owner decision, DC2 approved architecture, DC3 delegated detail, DC4 unresolved owner choice.

Three sources were not available in this workspace:
- The owner's repository, including the Pass 1 J1–J6 code. As a result, the C# type names here are proposals.
- `system_dependency_map.yaml`, the draft-0 file cited by the roadmap. It is to be reconciled in Pass 2b (UNR-D-03).
- The Interface Architecture Registry file. Interface coverage is therefore recorded at command level only.

The following are preserved exactly (DC1/DC2):
- the 29 owner systems (ADR-084);
- the Pass 1 phase and turn-end order, which is copied verbatim into `interactions.yaml#stages`;
- P8 adjacency;
- ADR-004 and ADR-006 numerics and randomness;
- deterministic replay;
- the 10,000 BCE to FTL scope;
- the fictional status of FTL.

No owner was added. OS-RECIPE and OS-INDUSTRY were not invented.

## 2. Phase 0 closure (WP 0B)

`specs/phase0/amcr.yaml` defines:
- six representation classes;
- 14 AMCR modules, each linked to its existing canonical file and runtime owner;
- the facility functional grammar: site + structure + modules + installed equipment + connections + operator + permits, with capacity taken as the minimum over the required functions and no stacking multipliers;
- 14 lifecycle states;
- the six placement classes proposed by the directive;
- the 32 facility families with representative archetypes;
- support functions;
- 24 institution archetypes;
- 18 rights forms;
- 12 project types;
- 8 campaign modes;
- an explicit coverage register of remaining content by pass.

**Decision P0-01 (DC3).** P8 adjacency is a local development-suitability statistic. Physical deliveries are accounted separately, so one pair of places is never counted twice under R33. This is the directive's proposed interpretation and needs owner confirmation; it is recorded as **OD-19**.

**Decision P0-02 (DC3).** The placement classes extend older wording. The classes affected are remote development (PC-REM) and network-dependent placement (PC-NET). This is recorded as **OD-20** for owner confirmation. Until then, existing settlement rules apply.

## 3. World-State Schema, document B (WP 1A)

`specs/phase0/world_state.yaml` contains:
- 57 entity types;
- 237 fields, including 5 common header fields (2 geometry fields added 30 Nov 2026 by cartography G0);
- 10 typed relationships;
- aggregation and promotion rules;
- the persistence envelope.

Every field has these attributes:
- exactly one owner;
- a semantic category (fact, estimate, definition, derived, process variable, cache, forecast, commitment or history);
- a type mapped to fixed point or integer;
- a unit from the dictionary;
- a valid domain;
- presence, where absence means unknown, never zero;
- update semantics;
- visibility;
- persistence class.

Owners are assigned field by field rather than by object. Examples:
- `f.settlement.jurisdiction` belongs to OS-POLITY;
- `f.cohort.language_shares` belongs to OS-CULTURE;
- `f.stock.reserved` belongs to OS-PROJ;
- `f.inst.treasury` belongs to OS-LEDGER.

The generated data dictionary is in `docs/phase0/data_dictionary.md` and `build/data_dictionary.csv`, with each field's registered writers.

The 419 rule-based owner assignments still need to be reviewed field by field in Pass 2b. Their consumer is now these field tables. This pass did not convert any rule-based assignment to explicit.

Fields that matter most for Job 7:
- `f.order.expiry` (optional, absent = no expiry);
- `f.order.expiry_policy` (`expire`, `renew_prompt` or `fallback_order`);
- invariant INV-TIME-03.

## 4. Interaction Matrix, contracts and dependency graph, document D (WP 1B)

`specs/phase0/interactions.yaml` holds 77 typed, directed contracts (IC-INFO-UI-02, the map read model, added 30 Nov 2026):
- 62 specified;
- 15 marked `deferred_model`, each with a named model and closure pass;
- 3 unresolved items (UNR-D-01 to UNR-D-03).

Each contract has:
- source and recipient owners;
- one of 14 types;
- payload;
- semantics (fact, observation, commitment, demand or derived);
- read fields;
- write fields per writing owner;
- trigger and stage;
- constraints, allocation, model and failure;
- coupling;
- closure pass and status.

The validator rejects any write of a field by an owner that does not own it (INV-OWN-01). It also requires an explicit `transaction: atomic` flag when a write happens in another owner's turn-end stage.

Generated files:
- the human matrix, grouped by owner with drill-down to edge IDs: `docs/phase0/interaction_matrix.md`;
- the SCC report: `build/phase0_report.json`.

All coupled owners form one strongly connected group. This is expected for a coupled world, and it is resolved in three ways:
- **Stage order.** The Pass 1 turn-end sequence is kept.
- **Declared one-turn lags.** Nine edges carry a coupling resolution: housing–migration, agriculture–ecology, energy–industry, finance–production, government–tax, war–economy, education–research–industry, and others.
- **Pass 3 solver choices.** Two remain open: the supply-chain cascade inside E4 (UNR-D-01) and the crop–climate response.

No arbitrary sequential order was imposed. No second scheduler exists.

## 5. Commands, processes and events (WP 1C)

**Commands.** `specs/phase0/commands.yaml` holds:
- 89 commands in 22 command families, covering all 19 action families of directive section 38;
- 21 autonomous processes, each declaring the fields it writes;
- 15 lifecycle states;
- 7 outcome classes;
- separate submission and commit validation;
- request idempotency;
- the logical cross-owner transaction protocol.

**Authority classes.** There are four:
- normal (N);
- modelled unlawful attempt (U);
- reconciled privileged edit (R, creator only);
- diagnostic (D, quarantined).

**Events.** `specs/phase0/events.yaml` holds 94 event types. Each has a producer, category, source, interruption class and retention class. The file also has transition tables for facility, project, standing order, asset and claim. Event ordering keeps the Pass 1 key.

**Worked examples.** These are in `specs/phase0/fixtures.yaml`. The validator executed them, and a C# reference program compiled and executed `FX0-ALLOC` (section 7).
- **FX0-ALLOC:** two proposals for one site, and three requests exceeding steel, labour and network capacity.
- **FX0-APPROVAL:** a multi-party approval.
- **FX0-UNLAWFUL:** a permitted unlawful attempt.
- **FX0-SALE:** an atomic ownership and settlement transfer.
- **FX0-INTERRUPT:** an interrupted multi-year construction with sunk costs.

## 6. Invariants, fixtures and traceability (WP 1D)

`specs/phase0/invariants.yaml` holds 36 invariants with scope, kind (exact, bounded or semantic), tolerances and test pass. `specs/phase0/fixtures.yaml` holds:
- five worked examples;
- vertical slices VS-A to VS-E, which reference real owners, commands, edges, invariants and TIDR recipes;
- 28 adversarial cases from directive section 44, each mapped to its guard.

The mechanic traceability matrix (`build/traceability.csv`, summarised in `docs/phase0/traceability_summary.md`) covers all **489** registered mechanics:
- **193 entity-linked:** the title matches an entity of the same owner.
- **284 owner-linked:** the owner has entities, contracts, commands and invariants, but no field-level link yet.
- **12 engine or static.**
- **0 unlinked.**

This is not 100% field-level traceability. The owner-linked rows are the Pass 2b field-mapping worklist.

## 7. Validation executed

**`python3 tools/phase0_validate.py`: 0 errors, 0 warnings.** The validator checked:
- references and units;
- one owner per field;
- no uncontrolled cross-owner writes;
- a writer exists for every mutable field;
- every command has an outcome event;
- every privileged command is creator-only;
- every deferred contract names its model;
- vertical-slice references.

The validator also executed fixtures 6/6.

**`verification/AllocationReference`.** This C# (.NET 8) program implements the FX0-ALLOC allocation contract with integer arithmetic.
- `dotnet build -c Release`: 0 warnings.
- `dotnet run`: 3/3 pass, matching the Python reference.
- It was built offline in the sandbox, because nuget.org is unreachable here.

Not executed:
- Pass 1 tests;
- the cross-platform hash test;
- any benchmark;
- any runtime fixture.

## 8. Roadmap integration (WP 1E)

These specifications feed existing passes. They do not renumber them.

| Pass | What it now consumes from this work |
|---|---|
| Pass 1 | J7 standing-order expiry (f.order.expiry, expiry_policy, INV-TIME-03, PROC-ORDER-EXPIRY, CMD-ORDER-ISSUE/REVISE/CANCEL). No other change. |
| Pass 2 | the World-State Schema as the input to the state store, identities, snapshot format and persistence envelope; INV-REF-01, INV-OWN-01 write guards, INV-BRANCH-01 |
| Pass 2b | the interaction registry as the declaration-level dependency graph; the 419 field-level owner review (owner-linked rows); UNR-D-03 |
| Pass 3 | conservation invariants INV-POP/MAT/LAND/RIGHT/SVC/PROJ; solver contracts UNR-D-01; FX0 fixtures as executable tests |
| Gate 1 | VS-A as the first headless skeleton fixture |
| Pass 4 to 10 | the closure pass named on every deferred contract and command |

Proposed ADRs (owner approval required):
- **ADR-085:** adopt the Phase 0 specification set as engineering documents B and D. Their status is draft and validated. The validator is part of CI.
- **ADR-086:** the compact TSV authoring format for TIDR industrial records, compiled into the single registry.
- **ADR-087:** the toolset update (section 9 of the roadmap amendment).

## 9. Gate status

| Gate | Status | Evidence / remaining |
|---|---|---|
| A — Phase 0 design closure | **passed (conditional on OD-19, OD-20)** | All families are represented, with lifecycle, grammar, placement, rights and institutions. Remaining content catalogues are scheduled by pass. |
| B — Coordinated schema closure | **passed structurally** | 0 validator errors; one owner per field; every write is contracted; commands, processes and events are covered; numerical models are named as deferred. Not a calibrated simulation. |
| C — Staged implementation | **not executed** | Belongs to Pass 2 onward and Gate 1. |
