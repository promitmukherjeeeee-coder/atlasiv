# Technology & Industrial Dependency Registry (TIDR) specification

The Technology & Industrial Dependency Registry is now a built, validated, machine-readable registry, version 0.2.0 (27 Nov 2026). It holds 1,202 technology nodes covering all 252 subtrees of a 12-domain, 80-discipline taxonomy, with at least four nodes in every subtree, plus:

- 195 production recipes;
- 80 materials with 151 quality bands, and 40 parts with nameplate ratings;
- 41 equipment classes with ten capability states;
- 22 facility archetypes, 21 services and 9 interface standards;
- 9 discovery-model families and 10 calibration records;
- 13 alternative pathways and 5 fixtures.

The validator proves that every node can be reached from the 10,000 BCE start: all 1,202 are reachable in 10 fixed-point rounds, and every one of the 195 recipe chains closes. It finds four industrial dependency cycles, and each one has a working bootstrap route. No mandatory scientific cycle exists. It reports zero errors and zero warnings. Every parameter now has an adopted value (section 22). A calibration pre-check run on the adopted values puts the first rotary steam engine at a median 10,550 years after the start and the FTL Grand Project at a median 106 years, both inside their targets. Engine calibration still has to confirm them. This tab is the authoritative prose specification. The registry files (`tidr_registry.json` and its sources) are the authoritative data. Version 0.2.0 includes the owner-approved follow-up of 27 Nov 2026: the rebuilt owner register, resolved parameters, and authoring to the planning floor.

Owner-approved directive: ATLASIV_Technology_Industrial_Dependency_Master_Claude_Prompt.md (27 Nov 2026). It complements the Integrated Master Directive and does not replace it.

## 1. What was delivered and where it lives

| Deliverable | Location | Status |
| --- | --- | --- |
| Authoring tables (taxonomy, nodes, resources, industry, recipes, discovery, terminal channels) | `tidr/content/*.tsv`, `*.yaml` | Drafted, valid |
| Canonical registry bundle with content hash | `tidr/build/tidr_registry.json` | Generated, valid |
| Human-readable catalogue (every node with its routes; every recipe) | `tidr/build/catalogue.md` (in the delivered package) | Generated |
| Dependency matrix (tech edges plus recipe inputs, equipment, competences, services) | `tidr/build/dependency_matrix.csv` (4,540 rows) | Generated |
| Owner-system register (29 systems, every mechanic assigned) | `tidr/registries/state_ownership.yaml`, tab "Owner-System Register (27 Nov)" | Rebuilt, valid |
| Calibration pre-check | `tidr/tools/calibration_precheck.py`, `tidr/build/calibration_precheck.json` | Run; CAL-008 and CAL-009 inside range |
| Coverage manifest (counts, status, bootstrap proof, cycles, fixtures) | `tidr/build/coverage_manifest.json` | Generated |
| Validator and builder | `tidr/tools/build.py` | Run; exit 0 |
| Reference model of the discovery and capacity maths (integer arithmetic) | `tidr/tools/hazard_ref.py`, tests TD-01 to TD-09 | Run; 9 of 9 pass |
| Mathematical and computational specification | Computational Doctrine, section 24 | Integrated |
| Decisions | ADR-077 to ADR-083 | Proposed |
| Mechanics | A24, K74 to K76, R36 to R39, U22 (489 mechanics in total) | Integrated |
| WS-E1 interface specification and showcase view WS-E1/V1 | Section 15 below; Interface Architecture chart v3.7 | Integrated |

## 2. Architecture: one registry, six views, no live state

The registry is one static content pack compiled at build time. It is never a world-state owner. Six graph views are projections of the same records:

- **Scientific:** theory, mathematics, observation and synthesis edges.
- **Technical:** design and engineering edges.
- **Institutional:** competences, accreditation, standards and services provided by institutions.
- **Industrial:** recipes, materials, parts, equipment and facilities.
- **Infrastructure:** services, networks and site requirements.
- **Deployment:** what an actor can actually field, given its holdings.

Live state stays with its owners:

| Live state | Owner |
| --- | --- |
| Actor knowledge and lifecycle states | OS-KNOW (K40 to K62) |
| Installed equipment, facilities, stocks and capacity | OS-PROD |
| Competence holders and levels | OS-POP and OS-INST |
| Populations, including viable seed (ADR-069) | OS-ECOLOGY |
| Water | OS-HYDRO |
| Transport services | OS-TRANSPORT |
| Archaeological record | OS-RECORD |

The registry service (A24) answers static queries: prerequisites, routes, recipes, and site and service requirements. Owners combine those answers with their own state. No view adds facts that the registry lacks. This follows AX-2 (knowledge versus capability) and AX-3 (truth isolation).

Every owner tag in the registry is now checked against the rebuilt owner-system register (`state_ownership.yaml`, 29 systems). The three earlier placeholder tags are resolved:

- climate and weather: OS-CLIMATE;
- hazards and accidents: OS-HAZARD;
- electricity, water and telecom network services: OS-TRANSPORT, the attested owner of networks and flows.

Mineral deposits and site geology are owned by OS-TERRAIN, the one owner system that had to be reconstructed.

## 3. Hierarchy and coverage

The hierarchy has five levels: domain → discipline → subtree → node → implementation. Every subtree now holds at least one node.

| Domain | Name | Disciplines | Nodes |
| --- | --- | --- | --- |
| FOR | Formal sciences | 6 | 76 |
| PHY | Physical sciences | 7 | 88 |
| EAR | Earth and planetary sciences | 6 | 61 |
| BIO | Biological sciences | 6 | 56 |
| AGR | Agricultural sciences | 6 | 99 |
| MED | Medical and health sciences | 6 | 85 |
| ENG | Engineering sciences | 6 | 94 |
| IND | Industrial and materials sciences | 9 | 184 |
| ENR | Energy and infrastructure | 8 | 169 |
| INF | Information and computational sciences | 8 | 140 |
| HUM | Human and social sciences | 7 | 86 |
| FRO | Frontier and Earth-facing space sciences | 5 | 64 |

**Node types.** Each node has one of 12 types:

| Type | Nodes |
| --- | --- |
| CRAFT | 106 |
| MATH | 70 |
| THEORY | 110 |
| OBS | 45 |
| PRACT | 141 |
| COMPM | 59 |
| DESIGN | 248 |
| ENGM | 44 |
| PROCESS | 187 |
| INTEG | 143 |
| SYNTH | 22 |
| FRONT | 27 |

**Scientific status.** Each node also records how established it is:

| Status | Meaning | Nodes |
| --- | --- | --- |
| EST | Established | 1,151 |
| EXT | Extrapolated | 34 |
| SPEC | Speculative | 2 |
| FIC | Fictional; every FTL stage | 15 |

**Reference horizons.** Horizons H0 to H8 are descriptive labels for when a node appears in the reference history. They are never era gates and never unlock conditions. Node counts by horizon:

| Horizon | Nodes |
| --- | --- |
| H0 | 51 |
| H1 | 95 |
| H2 | 122 |
| H3 | 97 |
| H4 | 197 |
| H5 | 231 |
| H6 | 200 |
| H7 | 153 |
| H8 | 56 |

**Initial knowledge.** 51 nodes are present at the 10,000 BCE start (34 universal, 17 regional). They include the Upper Palaeolithic kit: bone and antler tools, needles, spear throwers, bows and heat-treated flint.

- Universal nodes (flag Y) are present for every band.
- Regional nodes (flag R) are present only where the start evidence supports them. Examples are cultivation, herding, pottery, clay construction and pilotage.

## 4. ID convention (ADR-078)

IDs are permanent. A stable ID is never reused and never renumbered. The slug is unique within its namespace. The prefixed ID is globally unique. The validator flags a slug reused across namespaces.

| Namespace | Prefix | Example | Count |
| --- | --- | --- | --- |
| Domain, discipline, subtree | `DOM-`, `DISC-`, `SUB-` | `SUB-ENG-ELE-MAC` | 12 / 80 / 252 |
| Technology node | `TECH-<subtree>-<SLUG>` | `TECH-ENG-ELE-MAC-ELECTRIC_MOTOR_INDUCTION` | 1,202 |
| Implementation (recipe) | `IMPL-` | `IMPL-INDUCTION_MOTOR_ASSEMBLY` | 195 |
| Competence | `COMP-` | `COMP-SEMICONDUCTOR_PROCESS` | 33 |
| Material and band | `MAT-<slug>@<BAND>` | `MAT-SILICA_SAND@LOW_IRON` | 80 / 151 |
| Part (product, component) | `PART-` | `PART-INDUCTION_MOTOR` | 40 |
| Equipment class | `EQP-` | `EQP-LITHOGRAPHY_STEPPER` | 41 |
| Facility archetype | `FAC-` | `FAC-SEMICONDUCTOR_FAB` | 22 |
| Service | `SVC-` | `SVC-ELECTRICITY_HV_RELIABLE` | 21 |
| Standard | `STD-` | `STD-POWER_AC_FREQ` | 9 |
| Observation (world evidence) | `OBS-` | `OBS-GALENA_CRYSTALS` | 45 |
| Pathway | `PATH-` | `PATH-STEEL-EAF` | 13 |
| Discovery model, calibration | `DMOD-`, `CAL-` | `DMOD-THEORY_EFFORT`, `CAL-009` | 9 / 10 |
| Dependency group, edge | `DEP-`, `EDG-` | derived at build from node, route and group | 3,598 edges |
| Fixture | `FX-` | `FX-INDUCTION-MOTOR` | 5 |

## 5. Node schema

Each node row carries these fields:

| Field | Meaning |
| --- | --- |
| slug | Name used for the node |
| name | Display name |
| subtree | Position in the hierarchy |
| type | One of the 12 types above |
| sci_status | EST, EXT, SPEC or FIC |
| ref_horizon | H0 to H8 |
| discovery_model | Which DMOD family governs its discovery |
| routes | One or more discovery routes (section 6) |
| initial | Y, R or N |
| terminal | Free text recording the terminal effect, when the node is a leaf |

The build derives six more items:

- the prefixed ID;
- edges, numbered by node, route and group;
- the shortest bootstrap round;
- the route by which the node was first reachable;
- the terminal channel;
- the content hash.

## 6. Edges, routes and groups

A node has one or more **discovery routes**. Each route has a kind:

- empirical
- theoretical
- observational
- engineering
- industrial
- synthesis
- biological
- frontier

A route is an AND of **groups**. A group is an OR of **tokens**. Groups separated by `;` are all required; tokens separated by `|` are alternatives within a group.

| Token | Refers to |
| --- | --- |
| `t:` | Technology |
| `c:` | Competence |
| `e:` | Equipment |
| `m:slug@BAND` | Material at minimum band |
| `s:` | Service |
| `o:` | World observation |
| `p:` | Part |

A group written `w:<token>` is a **weighted enabler**. It raises the hazard but never gates it.

Every node also inherits four **transfer route templates**:

- **licensed:** the gate adds a treaty or contract; the hazard is replaced by a learning duration.
- **imported:** grants operate and maintain states only, never design or reproduce.
- **reverse engineering:** works from held artefacts, with competences and equipment one grade below.
- **documentary:** recovers knowledge from records (OS-RECORD, I21) but not tacit competence.

Routes are stage-specific: a route gates one K44 or K50 transition, never the whole lifecycle. Alternative pathways at node level now cover 16 nodes with two named routes. Examples:

- the induction motor: theory or empirical;
- the semiconductor diode: crystal detector or solid-state theory;
- the telescope and the microscope: spectacle makers or optics;
- the rotary steam engine: tinkering or thermodynamics;
- synthetic fertiliser: high-pressure synthesis or electric-arc fixation;
- optical glass: empirical melting or optics-led melting;
- double-entry bookkeeping: with or without place value.

Hundreds of further alternatives sit inside OR groups. Thirteen PATH records name whole chains, used by the planner and Comparison mode: three steel routes, steam versus hydro power, mechanical versus electronic computing, and solar versus wind.

## 7. Cycle policy and result

Strongly connected components are computed over the union of hard tech edges.

- **Rejected:** a cycle made only of scientific types (MATH, THEORY, OBS, SYNTH) with no route that escapes it.
- **Legitimate:** an industrial loop, provided the fixed-point reachability proof shows a bootstrap route.

Result: four components, all bootstrapped and none scientific.

| Loop | Members | Bootstrap |
| --- | --- | --- |
| Steam and machining | Atmospheric engine, boiler making, boring mill, rolling mill, rotary engine | Water-wheel boring and rolling before steam |
| Electricity and steel | AC grid, alloy steel, breakers, power station, arc furnace, milling machine, silicon steel, steam turbine, transformer | Soft-iron transformers and crucible alloy steel before arc melting |
| Oil and engines | Drilling, refining, internal combustion engine | Steam drilling and surface seeps before engines |
| Dynamo and DC motor | Dynamo, DC motor (the empirical dynamo route runs through the motor) | Induction-based routes reach both first |

The semiconductor tool loop is also handled. Chip-controlled tools need chips; the bootstrap uses tools built with discrete transistors or programmable controllers.

## 8. Grades, horizons and bands are three different axes

- **Grades G1 to G4** stay per chain, as approved (R4, Deep Dives 1.1). A grade measures integration depth above refined materials. It is never a tier sequence or a universal multiplier. Parts carry a grade; materials do not.
- **Quality bands** are ordered within one material, for example silica sand COMMON < LOW_IRON < HIGH_PURITY. A recipe names its minimum band. Its output band can never exceed what its inputs and metrology allow.
- **Horizons** are reference labels only (section 3).

## 9. Materials, quality bands and quality gates (R36)

Each of the 60 materials has:

- a family;
- a unit;
- ordered bands;
- optionally a natural source (an OBS deposit or population);
- a sparse ordinal property vector, scored 0 to 5. Properties used so far: strength, hardness, heat tolerance, conductivity, corrosion resistance, optical quality and purity.

**Specification matching.** An input slot `m:X@B` accepts stock of X at band B or higher. Band order is the declared list order. Matching is a deterministic greedy over bands, lowest acceptable band first, so higher bands are not spent wastefully (Doctrine 24.6).

**Quality gates.** Fixture FX-GLASS-QUALITY checks two cases:

- Common sand caps glass at COLOURED. Clear glass needs LOW_IRON sand.
- Optical glass is limited to OPTICAL_STD until interferometric metrology exists. OPTICAL_PRECISION is a separate recipe that selects and anneals against interferometric acceptance.

**Abstract classes.** Pharmaceutical precursors, active ingredients, process gases and process reagents are abstract classes. No compound, formulation or synthesis route is named anywhere in the registry.

## 10. Recipes and the capacity chain

A recipe (IMPL) records:

- its enabling tech;
- outputs and inputs, with each input at a minimum band;
- equipment, competences with minimum levels, and services;
- labour in person-hours, energy in MJ by carrier, duration in days and yield;
- by-products and site requirements;
- an optional `kind`: repair, recovery or equipment_build.

All values are adopted as baseline v1 and labelled with their units. CAL-010 checks them against references.

Capacity is a chain of six integer quantities per facility and interval (Doctrine 24.5, test TD-08):

| Quantity | Definition |
| --- | --- |
| Installed | Nameplate capacity of the installed equipment set |
| Available | installed × availability (maintenance, failures, staffing) |
| Feasible | available if every site requirement holds, otherwise 0 |
| Realised | feasible × min(input fill ratio, service fill ratio) |
| Saleable | min(realised, demand) |
| Delivered | min(saleable, transport service reservation) |

Each quantity is at most the one before it. The chain is computed by OS-PROD. It never lives in the registry.

## 11. Equipment capability states and the machine-tool bootstrap (R37)

An equipment class lists what each of ten **capability states** requires:

- design
- manufacture
- import
- install
- operate
- diagnose
- maintain
- repair
- refurbish
- reproduce

Holding one state never implies another. Seven classes carry an ordinal **tolerance class**, T1 (coarse) to T6 (nanometric). Two rules govern the bootstrap:

- A machine tool reproduces itself at most one tolerance class higher, and only with metrology.
- The first metal lathe comes from the wood lathe and the forge at T2.

**Imported precision equipment.** The fixture is FX-IMPORTED-STEPPER. An imported lithography tool can be operated with domestic competence. Maintenance needs `svc_precision_spares`, and repair needs vendor field service. An embargo removes both, and available capacity then decays. Reproduction needs domestic advanced lithography.

**Relation to K50.** K50 gives per-actor capability states for a technology. R37 gives per-equipment-class states. A K50 state of "commercially feasible" needs the manufacture or import state of every equipment class its recipes use.

## 12. Services, reservations and standards (R38, R39)

**Services.** Facilities consume services: electricity at three qualities, water, ultrapure water, process gases, cryogenics, transport, laboratory testing, regulatory release, precision spares, vendor service, high-performance computing, telecoms, dating and translation.

- A service is provided by an owner and **reserved** per interval at the ADR-011 cadence.
- A reservation is a booking against provider capacity, not a stock. Capacity is never counted twice.
- Contract-gated services (vendor field service, licensed knowledge) are removed by embargoes (E-series) and conflict.

**Standards.** Nine standards are defined:

- power frequency
- DC distribution
- rail gauge
- screw thread
- weights and measures
- containers
- network protocols
- pharmacopoeia
- writing system

Incompatibility is a conversion cost, never a prohibition. Fixture FX-STANDARDS checks two cases:

- A 50 Hz to 60 Hz interconnection needs a converter, losing 4 per cent with a rotary converter or 2 per cent with power electronics.
- A gauge break forces transshipment.

## 13. Site feasibility

Facility archetypes declare site requirements as world queries:

- hydro head;
- dam site;
- vibration;
- seismicity;
- cooling water;
- insolation or wind class;
- land area;
- hazard buffers.

Requirements are read from OS-HYDRO, from W11 deposits and from the pending climate owner. Feasibility is the conjunction of all requirements. Fixture FX-SITE-FEASIBILITY checks two cases: a mill site needs 2 to 10 m of head, and a fab needs very low vibration.

## 14. Discovery model (K74, Doctrine 24.4, ADR-079)

Discovery runs per actor, per node, per route.

**Gate.** G = 1 only when every hard group of the route is satisfied in the actor's own holdings, under OS-KNOW for knowledge and the owners for the rest. Otherwise G = 0.

**Hazard rate.**

λ = G · λ0 · fC · fR · fE · fK · fN

The terms are:

- λ0: the family base rate (table below).
- fC: practitioners or researchers.
- fR: funded effort.
- fE: exposure or access to the phenomenon, material band or facility.
- fK: competence and prerequisite depth.
- fN: network contact.

Each factor is a bounded multiplier and is clamped to its declared range (TD-05). Weighted enablers multiply fK. Each weighted enabler held adds ×1.25, at most two are counted, and the result is capped by the fK bound.

**Cumulative hazard.** H is the sum of λ·Δt over exact event intervals, in Q32.32 fixed point. It is split-invariant (TD-03, TD-07).

**Threshold.** The threshold is drawn once:

T = −ln(1 − U), with U = counter_rng(seed, actor, node, route, attempt)

The draw uses integer-only ln (TD-01: error below 10⁻⁶).

**Episode.** A discovery episode fires at the first time H ≥ T. There are no rerolls. A new attempt number is used only after a K44 regression closes the attempt (TD-02). The fired-share test matches P = 1 − exp(−H) within 1.5 percentage points (TD-06).

**Effect.** An episode advances one K44 or K50 transition on the node, never more. Knowledge and capability remain separate.

| Family | Adopted λ0 per year | Calibration bounds | Calibration |
| --- | --- | --- | --- |
| INITIAL_ONLY | 0 | 0 | none |
| CRAFT_EXPOSURE | 0.006 | 0.002 to 0.02 | CAL-001, CAL-002 |
| OBSERVATION | 0.015 | 0.005 to 0.05 | CAL-003 |
| THEORY_EFFORT | 0.03 | 0.01 to 0.08 | CAL-004 |
| SYNTHESIS | 0.015 | 0.005 to 0.04 | CAL-004 |
| ENGINEERING_WORK | 0.06 | 0.02 to 0.15 | CAL-005 |
| INDUSTRIAL_TRIAL | 0.035 | 0.01 to 0.1 | CAL-005, CAL-006 |
| BIO_GENERATIONAL | 0.0008, further bounded by generation time | 0.0005 to 0.005 | CAL-002, CAL-007 |
| FRONTIER_STAGED | 0.07, only while the X4 stage is funded | 0.02 to 0.2 | CAL-008 |

**Factor definitions (adopted).** The product of all factors is clamped to [0.01, 16].

| Factor | Formula | Bounds |
| --- | --- | --- |
| fC | sqrt(C / C_ref), C = active practitioners or researchers; C_ref per family: craft 1,000, biological 2,000, observation 50, theory and synthesis 100, engineering and industrial 200, frontier 2,000 | 0.02 to 4 |
| fR | 1 + E / E_ref, E = funded person-years per year; craft, observation and biological routes are unfunded (fR = 1) | 1 to 4 |
| fE | 0.1 + 0.9 × share of exposure needs met | 0.1 to 1 |
| fK | (held level / required level) × 1.25 per weighted enabler held, at most two counted | 0.25 to 2 |
| fN | 1 + 0.5 × share of contacted actors holding the node | 1 to 1.5 |

**Calibration pre-check.** `calibration_precheck.py` runs the adopted values on a simple single-world model: 60 runs, with fC driven by a reference world-population curve and funded effort rising from 1700. Results:

| Target | Range | Pre-check median | Result |
| --- | --- | --- | --- |
| CAL-009: years to the first rotary steam engine | 9,000 to 13,000 | 10,550 (10th to 90th percentile: 700 BCE to 1502 CE) | Inside |
| CAL-008: FTL project duration | 40 to 150 years | 106 | Inside |

The pre-check also shows that crafts and early print run ahead of the historical reference in a single connected world. Writing has a median of 6940 BCE and the printing press 2600 BCE. In the engine, settlement, literacy and institutional factors gate these, and engine calibration must confirm the medians. Getting there needed one change: the fC lower bound moved from 0.1 to 0.02, inside the calibration method's rules. No node-specific constant was used.

**Calibration records.**

| Record | Target | Range |
| --- | --- | --- |
| CAL-001 | Craft diffusion, years to half of connected communities | 300 to 3,000 |
| CAL-002 | Share of runs with cultivation by 7000 BCE, suitable regions | 0.4 to 0.9 |
| CAL-003 | Observation lag after the instrument, years | 5 to 80 |
| CAL-004 | Theory lag, years | 10 to 120 |
| CAL-005 | Theory to prototype, years | 3 to 40 |
| CAL-006 | Prototype to commercial output, years | 5 to 30 |
| CAL-007 | Generations to a new landrace band | 20 to 400 |
| CAL-008 | FTL Grand Project duration, years (owner tuning; fictional) | 40 to 150 |
| CAL-009 | Years from 10,000 BCE to the first rotary steam engine (a reference, not a script) | 9,000 to 13,000 |
| CAL-010 | Recipe values, within a factor of 10 of a cited reference | 0.1 to 10 |

The method is to run reference campaigns headless, compare the medians with each range, and adjust λ0 and the factor bounds only. No node-specific fudge factor is allowed.

## 15. Path dependence, transition and development styles (K76, K1 amended)

**Lock-in index.** For a capability C in a region:

L(C) = s · k

where:

- s is the installed share of C's capacity;
- k is complementarity: the share of installed equipment and standards whose recipes need C.

**Switching cost.** For a move from C to C′:

S = stranded book value + retraining (competence gap × training years × headcount) + standards conversion + reservation penalties

The planner and the AI read L and S. Nothing forbids a switch; S makes it costly. Obsolescence (K15) books the stranded value.

**Development styles.** The five styles are descriptive portfolios: conventional, solar, nature, cyber and steampunk. An actor's style score is:

score(style) = Σ over signature nodes held of (installed-capacity share)

Scores are normalised to sum to 1, carry no exclusivity and give no bonus. They label what an actor did; they never constrain what it can do. This amends K1's "path styles" wording.

## 16. Technology Development Planner (K75, ADR-082)

The planner answers one question: what is the cheapest way to reach target X from what the actor knows and holds now? It reads only the actor's **known** graph. Unknown nodes appear as frontier placeholders (AX-3).

**Expected time to a node.**

τ(n) = 0 if n is held

τ(n) = min over routes r of ( max over groups g in r of ( min over tokens x in g of τ(x) ) + 1/λ̂(n, r) )

λ̂ is the actor's estimate of the hazard at current effort. Min and max are superior functions, so Knuth's generalised Dijkstra solves the AND/OR graph exactly and deterministically. Ties break by stable ID.

**Outputs.** The planner returns three things:

- the hyperpath;
- the critical chain;
- the resource cost, summed over the hyperpath's research effort and recipe build-outs.

Its views are the Pathways mode and the Development Planner showcase. It advises only. It never queues research by itself (control policy unchanged).

## 17. The twelve vertical slices

Batch 02 deepened every slice with 147 nodes. Batch 06 then added 85 more in slice subtrees, and recipe batch 03 added 71 slice recipes. Examples of what was added:

- the Upper Palaeolithic kit and paddy, terrace and raised-field farming;
- finery, cementation, hot blast, basic oxygen, continuous casting, and gas and hydrogen direct reduction;
- compound and superheated steam;
- lamps, cables and variable-speed drives;
- tablets, sterile manufacture, biologics and chromatographic release, all as abstract classes;
- zone refining, CMOS, DRAM and packaging;
- electrolysis, heat pumps, grid batteries, offshore wind and biofuels;
- FTL support stages, all fictional.

| Slice | Core nodes | Recipes | Check |
| --- | --- | --- | --- |
| Stone tools | Knapping, blade technology, microliths and hafting, polished stone, abrasive polishing | Knapping blades, grinding axes | Initial set |
| Agriculture and domestication | Wild harvest, seed storage, cultivation (biological), landraces, irrigation (basin, canal, lift, drip), ploughs, herding, dairying, fertiliser | Cereal field, irrigated field, quern, watermill | ADR-069: seed stays an OS-ECOLOGY population |
| Pottery and ceramics | Pottery, updraft kiln, wheel, glazes, chambered kiln, stoneware and porcelain, brick, refractories, insulators | Seven firing recipes | Refractories feed metallurgy |
| Writing and administration | Proto-writing, token accounting, written record, media, paper, printing, bookkeeping, census, law, bureaucracy | Tablets, paper vat, press | Script standard bridges to L-series |
| Iron and steel | Bloomery to crucible, blast furnace, coke, puddling, converter, open hearth, arc furnace, alloy, silicon and super-alloy steels | 20 recipes | Three PATH routes to steel |
| Hydraulic engineering | Canals, qanat, aqueducts, locks, pumps, water turbines, pipe networks, utilities | Canal, aqueduct, hydro station | Site head requirements |
| Steam power | Boiler making, atmospheric and rotary engines, high pressure, locomotive, steamship | Boiler, engine build, operation | Bootstrapped steam and machining loop |
| Electrification | Battery to induction, dynamo, alternator, polyphase, transformer, grid, interconnection, rectification, HVDC | Wire, laminations, motor, transformer, generation | FX-INDUCTION-MOTOR |
| Pharmaceutical manufacturing | Materia medica to chemistry, standardised manufacture, antibiotics class, vaccines class, regulation | Abstract API batches, release, finishing | Release is a quality gate |
| Semiconductors | Crystal diode, purification, transistor, lithography, deposition, IC, microprocessor, advanced node | Silicon smelt and purify, wafer, IC, packaging | FX-IMPORTED-STEPPER; tool loop bootstrapped |
| Renewable transition | Passive solar, solar thermal, PV, wind, storage, dispatch, demand response | PV cells and modules, solar farm, wind turbine, batteries | PATH solar versus wind; style scoring |
| FTL Grand Project (fictional) | Six FIC stages: metric framework, exotic-field hypothesis, bench anomaly, scaled test, drive integration, first demonstration | Coil fabrication, exotic substrate | Ends the Grand Campaign (X4); no post-FTL play (OD-3) |

## 18. Fixture: the polyphase induction motor

The motor (`TECH-ENG-ELE-MAC-ELECTRIC_MOTOR_INDUCTION`) has two routes:

- **Theory:** polyphase theory + induction + silicon steel or soft iron + machine design + electrical engineering + test bench.
- **Empirical:** alternator + DC motor + electrical components, plus the same materials, competence and bench.

Six cases are specified. The validator checks the static ones (5 of 5 pass).

| Case | Expectation |
| --- | --- |
| Knowledge only | Known, but cannot manufacture or operate |
| Imported operation | Imported motors run with an electrician; repair needs the rewind recipe and a coil winder |
| Domestic production | The assembly recipe is runnable from bootstrap (proved) |
| Grid-constrained deployment | Without `svc_electricity_lv` reserved, deployment fails |
| Obsolescence | Power electronics shifts demand to variable-speed drives; the motor stays valid |
| Repair and recovery | Rewind recipe; end-of-life recovery yields copper and sorted steel scrap |

## 19. WS-E1 interface: Technology & Industrial Dependency workspace

WS-E1 stays at its approved place in the Knowledge workspace group. Its showcase is **WS-E1/V1 "The Great Technology & Industrial Dependency Tree"** (U22), added to the Interface Architecture chart v3.7. Truth isolation applies throughout: an actor sees only nodes it knows, plus frontier stubs, unless OD-15 selects the full-atlas mode.

**Modes.**

| Mode | Purpose | Main content |
| --- | --- | --- |
| Atlas | The whole known graph | Domain rings, subtree clusters, horizon bands, held/known/frontier colouring |
| Disciplines & Subtrees | Browse the hierarchy | Treemap by node count and actor progress; drill to node cards |
| Pathways | Compare routes to a target | Planner hyperpath, critical chain, PATH records side by side |
| Industrial Dependencies | Upstream and downstream for a recipe or product | Bill of materials, bands, equipment states, services, bottleneck flags |
| Infrastructure Readiness | Can this site host this facility? | Site requirement checklist, service reservations, feasible capacity |
| Comparison | Two actors, two regions, or now versus then | Capability-state matrices, style scores, lock-in and switching cost |
| Knowledge Frontiers | Where discovery is live | Open routes with gate status, hazard estimate, factor breakdown, attempt history |

**Semantic zoom.** There are four levels:

1. Domains: 12 rings.
2. Disciplines: 80 clusters.
3. Subtrees: 252 tiles.
4. Nodes and implementations.

Edges are aggregated as bundles above level 4. Layout is precomputed at content build time, with deterministic coordinates. Only state colouring is live (ADR-081).

**Six showcase and production views.**

```
V1 Master graph (Atlas, zoom 1-4)
┌──────────────── search ▸ filters: domain · type · status · held/known/frontier ─────────────┐
│  [ring FOR]  [ring PHY] ... 12 rings, horizon bands H0..H8 run outward                       │
│      ● held   ○ known-not-held   ◌ frontier stub   ── hard edge   ┄ weighted                 │
│  click node → right rail: node card (routes, gate status, K44/K50 states, recipes)           │
└──────────────────────────────────────────────────────────────────────────────────────────────┘
V2 Deep industrial view (Industrial Dependencies)
┌ target: PART-INDUCTION_MOTOR ───────────────────────────────────────────────────────────────┐
│ lamination stack ◀ electrical steel@SILICON|SOFT_IRON ◀ steel ◀ pig iron ◀ ore, coke        │
│ magnet wire ◀ copper@ELECTROLYTIC ◀ blister copper ◀ ore         insulation@CLASS_B          │
│ equipment: coil winder [manufacture ✓ operate ✓ repair ✓]  lathe [reproduce ✓]               │
│ services: electricity LV reserved 42/50 kW   bottleneck ▲ ball bearings (imported)           │
└──────────────────────────────────────────────────────────────────────────────────────────────┘
V3 Pathway comparison        V4 Site readiness inspector       V5 Knowledge frontier        V6 Development planner
┌ PATH-STEEL-COKE ┐┌ -EAF ┐  ┌ FAC-SEMICONDUCTOR_FAB @ site ┐   ┌ open routes ranked by λ̂ ┐  ┌ goal: t:transistor ┐
│ τ 38 y  cost ▮▮▮ ││ τ 22 │  │ vibration very_low  ✗ moderate│  │ node · route · gate ✓/✗  │  │ hyperpath, critical │
│ lock-in L 0.61   ││ L .12│  │ HV reliable 30 MW   ✓ reserved │  │ fC fR fE fK fN bars      │  │ chain, effort plan, │
│ switching S ...  ││ S ...│  │ ultrapure water     ✗ missing  │  │ H/T hidden (truth iso.)  │  │ advice only         │
└──────────────────┘└──────┘  └ feasible 0 → reasons listed ──┘   └──────────────────────────┘  └─────────────────────┘
```

The thresholds T and the cumulative H are never shown to the player. They are engine truth. The frontier view shows the actor's estimated hazard only.

## 20. Integration index

| Document | Change |
| --- | --- |
| Final Master Vision | New 9.27 Technology & Industrial Dependency Registry; 10. Open questions gains OD-15 to OD-18 |
| Mechanics | K1 amended (styles descriptive); R3, R4 and K15 cross-linked; new A24, K74, K75, K76, R36, R37, R38, R39, U22; total 489 |
| Deep Dives | 1.1 to 1.3: grades, bands and horizons kept as separate axes; pointer to this tab |
| Computational Doctrine | Section 24: registry build, graph semantics, discovery hazard, capacity chain, matching, planner, scaling, tests TD-01 to TD-12 |
| Architectural Decision Registry | ADR-077 to ADR-083 (proposed) |
| Roadmap | TIDR work items placed in Passes 2b, 3 and 4 |
| Integration Ledger | TIDR rows, unresolved register, owner decisions |
| Interface Architecture chart | v3.7: WS-E1/V1 added; WS-E1 modes recorded |
| Owner-System Register | New tab: 29 owner systems, all 489 mechanics assigned; ADR-084 |

## 21. Registry status

The planning ranges are not quotas. Current position against them:

| Measure | Now | Planning range | Gap |
| --- | --- | --- | --- |
| Technology nodes | 1,202 | 1,200 to 2,000 | Floor reached |
| Recipes | 195 | 1,000 to 2,500 | 805 more for the floor |
| Tech edges | 3,598 (4,540 matrix rows) | 15,000 to 40,000 | Grows as recipes and routes deepen |

Status counts:

| Status | Count |
| --- | --- |
| Planned | 0 nodes (805 recipes) |
| Drafted | 1,202 |
| Valid | 1,202 |
| Reviewed | 0 |
| Parameters adopted | 1,202 |
| Calibrated | 0 (2 targets pre-checked) |
| Implemented | 0 |
| Benchmarked | 0 |

Nothing is reviewed, calibrated, implemented in the engine or benchmarked.

## 22. Parameter register (resolved 27 Nov 2026)

All fifteen parameters now have adopted values. These values are set in the registry, and engine calibration may move them only inside their calibration bounds.

| ID | Parameter | Adopted value | Where |
| --- | --- | --- | --- |
| RP-T01 | λ0 per family | Section 14 table, inside the calibration bounds | discovery.yaml `parameters.lambda0_per_year` |
| RP-T02 | Factor bounds and formulas | Section 14 factor table; product clamped to [0.01, 16] | `parameters.factors` |
| RP-T03 | Weighted-enabler multiplier | ×1.25 each, at most two counted | `parameters.weighted_enabler` |
| RP-T04 | Recipe numbers | Adopted as baseline v1 for all 195 recipes, with units; checked by CAL-010 | recipes*.yaml |
| RP-T05 | Nameplate ratings | Every one of the 40 parts carries a rating and unit | resources.yaml `parts` |
| RP-T06 | Tolerance-class step rule | +1 class per generation with metrology, 0 without, ceiling = facility metrology class (T1 measure standards, T2 balance, T4 mechanical metrology, T6 interferometry) | industry.yaml `parameters.tolerance_rule` |
| RP-T07 | Standards conversion | Frequency 4 per cent rotary or 2 per cent electronic; DC 3 per cent; gauge break 1 day plus 0.5 person-hours per tonne; thread mismatch spares ×1.15; protocol gateway 5 per cent; pharmacopoeia retest 30 days; non-container handling ×3 | `parameters.standards_conversion` |
| RP-T08 | Lock-in and switching | L = s·k; S as section 15 with one interval of booked service cost per broken reservation; the AI switches when 20-year benefit (4 per cent discount) exceeds S × (1 + L) | discovery.yaml `parameters.path_dependence` |
| RP-T09 | Availability | By equipment family, 0.60 (frontier) to 0.95 (mechanical), default 0.85; competence shortfall, lost spares and lost maintenance multiply it, with floors | industry.yaml `parameters.availability_by_family` |
| RP-T10 | Licensed transfer | 3 years × (1 + missing prerequisite depth) / fK, between 1 and 15 years; reverse engineering λ0 ×0.5; documentary recovery λ0 ×0.7, knowledge only | discovery.yaml `parameters.licensed_transfer` |
| RP-T11 | Growth to the planning floor | 1,202 nodes, every subtree at least 4; recipes continue in later batches | content |
| RP-T12 | Missing deposits | Nine observations added: phosphate, potash, sulfur, salt, natural gas, alloying ores, rare earths, lithium, helium; nine matching materials | resources.yaml |
| RP-T13 | Terminal channels | 30 channels, each mapped to named mechanics (for example ENG.ELE → R11, MED → P19 and P27) and checked against the owner register; 317 leaves inherit them, and leaves with their own effect carry an explicit terminal | terminal_channels.yaml |
| RP-T14 | Owner tags | Resolved by the rebuilt register: OS-CLIMATE, OS-HAZARD, OS-TRANSPORT, OS-TERRAIN | registries/state_ownership.yaml |
| RP-T15 | Planner estimate | The actor's own holdings are exact; exposure is believed (unknown deposits count as absent); frontier stubs use family λ0 × 0.5; thresholds, cumulative hazard and undiscovered facts are never read | discovery.yaml `parameters.planner_estimate` |

## 23. Architectural conflicts and how they are held

| ID | Conflict | Resolution in this revision |
| --- | --- | --- |
| CF-T01 | K1 called path styles a structural choice; the directive makes them descriptive | K1 amended; old behaviour removed; no bonuses (ADR-083) |
| CF-T02 | R4 "four grades" read as tiers | Kept per chain; quality bands added as a separate axis |
| CF-T03 | K50 capability states versus per-equipment capability states | Both kept; K50 commercial feasibility requires R37 states for every recipe's equipment |
| CF-T04 | Registry ownership versus the single-writer rule | Registry is static content under A24; no live state; owners unchanged |
| CF-T05 | Seed as commodity | Grain is harvested output only; viable seed stays in OS-ECOLOGY (ADR-069) |
| CF-T06 | Utility network owner not identifiable in the available corpus | Resolved: OS-TRANSPORT owns networks and flows, as the attested WS-E4 and WS-E5 readers show |
| CF-T07 | ADR-038 counted 28 owner systems (30 after OD-1), but only 26 draft names survive | Register rebuilt with 29 systems: 26 attested, 2 approved and OS-TERRAIN reconstructed. No other unowned state family exists, so the second lost name has no scope left (ADR-084) |

## 24. Owner decisions requested (proposed defaults)

| ID | Decision | Proposed default |
| --- | --- | --- |
| OD-15 | Player-facing tree visibility | Immersive by default: known graph plus frontier stubs. A per-campaign "Atlas reveal" setting shows the full static registry, never engine truth (thresholds, hidden deposits) |
| OD-16 | Initial knowledge at 10,000 BCE | 51 nodes: 34 universal and 17 regional, as listed |
| OD-17 | FTL stage count and names | Six fictional stages as listed, inside the X4 Grand Project |
| OD-18 | Authoring order to the 1,200-node floor | Deepen the twelve slices first, then fill thin subtrees |

## 25. Unavailable documents

- The brochure is still unavailable, so its pending text stays pending.
- The original draft `state_ownership.yaml` cannot be recovered from any artifact, doc tab or the shared conversation. It has been rebuilt from the whole corpus as `registries/state_ownership.yaml` (see the Owner-System Register tab).
- No external historical datasets were consulted. The calibration ranges are design targets, not sourced figures.
