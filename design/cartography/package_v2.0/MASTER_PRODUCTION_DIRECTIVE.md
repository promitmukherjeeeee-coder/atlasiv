# ATLASIV — Living Engraved Cartography
## Master in-game map implementation directive · v2.0 · 30 November 2026

### Execution contract
Implement a real, interactive, scalable, data-driven map in the existing ATLASIV repository, not a series of static images. The nine individual image-generation directives are deleted. K01–K10 are optional reproducible numerical regression viewports, not deliverables or tasks to generate illustrations. Do not use image generation or trace concept images to reconstruct geography. Read this directive, all specifications, the original master vision and existing repository contracts before coding. The approved visual refinements govern rendering; the game master and existing approved ADRs govern gameplay and ownership. Proposed values in this package are calibration defaults; do not silently amend canonical mechanics, ownership, ADRs or scope.

### 1. Sources and precedence
1. Current repository-approved world-state schema, interaction contracts, owner registry, mechanic specifications and ADRs (including later owner amendments).
2. Final Master Vision §5, §9.20, §9.21, Computational Doctrine §22, P32–P38, R31–R33, I19–I20, U4–U5, U12–U14, A17, X29, ADR-045–056 and later amendments. Interface architecture v3.7 is a navigation reference.
3. This directive, the visual registry and supporting specifications: approved artistic direction, proposed algorithms and candidate numerical parameters.
4. Concept PNG/JPEG references are subjective aesthetics only, never geographical proof, source data, exact labels, legend truth, mechanics or implementation code. If a reference contradicts text, follow text.

### 2. Core objectives
- Museum-quality, atlas-like, living engraved cartography; highly informative but coherent and restrained. Match original ATLASIV game-map identity: mineral pigments, warm parchment, blue waters, fine engraving, serif typography, continuous physical geography, rich natural and urban morphology. No photographic inserts, cheap decorative cutouts, oversized sprites or generic red urban carpet. Beauty comes from geographic form, density gradients, line weight, legible labels and patterns.
- Canonical WGS84 geometry remains independent of display projection and GPU representation. Physical quantities, routes, hydrology, ownership, boundaries and accounting derive from the headless simulation. No zoom-created entities, no UI-created facts.
- Four semantic zoom levels, continuous camera motion, data-driven scale selection, no arbitrary visible hex/Voronoi grid. Scale changes representation, not state. The entire game horizon uses the same cartographic language with locally and historically appropriate appearance.
- Modern Kolkata is a contemporary regression fixture, never a default world start. Actual local OSM/GIS layers and 10,000 BCE sources are not supplied. Do not mistake the bundled coarse geometry or concept art for a surveyed dataset.
- No HUD/chrome baked into map layers. Runtime map can coexist with Level 1 UI and map controls as separate composited elements; atlas indexes are map annotations, not interactive panels. Six compositions, eighteen thematic filter families and twelve visual expressions per existing registry; do not introduce duplicate mechanics or new navigation levels.

### 3. Projection decision and camera
ALPMP v0.1 is an experimental candidate (43440×24435 logical 16:9 world; source master ADR-050 still records the earlier 43200×25200 12:7 target). Keep both identified; obtain explicit ADR ratification before locking changed aspect/projection into production. The 4096×2160 DCI fixture viewport is independent of the world aspect; real clients adapt to aspect, DPI and resize. Test candidate against Equal Earth, Winkel Tripel, capped Mercator and any approved alternative using common land/ocean, seam, pole, topology, labels, memory, and picking metrics. See specification 02.

### 4. Implementation
Follow specifications 01 (architecture), 02 (projection and data), 03 (art and composition), 04 (functional grammar), 05 (execution gates and tests). Read `data/cartographic_style_registry.json` as a proposed first-party rendering registry; adapt to existing typed schema after audit. Preserve numeric projection fixtures, original source data and licence metadata. Never treat raster output as simulation state.

### 5. Completion criteria
A map is complete only when the real renderer consumes authorized simulation snapshots, uses correct registered world geometry, renders each required composition and zoom without information leaks, supports deterministic picking and command previews, updates from committed world changes, meets accessibility and benchmark gates, and has source and licence documentation. A visually pleasing screenshot is insufficient. No claim of GIS accuracy until geometry and dates are validated; no claim of implementation or benchmarks until tests have actually run. Report blocked work plainly.
