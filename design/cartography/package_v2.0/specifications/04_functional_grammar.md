# Functional cartographic grammar


Map a real facility to a proposed gameplay family, subtype and canonical asset/geometry. These IDs are **presentation registry proposals**, not invented approved mechanics or exhaustive game building definitions. R32 already establishes branching building families, generic fabric, standard facility, major facility/complex, named signature landmark, exceptional great work. Function, physical size, significance, heritage, ownership, operational condition, construction and project membership are independent. X29 wonder recognition is separate and retrospective, not a general landmark status. No modern test-fixture entry has an assessed ATLASIV wonder designation.

Use `data/feature_registry.csv`, `data/functional_glyph_paths.json`, `functional_symbol_sheet.svg` for reproducible candidate glyphs. Standard facility bare glyph; major facility thin circle; signature candidate fine diamond with same glyph ; use map-native plan geometry only when resolvable; great work double ring only when supported by actual game state; wonder rosette as separate designation only if game state explicitly provides it. Ruin/damage/status use separate line/status marker where actually verified. A project is an entity relating to one or multiple sites, not a generic replacement for facilities. Parks and protected areas are area features; district is not a single building; campus and organisation are separate records. Bridges are network assets with spans/endpoints; stadium is sports asset; same-name station is transit asset. Keep these independent IDs and physical geometry.

| Family | Examples | Core symbol |
|---|---|---|
| SPORT.STADIUM | Salt Lake Stadium, Eden Gardens | Oval with central playing field |
| TRANS.BRIDGE | Howrah, Vidyasagar, Vivekananda, Nivedita | Bridge/truss silhouette; subtype modifies physical drawing |
| TRANS.RAIL_TERMINAL | Howrah, Sealdah | Rail terminal glyph and track/footprint |
| TRANS.METRO_STATION | Salt Lake Stadium metro station | M/metro transit glyph; separate asset from stadium |
| TRANS.AIRPORT | Kolkata airport | Aeroplane glyph plus runway footprint |
| TRANS.PORT | Kolkata Dock System/Haldia | Anchor and actual docks |
| REL.TEMPLE | Dakshineswar | Temple silhouette; navaratna plan/silhouette subtype at adequate scale |
| REL.MONASTERY | Belur Math | Monastery glyph + integrated campus footprint where resolvable |
| REL.CHURCH | St Paul's Cathedral | Church silhouette |
| CULT.MEMORIAL | Victoria Memorial, Shaheed Minar | Monument; Victoria has museum secondary function |
| CULT.MUSEUM | Indian Museum | Museum glyph |
| CULT.SCIENCE_CENTRE | Science City | Public scientific education glyph; not industrial lab |
| CULT.LIBRARY | National Library | Book glyph |
| EDU.UNIVERSITY | Jadavpur, Calcutta campuses | Academic glyph and campus footprint |
| SCI.RESEARCH | Bose Institute, ISI | Research glyph and campus; secondary education if relevant |
| GOV.ADMIN / GOV.RESIDENCE | Writers' Building / Raj Bhavan | Administrative or official residence glyph |
| DEF.FORT | Fort William | Fort symbol and physical fortification |
| REC.PARK / ENV.BOTANIC_GARDEN | Maidan, Eco Park, Botanic Garden | Park/land cover, labelled area |
| ENV.WETLAND | East Kolkata Wetlands | Area boundary, aquaculture/marsh/agriculture swatches |
| ECON.COMMERCIAL_DISTRICT | Sector V | District polygon/morphology, not building icon |

Nine control points are provided from public reference sources, with explicit point-only status. Salt Lake Stadium and metro station are separate records. The rest of the feature catalogue is candidate only; locate from source data before depicting. Preserve landmark architecture: Howrah cantilever, Vidyasagar cable-stayed, Vivekananda steel truss, Nivedita extradosed; Victoria white marble dome; Dakshineswar navaratna; Howrah station red masonry; Belur Math local temple form; Science City recognizable forms; Salt Lake Stadium oval. No landmark may float on the wrong riverbank or replace its own actual footprint.


## Extensions
Education, health, government, religion, markets, logistics, energy, water services, culture, recreation, ecology and infrastructure each use data-driven function families. Add mosque, hospital, power generation, substation, water treatment, reservoir, drainage, theatre, warehouse, freight terminal, market and utility classes only after mapping to existing gameplay assets and rights; presentation identifiers do not create mechanics. Keep one reusable vector glyph per function plus independent significance/condition/status markers. New paths require legibility and legend parity tests. No standalone photographic or painted landmark cutouts, giant isometric buildings, decorative unrelated icons, false locations, or oversized tourist-map vignettes. For bridges use true deck and spans as network geometry; for terminals show tracks, platforms and station footprint; for stadia oval/field footprint; for airport actual runways and taxiways; for port actual basins, wharves and warehouses. At unresolved scale show a small anchored function glyph instead. Labels are direct serif lettering with subtle halos, compact leaders only when necessary. Do not encode heritage as function; keep physical size, owner, significance, operational status, construction, rights, heritage and wonder designation independent.
