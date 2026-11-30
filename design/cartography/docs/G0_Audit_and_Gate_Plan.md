# ATLASIV cartography G0: repository and architecture audit, reconciliation and gate plan

- Date: 30 Nov 2026.
- Package audited: `ATLASIV_cartography` v2.0, kept verbatim in `design/cartography/package_v2.0/`.
- Status of this document: G0 is complete for the design side. G1-a, a design-side projection evaluation, has been started early. Nothing runs in the engine or the Godot client.

## 1. What was read and checked

**Read in full**
- `CLAUDE.md`, `README.md`, `MASTER_PRODUCTION_DIRECTIVE.md` and `CHANGELOG.md`.
- Specifications 01 to 05. Specification 03 was read for its visual grammar.
- `PACKAGE_VALIDATION.json`, `data/projection_validation.json` and `data/frames.json` (K01 to K10).
- `data/cartographic_style_registry.json`, `feature_registry.csv`, `functional_glyph_paths.json` and `kolkata_control_points.geojson`.
- `build_reference.py` (the ALPMP implementation), `prepare_osm.py` and `make_registry.py`.

**Inspected as files only:** the visual references. They are style-only by the package's own rule, and I did not trace them or use them as geometry.

**Integrity checks**
- All 54 listed files match `SHA256SUMS.txt` (55 files including the checksum file itself). The repeatable command is `python3 tools/verify_package.py`.
- The 29 original files are byte-identical to the earlier package, as the package itself claims.

**Reconciled against**
- Final Master Vision (§5 and the zone and province structure).
- Mechanics U4, U5, U12, U13 and U14, plus P32–P36 and R31–R33.
- Computational Doctrine §22 (22.5 cartography and the UR-01 to UR-12 tests).
- ADR-045 to ADR-056, ADR-050 above all.
- Roadmap: the 26 Nov "Living City and cartography" amendment and the data track.
- `state_ownership.yaml` (29 owners).
- Phase 0 specifications: world state, interactions, commands, invariants and fixtures.
- Pass 1 specification.

**Tool availability in this workspace**
- Available: Python 3 with numpy, scipy and shapely, and .NET SDK 8.0.134.
- Not available: Godot, GDAL/QGIS, osmium and Godot MCP.
- Outbound GIS downloads are blocked. That matches the package's own report of DNS failures and HTTP 429 errors.
- Your machine and repository need checking with `scripts/verify_environment`. Your repository is expected to contain only Pass 1 code, with no map code yet.

## 2. Reconciliation crosswalk

| # | Package requirement | Authoritative source | Finding | Resolution and step |
|---:|---|---|---|---|
| 1 | Godot client; headless engine is the only writer; OS-UI presentation only | CLAUDE.md rules, Phase 0 `IC-INFO-UI-01`, Mechanic U13 (owner OS-UI) | Consistent | Kept. Enforced by MAP-04 and MAP-15 together with INV-INFO-01 |
| 2 | Canonical WGS84 geometry with versioned IDs and ancestry | Phase 0 `ENT-PLACE` and `ENT-GEOMETRY_VERSION` (OS-IDENT); roadmap Pass 2 place identities | Consistent, but the schema could not say whether a geometry is a polygon, line or point, and had no shared-topology reference | **Added now:** `f.geom.kind` and `f.geom.topology_ref`, both set at creation. The full topology model goes to **Pass 2** |
| 3 | Rivers, riverbanks, coast, DEM, land cover | OS-TERRAIN and OS-HYDRO; Phase 0 `ENT-ZONE_PHYSICAL` and `ENT-WATER_BODY` | Only zone-level physical fields exist; there is no line or polygon hydrography | The schema extension goes to **Pass 2**; model use goes to Pass 7d. This is a data input, never generated from concept art |
| 4 | A read model of actor-visible map features, with redaction | ADR-054 (counts only), Phase 0 OS-INFO, INV-INFO-01 | The map read model had no registered contract | **Added now:** proposed contract `IC-INFO-UI-02`, the map feature read model. Its fields are finalised in **Pass 2 and Pass 10** |
| 5 | About 750 natural zones; about 15,000 provinces within a 20,000 envelope; one city per region | Vision §5 (zones split into provinces as they develop); ADR-045; roadmap Pass 2 (750 zones) | Zones are consistent. The province counts are the package's figures; I did not find them in the master text I read | Recorded as **CARTO-08**, to check in Pass 2. There is no conflict for the map |
| 6 | Four semantic zoom levels; K08 to K10 are not extra levels | U5 and U13 | Consistent | Kept |
| 7 | Six compositions, 18 filter families, 12 expressions "per existing registry" | U13 confirms the counts | **Gap:** the Interface Architecture Registry file listing them is not in the repository package | **CARTO-07**: commit the registry file before **Pass 10**. Do not invent names |
| 8 | ALPMP v0.1, 16:9, on a 43,440 × 24,435 canvas | **ADR-050:** 43,200 × 25,200 (12:7) target, candidates compared, decided before Pass 10 | **Conflict** in aspect and canvas | **OD-22 projection ratification**, at step P-R (section 4). ADR-050 stays as written until then |
| 9 | Seam at −160° crosses Alaska; finite pole edges | Doctrine 22.5 lists seam and pole behaviour as comparison criteria | Not yet compared | Part of P-R |
| 10 | Tiles; no 43k monolithic texture | Doctrine 22.5 (logical canvas, bounded memory) | Consistent | G2 |
| 11 | Modern Kolkata as a fixture only; no modern data in the 10,000 BCE start | OD-16 initial knowledge; Doctrine 22.5 (real palaeogeographic data needed) | Consistent | MAP-10. Palaeogeography acquisition is step G3-p |
| 12 | Proposed MAP-01 to MAP-16 tests | UR-09 (map hash invariance, topology, seam, pole, picking, tiles, LOD) and UR-10 | The two sets overlap; there is no conflict | MAP tests are **sub-tests of UR-09 and UR-10** (proposed ADR-089). UR tests are not renumbered |
| 13 | Function glyph families (SPORT.STADIUM and others) | R32 building families; X29 wonders; ADR-053 and ADR-076 | Consistent: these are presentation IDs only | They create no mechanics. Mapping to R32 families happens in **Pass 10** |
| 14 | Performance targets of 60 FPS at 1080p and 30 FPS at 4K | Doctrine: representative map at about 60 FPS | Consistent, and still proposed | Measured in **G6, during Pass 9 and Gate 4** |
| 15 | Bundled Basemap (GSHHG/WDBII) data and Natural Earth | Licensing | GSHHG/WDBII redistribution is not yet established | **CARTO-06**: licence audit before any data ships (G3 and G6) |
| 16 | Concept art is style only | Doctrine 22.5: "concept art is never geometry" | Consistent | Kept |
| 17 | Effect on Pass 1 and J7 | Pass 1 specification | **None.** The map adds no clock, phase or order behaviour; map changes never advance a phase or turn | J7 proceeds unchanged |

## 3. Gate placement in the existing roadmap

There is no new pass and no renumbering. Gates G0 to G6 sit inside the existing passes and the data track.

| Gate | What it delivers | Where it runs in the roadmap | Start condition | Exit evidence |
|---|---|---|---|---|
| **G0** Audit | This document; integrity check; crosswalk; gap register | **Now**, in parallel with Pass 1, design-side only | — | `verify_package.py` passes; this document; outstanding items CARTO-01 to CARTO-09 recorded |
| **G1-a** Projection evaluation (Python reference) | Reproduces ALPMP; checks frames; first comparison of candidates | **Now**, design-side; the roadmap asks for the evaluation "early" | G0 | `projection_eval.py`: MAP-01 and MAP-02 pass (section 5) |
| **G1-b** Geospatial kernel (C#, headless, Godot-free) | Canonical geometry types; forward/inverse transform behind an interface; seam splitting; geodesics; topology checks; LUT parity with the Python reference | **Pass 2**, as jobs beside the place and geometry identities | Pass 1 exit; Pass 2 geometry schema | MAP-01 to MAP-03 run in C# with results matching `build/projection_evaluation.json` |
| **G3-a** Global natural data | Natural Earth 1:10m, 1:50m and 1:110m; HydroSHEDS; Copernicus DEM GLO-90; ESA WorldCover; each with licence, checksum and date | **Data track**, starting after Gate 1 | G1-a | Staged, immutable and checksummed sources; a validated land/ocean mask |
| **P-R** Projection ratification (OD-22) | Full-globe land-weighted comparison of ALPMP 16:9, the ALPMP 12:7 variant, Equal Earth, Winkel Tripel and capped Mercator; re-optimised warp α for each aspect; seam options; label-density, tiling-memory and picking prototypes; palaeogeography sample | **Data track, before Prototype P2** if possible, and **no later than the start of Pass 10** (ADR-050) | G1-b and G3-a | You approve the ADR-050 amendment. Canvas and projection are then locked |
| **G2** Renderer skeleton | Godot camera, tiles, culling, LOD and inverse picking on the coarse fixtures; pluggable projection; no invented detail | Prototype P2 (simple client) as the roadmap's "small tiled-renderer test", before Pass 10 | G1-b | MAP-06 and MAP-12 on coarse fixtures; the client never writes state (MAP-04) |
| **G3-p** Palaeogeography for 10,000 BCE | Sea level, ice, coastlines, rivers, climate, vegetation and soil baselines, with uncertainty | **Coarse zone-level set:** before Pass 4 Prototype P1. **Full audited set:** data track before Gate 3 | G3-a | Provenance and uncertainty recorded; no modern features (MAP-10) |
| **G3-m** Modern full-resolution fixture (Kolkata) | Dated OSM PBF extracts; riverbanks; building footprints; current networks; municipal geometry; DEM and land cover; control-point reconciliation | **Data track, before Pass 10 art work (G4)** | G3-a | Ingest inventory; topology QA; 9 out of 9 control points; date coverage disclosed |
| **G4** Art | Terrain, water and land-cover engraving; 12 morphology classes; network and boundary grammar; glyphs; labels; legend | **Pass 10**, with style and glyph content produced from Gate 2 onward | P-R ratified; G3-m | MAP-07 to MAP-09; human art review |
| **G5** Authoritative integration | Snapshots, deltas, selection, previews, filters, compositions, history, fog of war | **Pass 10** | Pass 2 read models, Pass 5 commands, OS-INFO | MAP-05, MAP-11 and MAP-13, within UR-09 |
| **G6** Performance, accessibility and release | Benchmarks, profiling, licences, packaging | **Pass 9 (tests) and Gate 4** | G4 and G5 | MAP-14 to MAP-16; licence audit closed |

## 4. The two engineering dependencies you named

**GIS acquisition** (CARTO-01, CARTO-02 and CARTO-03)

The package's list of datasets splits into three steps:

1. **G3-a, global natural data, on the data track after Gate 1.** It is needed for projection ratification and Prototype P1.
2. **G3-p, palaeogeography.** The coarse zone-level set comes before Pass 4 Prototype P1, because P1 simulates from 10,000 BCE. The full audited set comes before Gate 3.
3. **G3-m, modern full-resolution OSM for the Kolkata fixture, before Pass 10 G4.** The headless simulation never needs it. It exists only to validate cartography.

Rules for every step:
- Stage sources immutably, recording URL, date, licence and checksum.
- Clip with guard bands.
- Keep OSM IDs and tags.
- Repair geometry with a log.
- Split at the seam and densify long segments before warping.
- Never take data from concept art or screenshots.

`prepare_osm.py` needs osmium and supplied PBF extracts. It does not download anything.

**Projection ratification** (OD-22, step P-R)

**Owner decision, 30 Nov 2026 (OD-22):** ADR-050's 12:7 canvas (43,200 x 25,200) is kept, with ALPMP as the projection. ALPMP is re-derived for 12:7 in G1-b (CARTO-04, Pass 2), with pole endpoint 7*pi/12, d1 about 1.2296 and a new lookup table. Maximum zoom is the Z11 Web Mercator equivalent, about 12.1x. P-R now verifies this choice: the MAP tests plus the 10,000 BCE palaeogeography topology tests. The G1-a findings behind the decision:
- The ALPMP construction admits a 12:7 canvas: the polar derivative becomes 1.230 instead of 1.146.
- On the package's own land objective (shape plus a quarter of area distortion), computed on coarse Old-World land, the 12:7 variant scores slightly better (0.392) than the packaged 16:9 version (0.415). Winkel Tripel scores 0.393; Equal Earth scores worst of the full-globe candidates, 0.512, because it has the most shape distortion.
- Capped Mercator scores lowest on that objective (0.14 to 0.16) only because it is conformal. It inflates polar areas enormously and drops polar caps; the 12:7 cap at 71.8° would drop 4.9% of the sphere's area. The objective alone is therefore not enough: P-R must use several criteria (maximum area ratio, polar coverage, seam, picking, labels and memory).

These are coarse and partial results, not a decision. The warp α was not re-optimised for 12:7, and a full-globe land mask is still needed (G3-a).

Until P-R closes, all code takes the projection through an interface, so it can be swapped without touching geometry.

## 5. G1-a results (executed here)

Command: `python3 tools/projection_eval.py`.

**MAP-01 reproduction: pass.**
- The LUT is 721 × 721.
- α = 0.2 and the polar derivative 1.1463089681637486 match the package's record.
- The canvas is exactly 16:9.
- Both axes are strictly monotone.
- The poles are finite.
- The seam maps to the canvas edges.
- The round trip over 4,000 random points is within 1.1e-13° of longitude and 4.3e-14° of latitude.

**MAP-02 frames: pass.**
- K02 to K10 extents are exact to 0.0 rad.
- K10 is exactly half of K09, with the same centre.
- The pixel transform is consistent.

Full metrics are in `docs/projection_evaluation.md` and `build/projection_evaluation.json`.

**Not executed:** any Godot build, engine test, GIS acquisition, benchmark or visual-accuracy check.

## 6. Decisions and proposals

**ADR-088 (proposed):** the cartography package v2.0 is the Pass 10 input specification for U13. Its numerical values are calibration defaults. Its gates G0 to G6 sit inside existing passes, as in the table in section 3. The package itself stays verbatim.

**ADR-089 (proposed):** MAP-01 to MAP-16 are sub-tests of UR-09 and UR-10. They are never marked passed without being run.

**ADR-050 amendment:** decided 30 Nov 2026 (OD-22): 12:7 canvas with ALPMP re-derived for 12:7. The re-derivation is due in Pass 2 (CARTO-04).

## 7. Risks

- **Map performance** is the roadmap's stated major risk. That is why G2 runs at Prototype P2.
- **Licences:** redistribution rights for GSHHG/WDBII data, and ODbL for OSM derivatives.
- **Seam at −160°** through Alaska: features crossing it must be split for drawing and picking.
- **Interface registry missing**, so filter and expression names are not yet available.
- **Palaeogeographic uncertainty**, which could undermine claims of calibrated historical outcomes.
