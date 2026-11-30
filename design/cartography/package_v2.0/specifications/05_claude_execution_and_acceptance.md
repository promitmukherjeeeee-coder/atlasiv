# Claude Code / VS Code / Godot MCP execution plan

## Entry and implementation sequence
Open the existing repository in VS Code. Read root instructions, master vision, architecture registry, approved ADRs, current production pass, state ownership, schemas, commands/events/invariants and the repo's tests before edits. Identify implementation path; do not assume headless engine exists or change the roadmap. Check installed .NET/Godot versions and executable paths; inspect MCP capabilities, permissions and available tools. Use Godot MCP for scene inspection, running and screenshots only where actually supported. Use CLI builds/tests and editor inspection as fallback. No automatic package installation, licence acceptance, publication, external account access or irreversible repo changes without owner authorization. Work on a branch, small reviewable commits, existing conventions.

G0 — audit: map contract crosswalk, conflicts, proposed ADR-050 revision, missing data inventory, licences, actual tool availability, benchmark machine, existing map code. Output plan and risks; no false readiness.
G1 — geospatial kernel: tests first, ingest versioned canonical geometry, forward/inverse candidate and alternatives, seam/pole/crossing, shared topology, geographic geodesics, regression viewports. Keep rendering separate from geometry truth; compare to original LUT and validation.
G2 — renderer skeleton: use coarse labelled fixture to prove camera, culling, LOD and picking; no invented details. Add projection/tiling/cache, render layer ordering, basic styles, offline baseline. Confirm client never writes sim state.
G3 — data acquisition and verified modern fixture: complete actual vector, DEM and land-cover pipeline, validate date coverage, banks, real networks, boundaries, point/footprint reconciliation, attribution. Use K09 and exact K10 nested view only as visual and numerical comparison; acquire actual data rather than draw from art. Separate palaeogeographic start audit from modern fixture.
G4 — art: implement terrain, water, land-cover engraving and 12 morphology descriptors, historically/local variations, network and boundary grammar, functional vectors, label collision and dynamic legend. Verify style across all four semantic levels. Compare screenshot to accepted aesthetic references, but reject their flaws and inaccuracies.
G5 — authoritative integration: actor-visible snapshots/deltas, selection, preview, commands, context routing, filters/compositions, time and historical state, fog and confidence. Use existing Level 1 / WS-A1/V1 and DS/AN navigation. No duplicate mechanics, new menu or parallel state.
G6 — performance, accessibility and release: benchmark, profile, tune without simulation impact, run regression tests, record provenance and licensing, verify headless determinism and no map-induced hash change, package only approved assets. Human engineering/art review required at gates.

## Acceptance matrix (new proposed map test IDs, not approved replacements for UR tests)
| Test | Proof required |
|---|---|
| MAP-01 | Existing LUT parity, forward/inverse error measured, finite pole policy and explicit seam handling; compare projection candidates before ADR decision. |
| MAP-02 | K01–K09 original frame extents unchanged, K10 exact half projected width/height of K09 with same centre; no stretching; pixel-centre and edge convention correct. |
| MAP-03 | Shared boundaries, holes, islands, seam splitting, antimeridian, rivers and network connectivity valid; bridge/tunnel level crossing not false junction. |
| MAP-04 | Canonical area/distance/routing/accounting unaffected by projection, camera, DPI, filtering or visual seeds; replay/world hash invariant. |
| MAP-05 | Known/unknown/stale/estimated actor views, selection, hover, cache, labels, minimap and legend never leak hidden geometry or values; debug isolated. |
| MAP-06 | All LOD levels preserve stable identity and topology, hysteresis prevents flicker; same feature not duplicated across tiles; no entity created by zoom. |
| MAP-07 | 12 morphology families distinctly readable without labels, including mixed use, physical/legal separation, rural gradient, no invented surveyed buildings; visual seeds stable. |
| MAP-08 | All visible marks match dynamically generated legend; no unused legend entries; corner and UI safe areas, scale geodesic and labels correct; inspect at 4K/1080p and reduced view. |
| MAP-09 | Function/size/significance/heritage/wonder/status independent; sports stadium and same-named metro station separate; no detached art or oversized landmark; feature coordinates verified. |
| MAP-10 | Modern source date, coverage, checksums, licensing and actual geometry verified; no modern assets leak into 10,000 BCE start. |
| MAP-11 | Committed growth, split/merge, rights changes, construction, destruction, ecology and control update only affected tiles; stale worker output discarded; no ghost objects. |
| MAP-12 | Pan/zoom/resize, pointer anchored zoom and inverse picking, wrap and aspect resize work with no accidental commands. |
| MAP-13 | Six approved compositions and registry-backed filter/expression coverage; overlays use units, knowledge, time, uncertainty and correct direction; no opaque political fill. |
| MAP-14 | Measured FPS/frame percentiles, tile cache memory, load/invalidation latency under dense scenes, world view, rapid panning, 4K, long sessions; hardware and targets disclosed. |
| MAP-15 | Offline operation, save/load and replay; UI state excluded from authoritative hash; no network/model required. |
| MAP-16 | Keyboard/accessibility, contrast, colour-independent classes, label scaling and graceful resource failure. |

Reuse master UR-01–UR-12 and existing deterministic/conservation/knowledge tests, rather than renumber or mark them passed. Record actual commands, outputs, versions, screenshots, benchmark logs and open blockers. For each commit, document files changed, rationale, assumptions, tests run/not run, failure and next dependency. Do not assert complete production implementation based on this package or a generated screenshot.
