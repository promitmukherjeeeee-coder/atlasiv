<!-- text export of the ATLASIV master design document (27 Nov 2026 dump). Amendments of 28 and 30 Nov 2026 are in design/registry/docs and design/cartography/docs; the design doc remains the editing source -->

REV 32 COMPLETE True
[mmhfaw76gfd.0] # Integration Ledger: Campaigns, Agency and Vertical Orders
2026-11-27 · @Promit
This tab records the 27 Nov 2026 integration of the Unified Master Design Integration Directive (Parts A to E, V1 to V29) into the ATLASIV corpus. Requirements the owner approved are marked owner-directed. On 27 Nov 2026 the owner also approved decisions OD-1 to OD-14 (section 5) by adopting every recommended default. Every equation, threshold and parameter stays proposed until engineering review and calibration.
## 1. Manifest (integration version 2026-11-27.1)
Stage 1 of the integration is complete: every primary feature family is designed and written into the master corpus. The owner approved OD-1 to OD-14 on 27 Nov 2026 by adopting every recommended default. What remains is the artefacts that only later passes can produce.
[TABLE .27133]
| Tab or artefact | Revision after | What changed | Status |
| Final Master Vision | rev 129 | Intro, scope, section 5 start, 4.4, 4.5, 6 (two items), 9.6, 9.7, 9.11 (proposed placements), 9.18, 9.19 and 10 amended at source; new 9.21 to 9.26 | Done |
| Mechanics Brainstorm | rev 72 | W13, W16, W17, R2, P13, N5, T7, X4, X6, X7, X9, X22, K52 and A14 amended; new section U with 51 entries (total 480) | Done |
| Deep Dives | rev 28 | 2.12 amended; new 14 (nationalised university trace, 11-institution proof), 15 (campaigns), 16 (archaeology), 17 (biology), 18 (linguistics), 19 (lineage query, integrated cases) | Done |
| Computational Doctrine | rev 51 | New section 23: ownership and template coverage, campaign and scenario architecture, editor coverage matrix, authority pipeline, archaeology, biology and linguistics models, lineage index, cross-domain contracts, scaling, 117 tests, benchmarks, counts | Done |
| Architectural Decision Registry | rev 21 | ADR-057 to ADR-076 added; ADR-030, ADR-032, ADR-047 and ADR-053 annotated | Done |
| Roadmap and Toolset | rev 45 | Pass placement table and Gate 0 note | Done |
| Pass 1 Spec | rev 142 | Clarification 19 added and confirmed 27 Nov 2026 (OD-4); no earlier confirmed rule changed | Done |
| Interface Architecture chart | v3.6 (artifact version 1795789665-530d) | Owner-approved showcase views, GS-01 sub-views and mechanic links | Done |
| Turns and Time spec | unchanged | Superseded in content by Vision 4.1; no change needed | — |
| Repository registries (YAML), documents B, C, D, command and event schemas, brochure | not available | Exact pending amendments in section 6 and section 9 | Pending |
Remaining work, in order: update the four YAML registries and the brochure from sections 6 and 9; each later pass writes the full 21-field specification of its section U entries from Doctrine 23, runs the tests in 23.10 and records benchmark results before any parameter is fixed.
## 2. Source audit
Every working tab was read in full at these revisions: Final Master Vision rev 115, Mechanics Brainstorm rev 56 (429 mechanics), Deep Dives rev 25, Computational Doctrine rev 46, Architectural Decision Registry rev 16 (ADR-001 to ADR-056), Roadmap and Toolset rev 43, Pass 1 Spec rev 140. Also read: the Turns and Time specification (superseded in content by Vision 4.1, kept as history) and the ATLASIV Interface Architecture chart v3.5, whose embedded JSON is interface_registry.yaml 0.2.0. The directive names files For CG 1(1).md, For cg2(1).md and For CG3(1).md; they were resolved by content to the Vision, Mechanics and Deep Dives tabs.
Authority order applied. Owner-confirmed decisions with the latest date win; this directive (27 Nov 2026) supersedes earlier text only where it says so; the Doctrine governs engineering but never alters gameplay; the brochure, if one exists, is never an engineering source.
[TABLE .1344]
| Directive part | Already supported | Gap closed by this integration | Main touchpoints |
| A Campaign framework | Manifest (ADR-039), event queue and Advance Until (T4, T10), replay and counterfactual branches (X11, X12), score lineage (X6), wonders (X29), game creation (X7, GS-01) | Campaign controller separate from world; lifecycle states; date, event and compound starts and ends; condition language; objectives and outcomes; baselines; branching and continuation | Vision 3, 4.4, 4.5, new 9.21; X7, X30 to X35; ADR-057 to ADR-059 |
| B Scenario Creator and Debug Laboratory | Access modes incl. omniscient developer mode (A14), content tables (A6), migrations (A10), invariants (A11) | Three authoring levels; two mutation paths; reflection-backed coverage of every owner; rule parameter registry; scenario package; editor coverage matrix | 9.21; A18 to A22, U15, U16; ADR-060 to ADR-062 |
| C Office-derived agency | Player anchor (N14, T7), authority requirement (S27), rights relations (I19, ADR-047), mandates and delegation (A16, M42), institutions (I1 to I20), divided polity (S34) | Offices as organisation components; authority graph; acting capacity; authority resolution and command pipeline; concurrent control; office succession; workload model | Vision 9.7, new 9.22; Deep Dives 2.12, 14; S35 to S40, U17; ADR-063 to ADR-065 |
| D1 Archaeological Record | X9, X22 (evidence-only archaeology), K40 to K57 (artifacts, independence, hypotheses, collections), R31 (projects), I19 (rights) | Physical record separate from event store; site and context graph; taphonomy; detection; irreversible excavation; deterministic materialisation; museums and restitution; lost-technique recovery | new 9.23; W30 to W32, K66 to K69, I21, I22, U18; ADR-066 to ADR-068 |
| D2 Biological Order | W12 to W17, W23, W28, P2, P27, R2, R17, K16 | Biological hierarchy; heritable traits and generation operator; emergent domestication replacing fixed packages; breeding projects; networks and memory; invasion; abstract pathogen lineages; repositories; human ancestry layer | new 9.24; W33 to W38, R34, R35, P39, K70, U19; ADR-069 to ADR-071 |
| D3 Linguistic Order | P13, S3, N5 (blending), D18, K42 (translations as copies), K54, S24, S25 | Language identity separate from culture; multilingual competence by skill and domain; generative profiles and sound change; scripts; translation; policy; vitality; decipherment; canons | Vision 6 and 9.6 amended, new 9.25; P40 to P42, K71 to K73, S41, U20; ADR-072, ADR-073 |
| D4 Lineage and cross-domain | N17, X18, K60, P33, permanent IDs, event provenance (X10) | One typed lineage index over existing identities with valid time, record time and provenance; access-safe queries; cross-domain causal contracts | new 9.26; A23, U21; ADR-074 |
| D5 Engineering | Doctrine template (21 fields), sparse and incremental rules, benchmarks | Math cards, schemas, cadence, scaling budgets, tests and benchmarks for every new mechanic | Doctrine 23 |
| E Reconciliation | Count reconciliations in Doctrine 20 to 22 | This ledger, ADR-057 to ADR-076, Roadmap and Pass 1 pending amendment, registry v3.6 proposal | All tabs |
## 3. Cross-reference ledger
No stable ID was renumbered. New IDs continue each series after a full collision check against the 429 registered mechanics (highest before: T15, W29, P38, R33, K65, S34, X29, A17, U14, I20; W20 to W22 are unassigned gaps and stay unused). 51 new mechanics bring the total to 480. Owner systems: 30 (OS-CAMPAIGN and OS-RECORD owner-approved 27 Nov 2026). Test prefixes added: CP (campaign), SC (scenario and editor), OA (office authority), AR (archaeology), BI (biology), LG (language), LN (lineage), XD (cross-domain).
[TABLE .4996]
| New IDs | Family | Proposed owner | Extends or amends |
| X30 Campaign controller and lifecycle; X31 Starting sources and initialisation; X32 Conditions and triggers; X33 Objectives, outcomes and assessment; X34 Branching and continuation; X35 Autonomous prelude | Campaign framework | OS-CAMPAIGN (approved) | X4, X6, X7, X11, X12, X29, T4, T10, A10, ADR-039 |
| A18 Scenario manifest and package; A19 Authoring transactions; A20 Developer override and Debug Laboratory; A21 State reflection registry; A22 Rule parameter registry and mechanic switches | Scenario Creator | Tooling; no authoritative state of its own; edits go through each owner | A6, A10, A11, A14, ADR-037, ADR-039 |
| S35 Offices, seats and appointment; S36 Authority graph and resolution; S37 Command pipeline and order revalidation; S38 Acting capacity and concurrent control; S39 Office succession, vacancy and revocation; S40 Officeholder workload and staff throughput | Office-derived agency | Offices: the defining organisation's owner (OS-POLITY or OS-INST); powers and holdings: OS-LEDGER; resolution: query, no state | N14, T7, S27, S28, S31, S34, I1, I4, I6, I14, I19, A16, M42, L2 |
| W30 Material record and site formation; W31 Stratigraphic context graph; W32 Taphonomy and preservation; K66 Detection and site knowledge; K67 Survey and excavation projects; K68 Interpretation, dating and provenance; K69 Recovery of lost techniques; I21 Heritage institutions and collections; I22 Heritage designation, custody and restitution | Living Archaeological Record | OS-RECORD (approved) for W30 to W32; OS-KNOW; OS-INST; OS-LEDGER | X9, X22, X23, K40 to K57, K51, K52, R31, I19, P33 |
| W33 Biological hierarchy; W34 Heritable traits and generation operator; W35 Emergent domestication; W36 Ecological networks and memory; W37 Biological exchange and invasion; W38 Pathogen lineages (abstract); R34 Selective breeding and seed systems; R35 Genetic repositories; P39 Human ancestry layer; K70 Biotechnology capability ecosystem | Living Biological Order | OS-ECOLOGY (populations, traits, viable stock); OS-POP (P39, epidemic compartments); OS-PROD; OS-KNOW | W12 to W17, W23, W28, P2, P27, R2, R17, K16, K50 |
| P40 Language and variety identity and competence; P41 Linguistic profiles, drift, contact and naming; P42 Writing systems and script literacy; K71 Translation and linguistic infrastructure; K72 Decipherment; K73 Literary traditions, canons and movements; S41 Linguistic policy, transmission and vitality | Living Linguistic Order | OS-CULTURE (identities, profiles, scripts); OS-POP (competence); OS-KNOW; OS-POLITY | P13, S3, N5, D18, K42, K54, K57, S24, S25 |
| A23 Universal lineage index | Lineage | Derived index hosted by OS-IDENT; edges owned by domain owners | N9, N17, X18, K60, P33, X10 |
| U15 Campaign Setup and Scenario Studio; U16 Debug Laboratory; U17 Player Authority and Office Portfolio; U18 Archaeological Atlas; U19 Atlas of Life; U20 Atlas of Languages and Scripts; U21 Atlas of Origins | Interface | OS-UI (owns nothing authoritative) | GS-01 to GS-05, U3, U11 |
Amended at source (wording, not ID): W17 (fixed regional packages become reconstructed initial opportunities), P13 (now an umbrella pointing to P40 to P42), R2 (food by emergent lineages, not fixed package), N5 (cultural blending no longer implies language merger), X7 (game creation becomes campaign creation), X9 and X22 (archaeology reads the physical record), K52 (collections include archaeological holdings), T7 (country switching versus acting capacity). Vision 4.4, 4.5, 6, 9.6, 9.7, 9.11, 9.19 and 10; Deep Dives 2.12.
ADRs added: ADR-057 to ADR-076; ADR-057, ADR-062, ADR-066, ADR-075 and ADR-076 owner-approved 27 Nov 2026, the rest proposed engineering decisions. Interface (owner-approved 27 Nov 2026, registry 0.3.0-draft): WS-C4/V1, WS-H2/V2, WS-H1/V1, WS-F1/V1, WS-A3/V1, and GS-01/V1 to GS-01/V4; no new level, workspace, dossier type or HUD menu item.
## 4. Conflict register
[TABLE .8799]
| # | Conflict found | Where | Reconciliation | Status |
| C1 | The game is described as one run from 10,000 BCE to FTL; this directive makes that the default, not the only format | Vision intro and 4.4, X7, Roadmap Gate 0 option C | Grand Campaign kept as the unchanged default; other campaigns configured through X30 to X35. Gate 0 option C (bookmarks) becomes one starting source of X31 | Amended at source |
| C2 | X29 era 4 runs "1500 CE to campaign end"; a custom campaign can end in 1700 or continue | X29, ADR-053, Vision 9.18 | Wonder designation is a world-era fact recorded once per world lineage. The Modern-era designation runs at the world terminal event (FTL demonstration, the 10,000-turn horizon or explicit world retirement), never at a custom campaign's end; a campaign that ends earlier shows provisional standings only (ADR-076) | Owner-approved 27 Nov (OD-2) |
| C3 | Player control written as country-only action | Vision 9.7, Deep Dives 2.12, N14 | The anchor is unchanged; the controlled character also exercises the actionable powers of every office and right it actually holds (S35 to S39) | Amended at source |
| C4 | Debug wording covers read modes only; the directive adds debug writes | A14, ADR-030 | Read modes unchanged and hash-neutral. Writes go through a separate developer-override path (A20) that is logged, reproducible and quarantined until validated | Resolved (ADR-060) |
| C5 | W17 fixes regional domestication packages; Vision 10 asks whether more cradles should emerge | W17, R2, Vision 10 item 4 | Reconstructed packages become initial opportunities; domestication emerges (W35). The six cradles stay as initial conditions, and further cradles can emerge organically | Amended; owner-approved 27 Nov (OD-13) |
| C6 | Cultural blending text implies languages blend with culture | Vision 6 Trait inheritance, N5 | Culture, language, script and ancestry are separate; blending never creates or merges a language by itself (P40, P41) | Amended at source |
| C7 | No-modding commitment versus scenario packages and rule parameters | ADR-032, Vision 3 and 8 | Packages are first-party, data-only, checksummed, validated and never execute code; parameters come only from the first-party registry with typed ranges. This is authoring inside the game, not a mod API. No open-source or extension policy change is made | Consistent; owner-approved 27 Nov (OD-10) |
| C8 | "Anything after FTL is out of scope" versus optional post-campaign continuation | Vision 4.4 | Grand Campaign still ends at FTL. Post-FTL Earth-only continuation is not offered (owner decision, OD-3); no interstellar play in any case | Owner decision 27 Nov: not offered (OD-3) |
| C9 | Turns count from 1 at the epoch and never reset; an authored 1500 CE world has no stepped history | Pass 1 clarification (27 Nov) | Turn numbers count per world lineage. An authored start declares its initial turn number in the manifest (default 1); branches inherit the counter | Confirmed 27 Nov (OD-4) |
| C10 | The 10,000-turn cap could be read per campaign | Vision 4.1, 4.4 | The cap is the world lineage's supported horizon; a campaign's own duration limit is separate and may be shorter | Proposed |
| C11 | Authored worlds could contain great works with no simulated history | X29, R32 | Eligible only as assets in the initial state with scenario-assumption provenance and a completion date inside the window; reports label them | Proposed |
| C12 | W13 says extinct species never return; biotechnology could build substitutes | W13, K16 | A substitute is a new, labelled lineage with descent edges to the evidence it used, never the original population | Resolved |
| C13 | The registry has no ID family for out-of-campaign screens (main menu, editor) | Vision 9.11, registry 0.2.0 | Proposed GS-01/V1 to V4 sub-views under World Creation (ADR-075); the title-screen menu is outside LV1 to LV4 and the HUD | Owner-approved 27 Nov (OD-7) |
| C14 | The directive names engineering artefacts that do not exist yet (interaction matrix, data schema, command and event schemas) | Doctrine 12 documents B and D | Exact pending entries written in Doctrine 23 for the passes that produce them | Pending |
## 5. Owner decisions
Confirmed by the owner in this directive and not reopened: the Universal Campaign Framework, the Campaign and Scenario Creator, Office-Derived Agency and Concurrent Institutional Control, the Living Archaeological Record, the Living Biological Order, the Living Linguistic Order and the Universal Lineage Architecture.
Owner decisions, all approved 27 Nov 2026 (the owner adopted every recommended default):
[TABLE .32442]
| ID | Decision (approved 27 Nov 2026) | Where it applies |
| OD-1 | Two new owner systems: OS-CAMPAIGN (campaign configuration, progress and results) and OS-RECORD (surviving material record) | ADR-057, ADR-066; 30 owner systems |
| OD-2 | Modern-era wonders are designated at the world terminal event, not at a custom campaign's end | ADR-076, ADR-053, X29 |
| OD-3 | Post-FTL Earth-only continuation is not offered; interstellar play never | Vision 4.4, 9.21 |
| OD-4 | Turn counter per world lineage, with a declared initial turn for authored starts | Pass 1 clarification 19 (confirmed) |
| OD-5 | A custom end date inside a long phase resolves the whole phase; event conditions use exact timestamps, stock conditions the phase-end snapshot; the effective date is disclosed | X32, Doctrine 23.2 |
| OD-6 | Same-boundary precedence: earlier exact timestamp, then integrity failure, failure, success, timeout; authors can reorder | X32, X33 |
| OD-7 | Interface placements WS-C4/V1, WS-H2/V2, WS-H1/V1, WS-F1/V1, WS-A3/V1 and the GS-01/Vn sub-view convention | ADR-075, chart v3.6 |
| OD-8 | Officeholder workload only as staff throughput and execution delay, never an action-point limit | S40 |
| OD-9 | Debriefs reveal hidden triggers only on completion; deferred by default when the same world continues | X32, X33 |
| OD-10 | Scenarios shared by local import and export only, described as campaigns, not mods | ADR-062, ADR-032 |
| OD-11 | Human ancestry is an aggregate research and demographic layer with no gameplay modifiers and no rankings | P39 |
| OD-12 | Language versus dialect is a derived classification from intelligibility, standardisation and recognition; thresholds are calibration | P41 |
| OD-13 | Further agricultural cradles can emerge organically (Vision 10 item 4 resolved) | W35, W17 |
| OD-14 | Living Material Order and Living Cognitive and Educational Order stay proposed beyond the enabling features in section 7 | Ledger 7 |
Decisions taken without owner guidance (delegated authority, all proposed and recorded in ADR-057 to ADR-076): the 14-state campaign lifecycle; separate campaign and world hashes; the typed condition language with four truth bases; two mutation paths with quarantine branches; reflection-backed editor coverage; the scenario package format; acting capacity as a command context; offices as organisation components with powers in OS-LEDGER; three-snapshot authority resolution; the sparse context graph and deterministic materialisation; reduced-order quantitative genetics; the biological safety envelope; Fréchet-bounded language competence; generative linguistic profiles; the temporally monotonic lineage index; every equation and parameter in Doctrine 23.
## 6. Unavailable sources and pending amendments
None of these was supplied or exists yet, so none was edited. Each gets an exact pending amendment instead.
[TABLE .16210]
| Source | Status | Pending amendment |
| ATLASIV product brochure and FAQ | Not supplied | Wording in section 9, to apply after review |
| state_ownership.yaml (28 owner systems) | Draft 0.1.0 referenced, file not in this workspace; only 26 owner names appear in the corpus | Add OS-CAMPAIGN and OS-RECORD (approved, OD-1); add owned-variable entries listed in Doctrine 23.1 |
| mechanic_registry.yaml | Draft referenced, not available | Add the 51 entries in Mechanics section U with owner, layer and links; update count 429 to 480 |
| system_dependency_map.yaml | Draft referenced, not available | Add the edges in Doctrine 23.8 with their timing class |
| interface_registry.yaml | Available only as the JSON inside chart v3.5 (0.2.0) | Owner-approved 0.3.0-draft entries published in chart v3.6 |
| Engineering document B (World State and Data Schema) | Produced by Pass 2, not yet written | Schema proposals in Doctrine 23.2 to 23.7 |
| Engineering document C (Model and Algorithm Registry) | Seeded by Pass 1 only | Candidate models in Doctrine 23 enter as proposed entries when their pass begins |
| Engineering document D (interaction matrix, scheduling) | Pass 2b and Pass 8 | Cross-domain contracts and cadences in Doctrine 23.8 |
| Command and event schemas | Not written | Command envelope, authority fields and new event types in Doctrine 23.3 and 23.8 |
| Master Map Showcase Production Directive, B04 directive | Flagged unavailable on 26 Nov | No change needed for this integration |
| Earlier ChatGPT brainstorming passes I and II | Not supplied; the directive says it is self-contained | Designed from the directive text alone; no claim about their contents |
## 7. Companion investigations (proposed scope)
Both stay proposed. Only the enabling features marked Required are integrated now, because the three primary orders cannot work without them.
### 7.1 Living Material Order
Already present: deposits and mineral families (W11), refined layer and grades G1 to G4 with purity (Deep Dives 1.1 to 1.3), recipes with quality limits (R27), materials and industrial base (R20, R21), capital condition and wear (R28), capability states (K50).
[TABLE .18338]
| Feature | Status | Reason |
| Material class identity on every stock and archaeological object (stone, ceramic, metal by family, organic, textile, paper, wood, glass, digital medium) | Required | Taphonomy (W32) and materials analysis (K68) need it; reuses R-series material identities |
| Durability and corrosion susceptibility per material class, as coefficients read by W32 | Required | Preservation rates; no second resource ledger |
| Purity or quality class carried on refined stocks (existing grade purity, made explicit as a small ordinal class) | Required | Hydraulic-cement and metallurgy recovery examples; benign bioprocess inputs |
| Measurement and instrument capability as a K50 capability (dating, assay, remote sensing) | Required | Detection (K66) and dating precision (K68) |
| Deposit grade, recoverable versus total stock, depth and accessibility as separate quantities | Proposed | Deepens W11 extraction; not needed by the three orders |
| Continuous property vectors (strength, conductivity, thermal limit) instead of classes | Proposed | Compare against classes in Pass 7d; classes are the default |
| Fatigue, tolerances and precision-manufacturing yield | Proposed | Deepens G2 to G4 production and FTL prerequisites |
| Recycling byproducts beyond existing co-products | Proposed | Extends R9 and R26 |
Worked bottleneck (illustrative): a state knows semiconductor theory (K44 understood) and owns wafer machinery, but its polysilicon is a lower purity class than the recipe tolerance. Output is zero, not reduced, because the recipe's quality limit is a hard feasibility condition (R27). Imports at sanctioned prices, a purification plant (R31 project), or a different recipe with lower yield are the routes, each with a cost. Nothing changes until real stock of the right class exists.
### 7.2 Living Cognitive and Educational Order
Already present: health and education (P11), class and occupation (P12), skilled labour pipeline (K12), education systems (S11), competence and maturity (K26), labour mobility (K30), forms of knowledge incl. tacit (K49), absorption (K48), competence transfer (I15).
[TABLE .20431]
| Feature | Status | Reason |
| Specialist occupation classes for archaeologists, conservators, translators, interpreters, breeders and agronomists, epidemiologists and linguists inside the existing P12 occupation distribution | Required | Every vertical project draws real specialists; no second skill owner |
| Language skill by modality (listen, speak, read, write, specialist terminology) as a conditional distribution on cohorts | Required | P40; competence owner stays OS-POP |
| Qualification separate from competence, as two quantities on occupation records | Required | A licensed translator can still be poor; K67 permits may require qualifications |
| Apprenticeship and mentorship as the tacit-transfer channel already in K49 and K30 | Required (reuse) | Expertise rebuilding case below |
| Curricula, examinations, accreditation and professional licensing as institutional records | Proposed | Deepens S11 and I-series |
| Adult education and retraining flows | Proposed | Deepens K15 and labour markets |
Worked case (illustrative): conservation manuals survive in a national library after a civil war, but the last trained conservators emigrated. The library holds the knowledge artifact (K52), yet the conservation capability for waterlogged wood is "known but no longer reproducible" (K50). Rebuilding needs trainees, a mentor (a returning emigrant or a foreign partner under a K59 agreement), a laboratory and years of practice. Reading the manuals raises absorption (K48) but does not create the tacit skill.
## 8. Wider vertical portfolio (audit only)
None of these is authorised scope. Each would deepen an existing domain; none adds an engine. Burden: L = sparse records or extra fields, M = new state on existing owners with new cadence, H = new coupled loops or large stores.
[TABLE .22201]
| Candidate | Existing support | Gap | Needed now by primary orders | Owner | Burden | Recommendation |
| Soils and agronomy | W4, R17, Vision 9.5 yield | Nutrients, organic matter, microbial guilds, rotation, agroforestry | Soil chemistry class read by W32 preservation | OS-ECOLOGY, OS-HYDRO | M | Investigate in Pass 7d with W34 phenotype |
| Oceanic systems | W5, W15, R18, D13 | Marine guilds, reefs, coastal processes, maritime rights | Submerged-site preservation coefficients (W32) | OS-ECOLOGY, OS-HYDRO | M | Investigate with D13 and M5 |
| Medical science | P19, K16, chain "Medicine and biotech" | Specialist services, trials, regulation | Abstract treatment effectiveness in W38 only | OS-INST, OS-KNOW | M | Pair with K70 in Pass 7a |
| Artistic and architectural traditions | S25, R32, X29 | Styles, patronage, technique lineages | Style lineage edges in A23 (types reserved) | OS-CULTURE | L | Add edge types when S25 is specified |
| Measurement and standards | R23, ADR-014 units | Units, calendars, certification, interoperability | Instrument capability for dating (7.1) | OS-KNOW, OS-INST | L | Fold into R23 spec |
| Logistics evolution | R7, R24, P17, M2 | Intermodal standards, routing rights | None | OS-TRANSPORT | M | Pass 7b and 7c |
| Property and inheritance | I19, E17, Deep Dives 2.5 | Trusts, endowments, liens, commons | Endowments for museums and universities (I21) use existing I19 and ledgers | OS-LEDGER | M | Specify trusts and endowments in Pass 5 |
| Corporate evolution | E8, I3, I11 | Divisions, voting classes, insolvency | Board voting and share classes for S36 resolution | OS-INST, OS-LEDGER | M | Board voting is required now (S36); the rest in Pass 7b |
| Legal scholarship | L4, L5, S14 | Case law, schools, arbitration | None | OS-POLITY | M | With L5 precedent maths |
| Religious scholarship | S4, K53 | Canons, councils, commentary | Canon edges reuse K73 | OS-CULTURE | L | Reuse K73 when S4 is specified |
| Mathematical knowledge | K1, K23 | Notation, methods, conceptual prerequisites | None | OS-KNOW | L | K-series spec |
| Digital civilisation | E13, E26, P18, K46, K47 | Software, data institutions, compute continuity | Digital-media preservation class (W32) | OS-KNOW, OS-PROD | H | Late-era pass |
| Instruments and metrology | K32, R23 | Calibration, limitations, maintenance | Required as a K50 capability (7.1) | OS-PROD, OS-KNOW | L | Integrated minimally now |
| Insurance and risk | E16 | Reserves, correlated hazards, reinsurance | Museum loan insurance referenced only "where supported" | OS-MARKET | M | Pass 7b |
| Professional communities | K30, K49, I16 | Accreditation, mentorship networks | Specialist classes (7.2) | OS-POP, OS-INST | L | Integrated minimally now |
## 9. Brochure and FAQ (pending wording)
No brochure was supplied, so nothing was edited. When one is, apply this wording, keep every existing image and the concept-stage notice, and add no unapproved companion features.
- Start and end. Replace "one game from 10,000 BCE to FTL" with: "The Grand Campaign runs from 10,000 BCE until humanity's first successful faster-than-light test. You can also create shorter or longer campaigns: from one date or event to another, around a crisis or objective, or as an open sandbox, and branch any saved history into new campaigns."
- Scenario Creator. "A built-in Campaign and Scenario Creator lets you set up campaigns, author worlds and, in a clearly marked developer laboratory, inspect and change every simulated system. Scenarios are shared as files, not mods."
- Who you play. "You play the leading character of your chosen country. When that character also holds other offices (chancellor of a university, governor of a bank, head of a guild), you can act through those offices directly, within the powers they actually carry. You do not play every company or university."
- Archaeology. "Everything people do leaves physical traces. What survives depends on materials and conditions, and later societies can survey, excavate, date and argue about it. Excavation is irreversible, and finds never come from nothing."
- Life. "Wild and domesticated plants and animals are populations whose traits change over generations. Domestication, breeding, invasions, conservation and abstract public health emerge from ecology and institutions, not fixed packages."
- Language. "Languages and scripts evolve on their own histories, separate from culture and politics. People can be multilingual; translation, schooling, language law and decipherment all take real people and time."
- Continuity. "Cities, institutions, languages, crops and texts keep traceable lineages, and what historians believe stays separate from what happened."
- Status line. "Concept stage: these describe intended design, not working features."
## 10. Completeness audit
Checked section by section against the directive. "Designed" means specified at design level with proposed formulations; nothing is implemented or tested, and no file or code was produced beyond these documents and the chart.
[TABLE .29349]
| Directive section | Where answered | Status |
| Execution rule, single audit, dependency order | Ledger 2 and 3; Roadmap table | Done |
| 1 Read all, resolve by content, no invented IDs | Ledger 2, 3, 6 | Done |
| 2 Binding decisions 1 to 6 | Vision 9.21 to 9.26 | Done |
| 3 Axioms preserved | Vision 9.21 Integrity; Doctrine 23.2, 23.9 | Done |
| 4 Campaign versus world lifecycle | Vision 9.21; X30; Doctrine 23.2; ADR-057, ADR-058 | Designed |
| 5 Starting worlds | Vision 9.21; X31, X35; Doctrine 23.2 | Designed |
| 6 Conditions and triggers | X32; Doctrine 23.2; Deep Dives 15.1; ADR-059 | Designed |
| 7 Objectives, scoring, continuation | X33, X34; Vision 4.5; ADR-076 | Designed; OD-2 and OD-3 decided |
| 8 Three authoring levels | Vision 9.21; A18 to A22, U15, U16 | Designed |
| 9 Domain coverage matrix | Doctrine 23.2 coverage matrix | Done at design level; generated from A21 later |
| 10 Editing semantics and integrity | Vision 9.21; A19, A20; ADR-060 to ADR-062 | Designed |
| 11 Generalised control with anchor | Vision 9.7, 9.22; S35, S36 | Designed |
| 12 Nationalised university, 11 institution types | Deep Dives 14.1, 14.2 | Done |
| 13 Authority resolution and pipeline | S36, S37; Doctrine 23.3; ADR-065 | Designed |
| 14 Concurrency and delegation | S38; Doctrine 23.3 | Designed |
| 15 Accounting, knowledge, legal boundaries | Vision 9.22; OA tests | Designed |
| V1 to V6 Archaeology | Vision 9.23; W30 to W32, K66 to K69, I21, I22; Doctrine 23.4; Deep Dives 16 | Designed |
| V7 to V14 Biology | Vision 9.24; W33 to W38, R34, R35, P39, K70; Doctrine 23.5; Deep Dives 17 | Designed |
| V15 to V20 Linguistics | Vision 9.25; P40 to P42, K71 to K73, S41; Doctrine 23.6; Deep Dives 18 | Designed |
| V21 Lineage | Vision 9.26; A23; Doctrine 23.7; Deep Dives 19.1 | Designed |
| V22 Cross-domain contracts and institutions | Doctrine 23.8; Vision 9.26 | Designed |
| V23 Creator integration of vertical domains | Vision 9.26; Doctrine 23.2 matrix; Deep Dives 15.3 | Designed |
| V24 Companion investigations | Ledger 7 | Done; scope stays proposed |
| V25 Wider portfolio | Ledger 8 | Done (audit only) |
| V26 Maths and performance | Doctrine 23.1 to 23.9 | Designed; no measured numbers |
| V27 Interfaces | Vision 9.11; U17 to U21; chart v3.6 | Placements owner-approved (OD-7); screen production specifications not yet written |
| V28 Tests and benchmarks | Doctrine 23.10, 23.11 | Specified; none run |
| V29 and 20 Deliverables | This ledger; all tabs | Done except unavailable artefacts (section 6) |
| 16 Touchpoints | Ledger 3 amended list; Conflict register | Done |
| 17 Interface architecture incl. main menu | Vision 9.11, 9.21; ADR-075 | Proposed |
| 18 Data and maths | Doctrine 23 | Designed |
| 19 Tests | Doctrine 23.10 | Specified |
Known limits of this stage. Per-screen production specifications for the five proposed showcase views and the four GS-01 sub-views (layout, states, filters, accessibility) are summarised in U15 to U21 but not yet written as full screen specifications; they belong to Pass 10 or can be written next on request. Data-model diagrams are given as tables and schema sketches rather than drawn diagrams. Exact YAML for the registries waits for the files themselves.

## Owner decisions, 30 Nov 2026

| Item | Decision | Status |
|---|---|---|
| OD-15 | Technology tree visibility: immersive by default, with an optional per-campaign Atlas reveal (static content only) | Owner-approved 30 Nov |
| OD-16 | Starting knowledge at 10,000 BCE: 51 technologies (34 universal, 17 regional) | Owner-approved 30 Nov |
| OD-17 | FTL stages and ending: the owner will author these personally. The six-stage draft is a placeholder only | Open, owner-authored, needed by Pass 7e |
| OD-19 | P8 adjacency is a local development-suitability score; physical deliveries are counted separately and never double-counted under R33 | Owner-approved 30 Nov |
| OD-20 | Six placement classes: PC-URB, PC-LOC, PC-REG, PC-REM, PC-NET, PC-MOB | Owner-approved 30 Nov |
| OD-21 | ADR-085 (Phase 0 specifications binding), ADR-086 (compact TSV recipe format), ADR-087 (toolset) | Owner-approved 30 Nov |
| OD-22 | Keep the ADR-050 12:7 canvas (43,200 x 25,200) with ALPMP, re-derived for 12:7 in Pass 2. Maximum zoom is the Z11 Web Mercator equivalent | Owner-decided 30 Nov |
| OD-23 | ADR-088 and ADR-089 | Owner-approved 30 Nov |
| OD-24 | ADR-053 wonder score. Technical ambition and renown follow the owner's definitions, with formulas proposed. Weights, delegated by the owner to Claude: grandeur 25, renown 25, uniqueness 20, technical ambition 15, cost 15 | Decided 30 Nov; calibration in Pass 7e |

## Owner decisions, 30 Nov 2026 (creative content)

| Item | Decision | Status |
|---|---|---|
| OD-25 | Place names are generated from in-game languages. An optional "Modern names" map overlay shows real present-day names; it is presentation only (OS-UI), sourced from G3-a GIS names, and never in the world hash | Owner-decided 30 Nov |
| OD-26 | Real cultures and religions appear only where geography and history make them plausible. Identities emerge and can hybridise; real names come only from archetype matching (S42, Creative 02) | Owner-decided 30 Nov; matching rule proposed |
| OD-27 | Written dilemmas with options, the stakeholders involved (factions, institutions, offices, enclaves, foreign actors), driving factors and forecasts. Options issue existing commands only | Owner-decided 30 Nov; card aligned with the owner's five reference screens (Creative 03 section 4.1) |
| OD-28 | Three chronicle voices: Keeper of Memory, Annalist, Historian | Owner-decided 30 Nov (2 to 3 voices); designs proposed |
| OD-29 | Optional offline language engine, grounded in recorded facts, never needed for play | Owner-decided 30 Nov; engine fixed by OD-36 |
| OD-30 | English is the only shipped language; all strings externalised | Owner-decided 30 Nov |
| OD-31 | Respect and safety policy for real traditions and people (Creative 02 section 6) | Owner-decided 30 Nov (evening); depiction of the Prophet in OD-45 |
| OD-32 | Event scale: 16 domains, 233 story types, about 900 subtypes, 102 dilemmas (target 100 to 120) | Proposed; tuned in Gate 2 |

## Owner decisions, 30 Nov 2026 (religious order, sovereignty, arcs, names)

| Item | Decision | Status |
|---|---|---|
| OD-33 | Religions are founded by people: figures the state sponsors, institutions, or independent people and communities. Real religions appear when their conditions are met; otherwise generated religions arise. Full politico-religious complexity (hierarchy, law, papal-state type sovereignty, religious orders, holy wars) is a core capability: S42 to S46, D24, ADR-090 | Owner-decided 30 Nov; specifications proposed |
| OD-34 | Holy-Roman-type composite empires, British-India-type paramountcy and religious states arise naturally from prerequisites: D25, D26, S45, ADR-091 | Owner-decided 30 Nov; specifications proposed |
| OD-35 | Story chains and progressions are causally linked arcs: X36, ADR-092, Creative 03 section 8 | Owner-decided 30 Nov; specification proposed |
| OD-36 | The language engine is llama.cpp in the Godot client through a GDExtension: ADR-093 | Owner-decided 30 Nov; extension chosen in a Pass 10 spike |
| OD-37 | British spelling throughout player-facing and design text | Owner-decided 30 Nov |
| OD-38 | A mix of generated and real characters; real personas by deed matching (S47) | Owner-decided 30 Nov; safeguards in OD-31 |
| OD-39 | Great works of matched real cultures use their real names (Creative 02 section 9) | Owner-decided 30 Nov |
| OD-40 | Dates as fixed in Pass 1: epoch 1 January 10,000 BCE on the proleptic Gregorian calendar; internal astronomical year numbering; BCE/CE display with no year zero; "A.E." is not used | Confirmed 30 Nov (Pass 1, already confirmed) |

New mechanics: S42 to S48, D24 to D26 and X36 (Mechanics, 30 Nov section); total 500. The handover gate now reads the mechanic count from `registries/state_ownership.yaml`.

## Owner decisions, 30 Nov 2026 (evening: founding, personas, composite empires)

| Item | Decision | Status |
|---|---|---|
| OD-41 | Religious founding lifecycle: a figure arises (with a portrait) and heads an independent group. If sponsored, the religion forms under the sponsor; if not, it forms as an independent pantheon after about two generations. Later endorsement leads to defender of the faith (Creative 02 section 7.1) | Owner-decided 30 Nov |
| OD-42 | Real founders, such as Jesus of Nazareth, appear only if their birthplace is held by the matching culture and faith at the real time of birth; otherwise a generated figure arises and can still found the matching religion under its real name | Owner-decided 30 Nov |
| OD-43 | 500 to 600 real personas; 570 listed with legal-review flags (Creative 02 section 8) | Owner-decided 30 Nov |
| OD-44 | Composite empires at full depth (500 to 1,000 or more members, houses, votes, elections, reform, with the papacy layered on top), achievable anywhere its prerequisites hold (Creative 02 section 7.2) | Owner-decided 30 Nov |
| OD-45 | Depiction of the Prophet Muhammad: aniconic, as a calligraphic name or a veiled figure | Owner-decided 30 Nov |
| OD-46 | Historical political structures emerge from mechanics by prerequisites rather than scripts: shogunate, bureaucratic mandate empire (Imperial China type), company and crown paramountcy with presidencies and princely states, and others (Creative 02 section 7.4). S48 territorial administration status and revenue systems added; D25 gains member obligations | Owner-directed 30 Nov; specification proposed |

## Owner decisions, 30 Nov 2026 (night: player experience and delegation)

| Item | Decision | Status |
|---|---|---|
| OD-47 | Delegation as strategy: attention budget (S49), exception thresholds (A25), delegate competence, loyalty and ambition (S50), mandate scorecards (A26), regional policy templates (S51) | Owner-directed 30 Nov; specifications proposed |
| OD-48 | Council turn summary (U23) and pacing by selection, never fabrication (X37) | Owner-directed 30 Nov; specifications proposed |
| OD-49 | Goals at every timescale (X38), spectacle (U24), rivalries and personal memory (D27); discovery confirmed as already covered (N13, D1, K51, K66 to K69, K72) | Owner-directed 30 Nov; specifications proposed |
| OD-50 | Several ways in: observer and sandbox modes (X39), scenario starts SC-01 to SC-06, challenge campaigns CH-01 to CH-08, tutorial path (Creative 03 section 16) | Owner-directed 30 Nov; content to author |

New mechanics: S49 to S51, A25, A26, D27, U23, U24 and X37 to X39; total 511.
