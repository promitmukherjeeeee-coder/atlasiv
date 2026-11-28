# Owner-System Register (rebuilt 27 Nov 2026)

The register now has 29 owner systems, and every one of the 489 mechanics has exactly one primary owner or a declared non-state class. 70 assignments come from explicit owner statements in the Mechanics tab, and 419 follow the series rules. This tab is the prose view; the machine-readable file is `registries/state_ownership.yaml` (schema atlasiv.state_ownership/0.2.0). The validator checks every owner tag in the TIDR against it.

## How it was rebuilt

- Draft 0.1.0 of this file (28 owner systems, ADR-038) lived in an earlier workspace and is not recoverable from any artifact, doc tab or share link available here.
- 26 of its 28 names survive in the corpus (doc tabs and the Interface Architecture chart); OS-CAMPAIGN and OS-RECORD were approved on 27 Nov 2026 (OD-1).
- One state family, the geosphere, has no surviving owner: OS-TERRAIN is reconstructed for it. No other unowned state family exists, so the second unrecovered draft name has no remaining scope.
- Total: 29 owner systems. ADR-038 and the Ledger count of 30 are amended to 29 (proposed ADR-084).

The single-writer rules (ADR-038) are unchanged:

- Every authoritative variable has exactly one owner system.
- Other systems change it only through declared events, orders or ledger transactions.
- Knowledge (OS-KNOW), actor belief (OS-INFO) and capability (OS-PROD) are separate owners.
- OS-UI, OS-OBS and OS-CAMPAIGN write no world variable.

## Owner systems

| ID | Name | Layer | Status | Owns | Primary mechanics |
| --- | --- | --- | --- | --- | --- |
| OS-TIME | Time, clock and orders | L0 | attested | integer clock and calendar; turn and phase state; event queue (time-to-event schedule); standing and pending orders, order revalidation queue; interruption and tempo state; RNG counter keys (ADR-006) | 14 |
| OS-TERRAIN | Geosphere and terrain | L1 | reconstructed | height field and bathymetry; tectonic plates and stress; soil profiles and erosion state; sea level and land ice; mineral deposits and their true extent (W11); geological site properties (seismicity, foundation class) | 5 |
| OS-CLIMATE | Climate and atmosphere | L1 | attested | hierarchical climate state (W29); weather fields and seasons; greenhouse forcing and feedback; space weather; insolation and wind classes per cell | 4 |
| OS-HYDRO | Hydrology and water | L1 | attested | catchment water graph and river flows; groundwater and aquifers; water allocations and abstractions; transboundary water; water quality; hydro head per site | 5 |
| OS-HAZARD | Natural and technological hazards | L1 | attested | hazard events (disasters, accidents, black swans); hazard, exposure and vulnerability fields; technology accident events (K14) | 4 |
| OS-ECOLOGY | Living biological order | L1 | attested | biological hierarchy and populations (W33); heritable traits and generations (W34); domestic and wild populations, including viable seed (ADR-069); ecological networks, thresholds and memory; biomes, vegetation and fire; pathogen lineages (W38); pollution in ecosystems and ecosystem services; genetic repositories and viability (R35) | 19 |
| OS-POP | Population | L2 | attested | population groups, cohorts and households; demography (births, deaths, ageing); migration decisions; health and disease compartments (P27); education attainment and occupation, competence holders and levels (K26, K49); human ancestry layer (P39); linguistic competence of populations | 17 |
| OS-SETTLE | Settlements and built environment | L2 | attested | settlement identity and lifecycle; nested geography below the province; districts, buildings and land development; urban land consumption and planning; public services provision state; civil protection and waste services; development proposals | 18 |
| OS-PROD | Production and capability | L2 | attested | installed equipment and facilities, with capability states (R37); stocks of materials, parts and products with quality bands (R36); recipes in operation and the capacity chain (24.5); operational capability and deployment states (K50, K51); capital formation and depreciation; energy generation assets; service capacity of production-side services (R38); military industry production | 32 |
| OS-TRANSPORT | Networks and flows | L2 | attested | transport networks (roads, rail, canals, sea lanes, air) and their condition; logistics flows and stockpile movements; electricity transmission and distribution networks, grid state and cascades; telecommunication and data carriage networks; network service reservations (transport, grid, telecom) | 7 |
| OS-MARKET | Markets and prices | L2 | attested | markets, prices and clearing; trade nodes and routes economics; money supply and exchange regimes; inflation baskets and aggregates; labour markets and informal economy accounts; supply-chain contracts in force; vendor service and spares markets | 24 |
| OS-LEDGER | Ledger of holdings, rights and balances | L2 | attested | balance sheets of every actor (banks, firms, states, households); debts and credit lifecycle; property, contracts and rights relations (I19); office powers and holdings as relations (ADR-064); conservation ledgers (R26); ownership versus control | 14 |
| OS-KNOW | Knowledge | L3 | attested | knowledge artifacts, claims, editions and copies (K40 to K43); knowledge lifecycle states per actor (K44); discovery hazard records and thresholds (K74, ADR-079); theories, synthesis and peer review state; historiography layers and historical works (X16 to X24); site knowledge and interpretations (K66, K68) | 54 |
| OS-INFO | Actor information and belief | L3 | attested | what each actor observes and believes; intelligence estimates and contact knowledge; census and population knowledge; credibility and information properties; exploration knowledge of the map; information access modes | 10 |
| OS-CULTURE | Culture, language and religion | L3 | attested | cultural identities and traits; religions and their bodies of belief; languages, varieties, profiles and drift; writing systems and scripts; literary traditions and canons; ideologies and philosophies; media and entertainment content economy | 17 |
| OS-POLITY | Polities, government and law | L4 | attested | government forms, legitimacy and authority requirements; constitutional order and legal layers (L1 to L10); factions, approval and unrest; taxation, budgets and public finance decisions; policy (trade, borders, dual-use, language); administrative reach and capacity; office records of polities (ADR-064) | 44 |
| OS-INST | Institutions | L4 | attested | institution entities, charters and lifecycles (I1 to I18); research institutions, portfolios and competence (K22 to K39); companies and corporate governance; education, health and civil-society institutions; heritage institutions and collections (I21, I22); standards bodies and adopted standards (R39); office records of institutions (ADR-064) | 46 |
| OS-DIPLO | Diplomacy and international order | L4 | attested | opinion, trust and reputation between actors; treaties and their lifecycle; imperial and subject structures; international bodies and governance; covert operations state; territorial claims; aid and development programmes | 22 |
| OS-MIL | Military | L4 | attested | forces, hierarchy, morale and readiness; campaigns, operations, sieges and occupation; military personnel and equipment lifecycle; doctrine and military learning; deterrence and escalation state | 36 |
| OS-ENTITY | Civilisation entities | L4 | attested | entity model, forms and subject status; fission, fusion and collapse state; entity traits and inheritance; civilisation lineage network nodes | 7 |
| OS-CHAR | Characters and families | L4 | attested | characters, leaders and their attributes; families and dynasties; acting capacity, workload and staff | 2 |
| OS-PROJ | Projects | L4 | attested | national, joint and special projects; Grand Projects including FTL (X4); survey and excavation projects (K67); space programmes (SP1 to SP5) | 11 |
| OS-IDENT | Identity and geometry | L0 | attested | permanent identities of every object; geometry identities (borders, parcels, districts); universal lineage index (A23) | 2 |
| OS-EVENT | Event history | L5 | attested | history log and chronicle; event identity and causal attribution; story-engine selections | 4 |
| OS-OBS | Observation, scoring and analysis | L5 | attested | scores and assessments; statistics and forecasts; counterfactual and replay views; player career record | 9 |
| OS-RECORD | Surviving material record | L1 | approved | material record and site formation (W30); stratigraphic context graph (W31); taphonomy and preservation (W32); physical changes from excavation | 4 |
| OS-CAMPAIGN | Campaign controller | L5 | approved | campaign configuration and manifest; progress, objectives and assessments; branching and continuation records; authoring transactions and rule-parameter overrides | 11 |
| OS-AI | AI controllers | L5 | attested | AI objectives, horizons and plans; AI personalities; delegation mandates; controller assignment of actors | 8 |
| OS-UI | Interface state | L5 | attested | navigation, selection, layers and views; UI context and preferences | 27 |

Three non-state classes hold the rest:

- **ENGINE**: engine property, no owned variables; 9 mechanics.
- **STATIC**: static content or registry, no live state; 3 mechanics.
- **DERIVED**: derived view computed from owners; 0 mechanics.

## Explicit statements that differ from the series rules

In each of these cases the explicit statement in the Mechanics tab stands. Pass 2b reviews each one.

| Mechanic | Series rule | Explicit owner | Statement |
| --- | --- | --- | --- |
| P32 | OS-SETTLE | OS-POLITY | OS-POLITY, geometry identities in OS-IDENT |
| P38 | OS-SETTLE | OS-POLITY | OS-POLITY, geometry identities in OS-IDENT |
| R33 | OS-PROD | OS-SETTLE | OS-SETTLE |
| I20 | OS-SETTLE | OS-POLITY | OS-POLITY for allocation decisions, contracts in OS-DIPLO and OS-MARKET as today |
| S38 | OS-CHAR | OS-UI | OS-UI (context, non-authoritative) and OS-AI (reservations) |
| S40 | OS-CHAR | OS-POLITY | OS-POLITY or OS-INST |
| K67 | OS-PROJ | OS-PROD | OS-PROD (project), OS-RECORD (physical changes) |
| I22 | OS-INST | OS-LEDGER | OS-LEDGER, OS-POLITY |
| R34 | OS-ECOLOGY | OS-PROD | OS-PROD (project), OS-ECOLOGY (stock) |
| K71 | OS-CULTURE | OS-KNOW | OS-KNOW, OS-INST |
| K73 | OS-CULTURE | OS-KNOW | OS-KNOW, OS-CULTURE |
| S41 | OS-CULTURE | OS-POLITY | OS-POLITY (law), OS-POP (transmission) |
| K75 | DERIVED | OS-KNOW | derived view (OS-KNOW read) |
| K76 | DERIVED | OS-PROD | derived view (OS-PROD, OS-KNOW read) |

## Status

The 419 derived assignments are proposed and need Pass 2b review, together with owned-variable entries at variable level. The decision is ADR-084 (proposed). The full per-mechanic index is in the sub-tab "Mechanic owner index (generated)".
