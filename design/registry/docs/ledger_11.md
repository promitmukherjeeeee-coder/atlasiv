## 11. Technology & Industrial Dependency Registry integration (27 Nov 2026, integration version 2026-11-27.2)

The owner-approved TIDR directive is executed as stage 1. The registry is built, validated and integrated. The full record is in the "TIDR Specification (27 Nov)" tab and the "TIDR Catalogue (generated)" sub-tab. The mechanic total is now 489; this supersedes the 480 in section 1. Owner systems are unchanged at 30. No approved decision was changed except K1's path-styles wording, which the directive itself requires (CF-T01, ADR-083).

| Item | Where | State |
| --- | --- | --- |
| Registry v0.1.0 | Delivered package `tidr/`; content hash in the coverage manifest | Valid, provisional |
| Specification | Tab "TIDR Specification (27 Nov)" | Integrated |
| Catalogue | Sub-tab "TIDR Catalogue (generated)" | Generated from the registry |
| Vision | 9.27 | Integrated |
| Mechanics | Section V: A24, K74 to K76, R36 to R39, U22; K1 amended; R3, R4 and K15 cross-linked | Integrated |
| Deep Dives | 1.3 note on grades, bands and horizons | Integrated |
| Doctrine | Section 24; tests TD-01 to TD-12 | Specified; 12 of 12 pass in reference code and validator |
| Decisions | ADR-077 to ADR-083 | Proposed |
| Roadmap | TIDR work items | Placed |
| Interface | Chart v3.7, WS-E1/V1 | Integrated |

**Relation to section 7.1 (Living Material Order).** The TIDR material bands and recipes are enabling features for that order. They do not approve it, and OD-14 stands.

**Owner decisions requested.**

| ID | Decision | Proposed default | Source |
| --- | --- | --- | --- |
| OD-15 | Player-facing tree visibility | Immersive (known graph plus frontier stubs); per-campaign "Atlas reveal" shows static content only, never engine truth | TIDR 24 |
| OD-16 | Initial knowledge at 10,000 BCE | 35 nodes: 25 universal and 10 regional | TIDR 3 |
| OD-17 | FTL stages | Six fictional stages inside X4; the Grand Campaign ends at the first demonstration | TIDR 17 |
| OD-18 | Authoring order to 1,200 nodes | Deepen the twelve slices first, then thin subtrees | TIDR 21 |

**Unresolved parameters and conflicts.** These are RP-T01 to RP-T15 and CF-T01 to CF-T06, in TIDR sections 22 and 23.

**Unavailable documents.**

- `state_ownership.yaml`: three pending owner tags stand in for the climate, hazard and utility owners.
- The brochure.
- External historical datasets for calibration.

**Incomplete coverage.** The registry has 523 of the 1,200-node floor and 124 of the 1,000-recipe floor. 76 terminal channels are derived and await review. No node is reviewed, calibrated, implemented or benchmarked.
