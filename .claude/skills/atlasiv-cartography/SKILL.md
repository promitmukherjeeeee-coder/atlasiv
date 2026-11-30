---
name: atlasiv-cartography
description: Use for any ATLASIV in-game map, projection, GIS ingestion, tiling, map rendering or picking work, or when a job names a cartography gate (G0 to G6).
---
# ATLASIV cartography rules
- Read `design/cartography/docs/G0_Audit_and_Gate_Plan.md` first. It says which gate belongs to which pass. Do only the gate the job names.
- The package in `design/cartography/package_v2.0/` stays verbatim. Run `tools/verify_package.py` before and after any work.
- Canonical geometry is WGS84 and owned by OS-IDENT, OS-TERRAIN and OS-HYDRO through the Phase 0 schema. The display projection is presentation only, sits behind an interface, and must be invertible for picking. The client never writes simulation state; the map read model is contract `IC-INFO-UI-02` (actor-visible only).
- Projection: ALPMP v0.1 (16:9) is a candidate. ADR-050 (12:7) stands until OD-22 is ratified. C# kernel results must match `design/cartography/build/projection_evaluation.json` (MAP-01, MAP-02).
- GIS data: stage immutably with URL, date, licence and checksum. Keep OSM IDs and tags. Never take data from concept art, the reference PNGs or screenshots. No modern features in 10,000 BCE starts. No redistribution before the licence audit (CARTO-06).
- Tests: MAP-01 to MAP-16 are sub-tests of UR-09 and UR-10. Report only tests that ran, with the command and its output.
