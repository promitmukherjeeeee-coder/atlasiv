# ATLASIV in-game cartographic implementation package v2.0

Start with `CLAUDE.md` and `MASTER_PRODUCTION_DIRECTIVE.md`. Copy/attach this package to the existing ATLASIV repository as a specification bundle; do not replace the repository's authoritative master vision or root instructions. Read the numbered specifications and reconcile current ADRs before implementing.

- `specifications/01_runtime_architecture.md`: simulation/client boundary, geometry, LOD, tiles, filters, knowledge, picking, updates.
- `02_projection_and_geodata.md`: original ALPMP mathematics, numerical frame data, source acquisition and production gates.
- `03_living_engraved_cartography.md`: complete refined visual grammar, typography, urban/rural/hydrological morphology, transport and corner indexes.
- `04_functional_grammar.md`: reusable glyphs and function/significance distinction, map-native structures.
- `05_claude_execution_and_acceptance.md`: tool-agnostic implementation order and proposed tests.
- `data/cartographic_style_registry.json`: machine-readable proposed 12 morphology types, network styles, scale budgets, palette and legend roles. `feature_registry.csv`, `functional_glyph_paths.json`, `functional_symbol_sheet.svg`, `make_registry.py`: original candidate function assets, not canonical mechanics. New glyphs still require mapping and implementation.
- `data/frames.json`: K01–K09 original numerical fixtures retained, K10 Z11 exact same centre and half extent. All 10 coarse geometry/reference rasters are regression inputs; no individual image-generation briefs. `build_reference.py`: original offline prototype updated to iterate through Z11; requires numpy, scipy, geopandas, shapely, matplotlib, basemap, basemap-data, pyogrio and Natural Earth shapefile (pass explicit path). Not rerun here. Original LUT and projection diagnostic unchanged. `prepare_osm.py`: optional clipping/inventory helper for externally supplied dated extracts; requires osmium-tool, not a downloader or completed GIS pipeline.
- `visual_references/`: latest K09 and K10 DCI 4K concept PNGs and seven original game images. Style-only; not survey, authoritative labels, map tiles or geometry. No image prompts.
- `data/COPYING*`: bundled Basemap data licence materials; original Natural Earth and OSM attribution/provenance in specification 02; audit redistribution rights before release.

## Actual readiness
The original candidate and measured roundtrip report are retained. K10 numerical frame calculated analytically in Mercator strip; coarse geometry clipped from K09 and rendered, no new surveyed detail. Full OSM/GIS, local banks, current networks, DEM, land cover, municipal polygons, building footprints and palaeogeography still unavailable. The original acquisition failed (DNS/network and HTTP 429). No Godot client code, production GIS integration, engine tests or performance benchmarks have been executed here. This is a production implementation directive, not a completed renderer. See `PACKAGE_VALIDATION.json` and `CHANGELOG.md`.

`build.log` is the historical original nine-frame build log, not a report of the updated prototype execution. The K10 reference was produced separately by clipping the bundled K09 geometry.
