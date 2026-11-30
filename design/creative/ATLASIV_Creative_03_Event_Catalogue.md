# ATLASIV Creative 03: Event catalogue, dilemmas, chronicle voices, text rendering and player experience

Version 0.3.0, 30 Nov 2026 (afternoon revision: dilemma card aligned with the owner's reference screens, religious and layered-sovereignty story types, story arcs, llama.cpp language engine. Night revision: Part B, on player experience, delegation, pacing, goals, spectacle, rivals and ways in). Status: owner-directed, values proposed.

This file drives X2 (chronicle), X10 and X15 to X24 (history and narrative selection), S37 (commands) and A16 (mandates). The owners are OS-OBS for selection and text and OS-UI for presentation. Content grows in each pass as its engine events appear; the chronicle and the histories are built in Pass 8 and the interface in Pass 10.

## 1. Principles

1. **Stories are found, not written.** A *story type* is a recognised pattern over committed engine events (EV- records in Phase 0 events.yaml) and observed state. Story types create no simulation events and change no state. The 94 engine events stay the only facts.
2. **Every sentence traces to records.** Each rendered claim cites event IDs; X15 explainability checks verify the claims against those records.
3. **Dilemmas are real decisions.** A dilemma is a decision situation detected from the actor's *visible* state (OS-INFO, with no hidden-information leakage). Each option issues ordinary commands (CMD- records) through the S37 pipeline.
   - The numbers shown are X14 forecasts with ranges, not flat modifiers.
   - Effects happen only through the mechanics.
   - AI actors meet the same dilemmas and choose through A13 utilities. There are no player-only events.
4. **English only** for shipped text. All strings are externalised in the template format (section 7), so other languages can be added later.

## 2. How many event types (recommendation)

| Level | Count | Purpose |
|---|---|---|
| Domains | 16 | Filters, chronicle chapters and notification groups |
| Story types | 233 (14 per domain, plus 9 added 30 Nov for religious and layered-sovereignty order) | Mechanically distinct situations the player learns to recognise |
| Subtypes | about 900 (3 to 5 per type) | Variation by cause, scale, geography, era and culture, keyed from data |
| Text variants | 3 to 6 per subtype per voice | Freshness. Selection is deterministic from the event ID |
| Dilemma templates | 102 now; target 100 to 120 | Decisions with stakeholders, options and forecasts |

Why this scale:
- It is comparable to the authored event scale of large grand-strategy games, but here each type is systemic, so it recurs with different causes and actors instead of firing once.
- More types than this blur what the player can learn. Fewer make long campaigns repetitive.
- The variety comes from the simulation, not from more types: places, names, causes, scale and stakeholders differ every time.

**Rate limits (proposed, tuned in Gate 2):**
- Notifications are ranked by X15 importance. At most 5 enter the turn summary and at most 1 becomes a full story card per turn.
- Dilemmas are limited to 1 open dilemma per office held by the player. A new one appears no sooner than 3 turns after the previous one for the same office, unless the importance is critical.
- Low-importance stories still enter the chronicle and the histories.

## 3. Story types

Source column: the EV- records that trigger or feed the type. "state:" means an observed state pattern read from the named owner.

### 3.1 NAT Nature and climate
| ID | Story type | Source | Subtypes |
|---|---|---|---|
| ST-NAT-01 | Flood | EV-HAZARD-REALISED | river flood; coastal surge; glacial-lake outburst; flash flood |
| ST-NAT-02 | Drought | EV-CLIMATE-UPDATED, EV-HAZARD-REALISED | seasonal failure; multi-year drought; aridification |
| ST-NAT-03 | Earthquake | EV-HAZARD-REALISED | shallow quake; quake with tsunami; quake with landslides |
| ST-NAT-04 | Volcanic eruption | EV-HAZARD-REALISED, EV-TERRAIN-CHANGED | effusive; explosive; eruption followed by a cold spell |
| ST-NAT-05 | Storm | EV-HAZARD-REALISED | tropical cyclone; blizzard; dust storm; hail |
| ST-NAT-06 | Wildfire | EV-HAZARD-REALISED, EV-ECOLOGY-CHANGED | forest fire; grass fire; peat fire |
| ST-NAT-07 | Climate shift | EV-CLIMATE-UPDATED | warming; cooling; monsoon shift; wetter decades |
| ST-NAT-08 | Changing coastline | EV-TERRAIN-CHANGED | coast drowned; land bridge closed; new land from deposits |
| ST-NAT-09 | River changes course | EV-TERRAIN-CHANGED | avulsion; delta advance; river silts up |
| ST-NAT-10 | Ecological decline | EV-ECOLOGY-CHANGED | overgrazing; deforestation; soil exhaustion; fishery collapse |
| ST-NAT-11 | Nature recovers | EV-ECOLOGY-CHANGED | reforestation; grassland return; species returns |
| ST-NAT-12 | Extinction | EV-ECOLOGY-CHANGED | large-animal loss; island extinction; regional disappearance |
| ST-NAT-13 | Pest outbreak | EV-HAZARD-REALISED | locusts; crop blight; livestock disease (abstract) |
| ST-NAT-14 | Natural resource found | EV-SURVEY-REPORTED | ore body; fresh spring; fertile land; fuel deposit |

### 3.2 POP Population and health
| ID | Story type | Source | Subtypes |
|---|---|---|---|
| ST-POP-01 | Population growth | EV-POP-RECONCILED, EV-CENSUS-REPORTED | boom; steady growth; baby boom after war |
| ST-POP-02 | Famine | EV-SERVICE-RATIONED, state: OS-MARKET food balance | harvest failure; famine under siege; famine from market failure |
| ST-POP-03 | Epidemic (abstract) | EV-HAZARD-REALISED | outbreak; recurring wave; pandemic |
| ST-POP-04 | Migration wave | EV-MIGRATION | for work; refugees; seasonal; colonists |
| ST-POP-05 | Diaspora forms | EV-MIGRATION, EV-CULTURE-SHIFT | merchant diaspora; exiles; labour diaspora |
| ST-POP-06 | Urbanisation | EV-MIGRATION | rural exodus; boom town; capital draws people |
| ST-POP-07 | Depopulation | EV-POP-RECONCILED | emptying countryside; plague aftermath; flight |
| ST-POP-08 | Census taken | EV-CENSUS-REPORTED | first census; contested count; revealing count |
| ST-POP-09 | Health programme | EV-PROGRAMME-ESTABLISHED | sanitation; hospitals; mass immunisation (abstract) |
| ST-POP-10 | Labour shortage | EV-LABOUR-ASSIGNED | harvest labour; skilled-trade gap; mine labour |
| ST-POP-11 | Demographic transition | state: OS-POP fertility and mortality | falling deaths; falling births; ageing |
| ST-POP-12 | Assimilation | EV-CULTURE-SHIFT | language shift; intermarriage; conversion |
| ST-POP-13 | Longer lives | EV-ACHIEVEMENT, state: OS-POP life expectancy | first rise; milestone age; regional gap closes |
| ST-POP-14 | Skills milestone | EV-TRAINING-COMPLETED | first trained cohort; master craftsmen; first graduates |

### 3.3 SET Settlement and land
| ID | Story type | Source | Subtypes |
|---|---|---|---|
| ST-SET-01 | Settlement founded | EV-SETTLEMENT-FOUNDED | camp; village; colony; planned city; frontier post |
| ST-SET-02 | Promotion | EV-PLACE-RESTRUCTURED | village to town; town to city; city charter |
| ST-SET-03 | Settlement abandoned | EV-PLACE-RESTRUCTURED, EV-MIGRATION | after disaster; after resources are exhausted; after conquest |
| ST-SET-04 | New district | EV-PLACE-RESTRUCTURED | quarter; suburb; informal settlement; port district |
| ST-SET-05 | Renaming | EV-ENTITY-CHANGED | by conquerors; in honour of someone; drift of the old name |
| ST-SET-06 | Land reclaimed | EV-LAND-USE-CHANGED | drainage; terracing; polder; irrigation |
| ST-SET-07 | Land designated | EV-LAND-USE-CHANGED | reserve; common; sacred grove; park |
| ST-SET-08 | Towns grow together | EV-PLACE-RESTRUCTURED | conurbation; twin city |
| ST-SET-09 | Capital moved | EV-ENTITY-CHANGED | strategic move; new planned capital; exile capital |
| ST-SET-10 | Land dispute | EV-CLAIM-CREATED, EV-RIGHT-TRANSFERRED | boundary; grazing rights; water rights |
| ST-SET-11 | Survey completed | EV-SURVEY-REPORTED | cadastral survey; frontier survey; mineral survey |
| ST-SET-12 | Great fire | EV-HAZARD-REALISED | city fire; harbour fire; granary fire |
| ST-SET-13 | Reconstruction | EV-PROJECT-RESUMED, EV-ASSET-RESTORED | rebuilt as before; rebuilt on a new plan |
| ST-SET-14 | Urban renewal | EV-PLACE-RESTRUCTURED | clearance; new avenues; redevelopment |

### 3.4 ECO Economy and trade
| ID | Story type | Source | Subtypes |
|---|---|---|---|
| ST-ECO-01 | Market boom | EV-MARKET-CLEARED | demand surge; new export; speculative boom |
| ST-ECO-02 | Shortage | EV-MARKET-CLEARED, EV-SERVICE-RATIONED | grain; fuel; metal; labour |
| ST-ECO-03 | Price shock | EV-MARKET-CLEARED | spike; collapse; volatility |
| ST-ECO-04 | New trade route | EV-CONNECTION-CHANGED, EV-SHIPMENT-DELIVERED | overland; river; sea lane; air (late) |
| ST-ECO-05 | Trade route lost | EV-CONNECTION-CHANGED | blocked; silted; insecure; outcompeted |
| ST-ECO-06 | Major contract | EV-CONTRACT-SIGNED | supply deal; concession; long-term charter |
| ST-ECO-07 | Contract broken | EV-CONTRACT-PERFORMED | late delivery; default; dispute |
| ST-ECO-08 | Market power | state: OS-MARKET concentration | monopoly; cartel; guild control |
| ST-ECO-09 | Valuable find | EV-SURVEY-REPORTED | precious metals; spices; fuels |
| ST-ECO-10 | Caravan or fleet arrives | EV-SHIPMENT-DELIVERED | first arrival; record cargo; lost cargo found |
| ST-ECO-11 | Embargo | EV-LAW-ENACTED, EV-TREATY-IN-FORCE | trade ban; blockade; boycott |
| ST-ECO-12 | Crisis spreads | state: E35 crisis propagation | supply chain; credit; demand collapse |
| ST-ECO-13 | Recovery | EV-MARKET-CLEARED | slow recovery; rebound; restructuring |
| ST-ECO-14 | Prosperity milestone | EV-ACHIEVEMENT | output per person; trade volume; wealth |

### 3.5 IND Industry and production
| ID | Story type | Source | Subtypes |
|---|---|---|---|
| ST-IND-01 | Facility commissioned | EV-FACILITY-COMMISSIONED | first of its kind in the world; first in the region; largest |
| ST-IND-02 | Facility closes | EV-FACILITY-RETIRED | obsolete; exhausted; relocated |
| ST-IND-03 | Industrial accident (abstract) | EV-ASSET-FAILED, EV-HAZARD-REALISED | fire; structural collapse; spill; mine flooding |
| ST-IND-04 | Equipment failure | EV-ASSET-FAILED | breakdown; wear; sabotage suspected (abstract) |
| ST-IND-05 | Retrofit | EV-RUN-RECONFIGURED | modernised; converted; cleaner process |
| ST-IND-06 | Production record | EV-RUN-SCHEDULED | output record; quality record; efficiency record |
| ST-IND-07 | New process adopted | EV-RUN-RECONFIGURED, EV-TECH-ADOPTED | method change; new route; substitution |
| ST-IND-08 | Resource exhausted | EV-STOCK-EXTRACTED | mine worked out; forest cut out; well dry |
| ST-IND-09 | Recovery and recycling | EV-STOCK-RECOVERED | scrap recovered; spoil reprocessed |
| ST-IND-10 | Supply chain break | EV-SERVICE-RATIONED | missing input; missing service; transport cut |
| ST-IND-11 | Labour dispute | EV-LABOUR-ASSIGNED, state: OS-POLITY unrest | strike; walkout; lockout |
| ST-IND-12 | Change of operator | EV-OPERATOR-CHANGED | nationalisation; privatisation; takeover |
| ST-IND-13 | Key equipment installed | EV-ASSET-INSTALLED | first engine; first furnace; first computer |
| ST-IND-14 | Neglect | EV-ASSET-STATE-CHANGED | deferred maintenance; decay; idle plant |

### 3.6 INF Infrastructure and networks
| ID | Story type | Source | Subtypes |
|---|---|---|---|
| ST-INF-01 | Route opened | EV-CONNECTION-CHANGED | track; paved road; highway |
| ST-INF-02 | Bridge built | EV-FACILITY-COMMISSIONED | ford replaced; great bridge; rail bridge |
| ST-INF-03 | Canal opened | EV-FACILITY-COMMISSIONED, EV-CONNECTION-CHANGED | irrigation canal; navigation canal; ship canal |
| ST-INF-04 | Railway opened | EV-CONNECTION-CHANGED | first line; trunk line; high-speed line |
| ST-INF-05 | Port opened | EV-FACILITY-COMMISSIONED | landing; harbour; deep-water terminal |
| ST-INF-06 | Water allocation | EV-WATER-ALLOCATED | new scheme; dispute; restriction |
| ST-INF-07 | Dam completed | EV-FACILITY-COMMISSIONED | storage dam; hydro dam; flood-control dam |
| ST-INF-08 | Grid connection | EV-CONNECTION-CHANGED | town lit; region connected; interconnector |
| ST-INF-09 | Communication link | EV-CONNECTION-CHANGED | relay post; telegraph; cable; network |
| ST-INF-10 | Outage | EV-SERVICE-RATIONED | power cut; water cut; link down |
| ST-INF-11 | Service rationing | EV-SERVICE-RATIONED | rota; priority users; emergency supply |
| ST-INF-12 | Capacity conflict | EV-RESERVATION-REJECTED | network full; competing reservations |
| ST-INF-13 | Infrastructure decay | EV-ASSET-STATE-CHANGED | road decay; aqueduct failure; ageing grid |
| ST-INF-14 | Megaproject proposed | EV-PROJECT-PROPOSED | canal; tunnel; national grid; launch site |

### 3.7 KNO Knowledge and technology
| ID | Story type | Source | Subtypes |
|---|---|---|---|
| ST-KNO-01 | Discovery | EV-TECH-DISCOVERED | empirical; theoretical; observational; engineering; accidental |
| ST-KNO-02 | Adoption | EV-TECH-ADOPTED | first use; general use; state adoption |
| ST-KNO-03 | Knowledge arrives | EV-TECH-ADOPTED | via trade; via migrants; via conquest; via texts |
| ST-KNO-04 | Knowledge lost | state: OS-KNOW lost state | craft forgotten; school closed; texts destroyed |
| ST-KNO-05 | Rediscovery | EV-EVIDENCE-RECOVERED, EV-TECH-DISCOVERED | from old texts; from ruins; independent |
| ST-KNO-06 | Research programme | EV-PROGRAMME-ESTABLISHED | royal patronage; academy; national laboratory |
| ST-KNO-07 | Licence or transfer | EV-CONTRACT-SIGNED | licensed; imported; reverse engineered |
| ST-KNO-08 | Translation | EV-WORK-CREATED | translation movement; single great translation |
| ST-KNO-09 | Great work of knowledge | EV-WORK-CREATED | treatise; encyclopaedia; survey; dataset |
| ST-KNO-10 | Decipherment | state: OS-KNOW K72 progress | script identified; language read; texts read |
| ST-KNO-11 | Scholarly controversy | state: OS-KNOW contested claims | rival theories; priority dispute; overturned consensus |
| ST-KNO-12 | Expedition | EV-SURVEY-REPORTED | geographic; scientific; astronomical |
| ST-KNO-13 | Demonstration | EV-PROJ-DEMONSTRATION | public demonstration; first flight; FTL demonstration (owner-authored text) |
| ST-KNO-14 | School founded | EV-INSTITUTION-FOUNDED | scribal school; university; technical institute |

### 3.8 CUL Culture and language
| ID | Story type | Source | Subtypes |
|---|---|---|---|
| ST-CUL-01 | A new people emerges | EV-CULTURE-SHIFT | divergence; frontier people; matched to a real archetype |
| ST-CUL-02 | Hybrid culture | EV-CULTURE-SHIFT | conquest fusion; trade-port fusion; frontier fusion |
| ST-CUL-03 | Culture fades | EV-CULTURE-SHIFT | absorbed; dispersed; remembered only |
| ST-CUL-04 | Language shift | EV-CULTURE-SHIFT | elite shift; mass shift; revival |
| ST-CUL-05 | New language variety | EV-CULTURE-SHIFT | dialect split; trade language; creole |
| ST-CUL-06 | Writing arrives | EV-CULTURE-SHIFT, EV-TECH-ADOPTED | invented; adopted; adapted; reformed |
| ST-CUL-07 | Literary work | EV-WORK-CREATED | epic; poetry; history; novel |
| ST-CUL-08 | Artistic movement | state: OS-CULTURE style trends | new style; revival; court style |
| ST-CUL-09 | Festival established | state: OS-CULTURE festivals | harvest; royal; civic; religious |
| ST-CUL-10 | Language policy | EV-LAW-ENACTED | official language; schooling language; protection |
| ST-CUL-11 | Cultural patronage | EV-PROGRAMME-ESTABLISHED | court patronage; civic patronage; foundation |
| ST-CUL-12 | Cultural revival | EV-CULTURE-SHIFT | heritage revival; national revival |
| ST-CUL-13 | Style spreads | EV-CULTURE-SHIFT | dress; architecture; music |
| ST-CUL-14 | Cuisine spreads | EV-CULTURE-SHIFT | new crop adopted; foreign dish; staple shift |

### 3.9 REL Religion
| ID | Story type | Source | Subtypes |
|---|---|---|---|
| ST-REL-01 | New religious movement | EV-INSTITUTION-FOUNDED, EV-CULTURE-SHIFT | prophetic movement (no depicted founder for living religions); ascetic movement; reform movement |
| ST-REL-02 | Schism | EV-INSTITUTION-RESTRUCTURED | doctrinal; jurisdictional; succession schism |
| ST-REL-03 | Reform | EV-INSTITUTION-RESTRUCTURED | internal reform; state-led reform |
| ST-REL-04 | Ruler converts | EV-CULTURE-SHIFT | personal; political; dynastic |
| ST-REL-05 | Mass conversion | EV-CULTURE-SHIFT | gradual; rapid; under pressure |
| ST-REL-06 | Pilgrimage | EV-MIGRATION | seasonal pilgrimage; great pilgrimage year |
| ST-REL-07 | Sacred building founded | EV-FACILITY-COMMISSIONED | shrine; temple; monastery; great sanctuary |
| ST-REL-08 | Council | EV-INSTITUTION-RESTRUCTURED, EV-LAW-ENACTED | council of clergy; synod; assembly of scholars |
| ST-REL-09 | Religious law | EV-LAW-ENACTED | dietary; family; commercial |
| ST-REL-10 | Persecution (strategic level) | EV-LAW-ENACTED, EV-MIGRATION | restriction; expulsion; flight |
| ST-REL-11 | Toleration | EV-LAW-ENACTED | edict of toleration; protected communities |
| ST-REL-12 | Fusion of traditions | EV-CULTURE-SHIFT | syncretic cult; shared shrine; dual practice |
| ST-REL-13 | Monastic foundation | EV-INSTITUTION-FOUNDED | hermitage; monastery; order |
| ST-REL-14 | Secularisation | EV-LAW-ENACTED | separation; declining practice; civic religion |
| ST-REL-15 | A faith is founded | EV-INSTITUTION-FOUNDED, EV-CULTURE-SHIFT | founded by a state-sponsored figure; by an independent teacher; by a community or institution; matched to a real tradition (S42) |
| ST-REL-16 | Investiture and sanction | EV-OFFICE-FILLED, EV-LAW-ENACTED | investiture dispute; excommunication of a ruler; interdict on a realm; concordat |
| ST-REL-17 | Holy war called | EV-TREATY-PROPOSED, EV-FORMATION-MOBILISED | call to recover a sacred site; defence of co-religionists; pilgrim protection |
| ST-REL-18 | Religious order founded | EV-INSTITUTION-FOUNDED | monastic; mendicant; teaching; military order with lands |

### 3.10 POL Politics and law
| ID | Story type | Source | Subtypes |
|---|---|---|---|
| ST-POL-01 | Law enacted | EV-LAW-ENACTED | code; reform; emergency decree |
| ST-POL-02 | Law repealed | EV-LAW-REPEALED | reform; reaction; lapse |
| ST-POL-03 | Office filled | EV-OFFICE-FILLED | inheritance; appointment; election; acclamation |
| ST-POL-04 | Office vacated | EV-OFFICE-VACATED | death; deposition; abdication; end of term |
| ST-POL-05 | Succession crisis | EV-CLAIM-CREATED, EV-OFFICE-VACATED | rival heirs; minor heir; no heir |
| ST-POL-06 | Unrest | state: S7 unrest | protest; riot; strike; petition |
| ST-POL-07 | Revolt | EV-CONTROL-CHANGED | peasant revolt; urban revolt; provincial revolt |
| ST-POL-08 | Coup | EV-CONTROL-CHANGED, EV-OFFICE-VACATED | palace coup; military coup; failed coup |
| ST-POL-09 | Civil war | EV-CONTROL-CHANGED | contested succession; regional war; divided polity (S34) |
| ST-POL-10 | Revolution | EV-ENTITY-CHANGED | political; social; constitutional |
| ST-POL-11 | Independence | EV-ENTITY-CHANGED | secession; decolonisation; peaceful separation |
| ST-POL-12 | Unification | EV-ENTITY-CHANGED | by treaty; by conquest; by inheritance |
| ST-POL-13 | Constitution codified | EV-LAW-ENACTED | charter; covenant; constitution (L6) |
| ST-POL-14 | Unlawful act | EV-UNLAWFUL-ATTEMPT | corruption; usurpation; overreach |
| ST-POL-15 | Imperial election | EV-OFFICE-FILLED | contested election; election bought; elector college reformed |
| ST-POL-16 | Religious state formed | EV-ENTITY-CHANGED | ecclesiastical principality; papal-state type; theocracy |

### 3.11 INS Institutions and organisations
| ID | Story type | Source | Subtypes |
|---|---|---|---|
| ST-INS-01 | Institution founded | EV-INSTITUTION-FOUNDED | guild; company; bank; academy; order |
| ST-INS-02 | Institution restructured | EV-INSTITUTION-RESTRUCTURED | new charter; new governance; split |
| ST-INS-03 | Institution dissolved | EV-INSTITUTION-DISSOLVED | bankruptcy; abolition; merger |
| ST-INS-04 | Mandate granted | EV-MANDATE-GRANTED | broad mandate; narrow mandate; emergency mandate |
| ST-INS-05 | Mandate ended | EV-MANDATE-ENDED | completed; revoked; expired |
| ST-INS-06 | Charter or licence | EV-RIGHT-GRANTED | monopoly charter; licence; concession |
| ST-INS-07 | Nationalisation | EV-OPERATOR-CHANGED | by purchase; by decree |
| ST-INS-08 | Merger | EV-INSTITUTION-RESTRUCTURED | friendly; hostile; state-directed |
| ST-INS-09 | Capture | state: OS-INST governance | faction capture; family capture; foreign capture |
| ST-INS-10 | Collapse | EV-INSTITUTION-DISSOLVED | insolvency; loss of patron; scandal |
| ST-INS-11 | Budget fight | EV-BUDGET-SET | cut; increase; reallocation |
| ST-INS-12 | Programme launched | EV-PROGRAMME-ESTABLISHED | public works; research; welfare |
| ST-INS-13 | Programme revised | EV-PROGRAMME-REVISED | expanded; cut back; redirected |
| ST-INS-14 | International body | EV-INSTITUTION-FOUNDED, EV-TREATY-IN-FORCE | league; union; consortium |

### 3.12 DIP Diplomacy
| ID | Story type | Source | Subtypes |
|---|---|---|---|
| ST-DIP-01 | First contact | EV-CONNECTION-CHANGED | neighbours meet; distant contact; contact by sea |
| ST-DIP-02 | Treaty proposed | EV-TREATY-PROPOSED | peace; alliance; trade; border |
| ST-DIP-03 | Treaty in force | EV-TREATY-IN-FORCE | peace; alliance; trade; border |
| ST-DIP-04 | Treaty ended | EV-TREATY-ENDED | expiry; breach; renunciation |
| ST-DIP-05 | Recognition | EV-RECOGNITION | new state recognised; government recognised; withheld |
| ST-DIP-06 | Claim made | EV-CLAIM-CREATED | territorial; dynastic; economic |
| ST-DIP-07 | Claim settled | EV-CLAIM-SETTLED | by treaty; by arbitration; by force |
| ST-DIP-08 | Dynastic marriage | EV-TREATY-IN-FORCE | alliance marriage; peace marriage |
| ST-DIP-09 | Tribute or vassalage | EV-TREATY-IN-FORCE | tribute; protection; suzerainty |
| ST-DIP-10 | Embassy | EV-TREATY-PROPOSED | first embassy; permanent mission |
| ST-DIP-11 | Arbitration | EV-CLAIM-SETTLED | neutral ruler; tribunal; international court |
| ST-DIP-12 | Sanctions | EV-LAW-ENACTED | trade sanctions; financial sanctions |
| ST-DIP-13 | Alliance broken | EV-TREATY-ENDED | betrayal; drift; realignment |
| ST-DIP-14 | Border change | EV-CONTROL-CHANGED | cession; exchange; demarcation |
| ST-DIP-15 | Subordinate alliance | EV-TREATY-IN-FORCE | subsidiary alliance; resident installed; protectorate |
| ST-DIP-16 | Lapse or annexation | EV-CONTROL-CHANGED | annexation by lapse; deposition of a ruler; restoration |
| ST-DIP-17 | Religious settlement | EV-TREATY-IN-FORCE | ruler's faith decides the realm's faith; mutual toleration; partition of sees |

### 3.13 MIL Military (strategic level only)
| ID | Story type | Source | Subtypes |
|---|---|---|---|
| ST-MIL-01 | Mobilisation | EV-FORMATION-MOBILISED | levy raised; standing force expanded; general mobilisation |
| ST-MIL-02 | Campaign begins | EV-FORMATION-MOVED | invasion; expedition; defensive deployment |
| ST-MIL-03 | Decisive engagement | EV-CONTROL-CHANGED | victory; defeat; indecisive |
| ST-MIL-04 | Siege (strategic) | state: OS-MIL investment of a settlement | blockade; investment; relief |
| ST-MIL-05 | Occupation | EV-CONTROL-CHANGED | military occupation; administration installed |
| ST-MIL-06 | Liberation | EV-CONTROL-CHANGED | by allies; by uprising; by treaty |
| ST-MIL-07 | Demobilisation | EV-FORMATION-DEMOBILISED | peace demobilisation; disbandment |
| ST-MIL-08 | Supply failure | EV-SERVICE-RATIONED | starvation of forces; ammunition shortage (abstract) |
| ST-MIL-09 | Doctrine change | EV-ORDER-REVISED | reform; new organisation; lessons learned |
| ST-MIL-10 | Fortification built | EV-FACILITY-COMMISSIONED | wall; fort; frontier line |
| ST-MIL-11 | Naval expedition | EV-FORMATION-MOVED | fleet sails; blockade; landing |
| ST-MIL-12 | Mutiny | EV-CONTROL-CHANGED | over pay; over leadership; defection |
| ST-MIL-13 | Raid | EV-STOCK-TRANSFERRED | cattle raid; coastal raid; plunder |
| ST-MIL-14 | War ends | EV-TREATY-IN-FORCE | negotiated peace; capitulation; armistice |

### 3.14 FIN Finance and fiscal
| ID | Story type | Source | Subtypes |
|---|---|---|---|
| ST-FIN-01 | Tax reform | EV-LAW-ENACTED, EV-TAX-COLLECTED | new tax; tax cut; tax-farming ended |
| ST-FIN-02 | Tax resistance | state: S7 unrest, EV-TAX-COLLECTED | evasion; tax revolt |
| ST-FIN-03 | New money | EV-ISSUANCE | first coinage; paper money; new currency |
| ST-FIN-04 | Debasement and inflation | EV-ISSUANCE, EV-MARKET-CLEARED | debasement; inflation; hyperinflation |
| ST-FIN-05 | Loan | EV-CONTRACT-SIGNED | foreign loan; war loan; development loan |
| ST-FIN-06 | Default | EV-CONTRACT-PERFORMED | partial; full; renegotiated |
| ST-FIN-07 | Banking crisis | state: E35 crisis propagation | bank run; credit freeze; contagion |
| ST-FIN-08 | Budget set | EV-BUDGET-SET | austerity; expansion; war budget |
| ST-FIN-09 | Windfall | EV-STOCK-TRANSFERRED | treasure; tribute; resource revenue |
| ST-FIN-10 | Bonds issued | EV-ISSUANCE | domestic; foreign; perpetual |
| ST-FIN-11 | Monetary union | EV-TREATY-IN-FORCE | common coin; currency board |
| ST-FIN-12 | Asset sale | EV-LOT-DISPOSITION | crown lands; state enterprises; concessions |
| ST-FIN-13 | Treasury seized | EV-CONTROL-CHANGED | by rebels; by rival claimant (S34) |
| ST-FIN-14 | Fiscal milestone | EV-ACHIEVEMENT | balanced budget; debt repaid; revenue record |

### 3.15 HER Heritage and history
| ID | Story type | Source | Subtypes |
|---|---|---|---|
| ST-HER-01 | Great work begun | EV-PROJECT-PERMITTED | monument; temple; wall; canal |
| ST-HER-02 | Great work completed | EV-FACILITY-COMMISSIONED | after decades; record size; record speed |
| ST-HER-03 | Great work abandoned | EV-PROJECT-CANCELLED | funds exhausted; patron died; war |
| ST-HER-04 | Wonder designated | EV-ACHIEVEMENT | era designation (X29) |
| ST-HER-05 | Monument damaged | EV-ASSET-STATE-CHANGED | by disaster; by war; by neglect |
| ST-HER-06 | Ruin | EV-REMAIN-DETERIORATED | settlement ruin; monument ruin |
| ST-HER-07 | Excavation | EV-EVIDENCE-RECOVERED | first excavation; major find; rediscovered city |
| ST-HER-08 | Heritage protected | EV-RIGHT-GRANTED | protected site; protected tradition |
| ST-HER-09 | Restoration | EV-ASSET-RESTORED | faithful restoration; rebuild |
| ST-HER-10 | Archive lost | state: OS-RECORD record loss | fire; neglect; destruction |
| ST-HER-11 | Chronicle or history written | EV-WORK-CREATED | court chronicle; universal history; revision |
| ST-HER-12 | An age is named | state: OS-OBS X2 age naming | age of a ruler; age of a technology; age of crisis |
| ST-HER-13 | Anniversary | state: OS-OBS derived dates | centenary; millennium of a city |
| ST-HER-14 | Era closes | EV-ACHIEVEMENT | end of a world era (X29 windows) |

### 3.16 CHR Characters and dynasties
| ID | Story type | Source | Subtypes |
|---|---|---|---|
| ST-CHR-01 | Birth of a notable | EV-CHARACTER-BORN | heir born; twins; born in exile |
| ST-CHR-02 | Death of a notable | EV-CHARACTER-DIED | old age; illness (abstract); battle; accident |
| ST-CHR-03 | Marriage | EV-TREATY-IN-FORCE, state: S6 | alliance; love match; secret match revealed |
| ST-CHR-04 | Heir declared | EV-CLAIM-CREATED | by law; by designation; disputed |
| ST-CHR-05 | Regency | EV-OFFICE-FILLED | minor heir; incapacity |
| ST-CHR-06 | Rivalry | state: OS-CHAR relations | court rivalry; scholarly rivalry; commercial rivalry |
| ST-CHR-07 | Patronage | state: OS-CHAR relations | artist patronage; scholar patronage |
| ST-CHR-08 | Rise to office | EV-OFFICE-FILLED | meteoric rise; earned promotion |
| ST-CHR-09 | Fall from grace | EV-OFFICE-VACATED | dismissal; disgrace; exile |
| ST-CHR-10 | Breakthrough of a scholar | EV-TECH-DISCOVERED | lone genius; team; late-life work |
| ST-CHR-11 | Exile | EV-MIGRATION | political exile; voluntary exile; return |
| ST-CHR-12 | Dynasty founded | EV-OFFICE-FILLED | usurpation; marriage; election |
| ST-CHR-13 | Dynasty ends | EV-OFFICE-VACATED | extinction; deposition; merger |
| ST-CHR-14 | Long life | state: OS-CHAR age | elder statesman; long reign |

## 4. Dilemmas

### 4.1 What a dilemma card shows (aligned with the owner's five reference screens, 30 Nov 2026)

The reference screens are "The Succession of Ashes", "The River Remembers", "The City That Outgrew Its Walls", "The Language of Machines" and "The Golden Ledger". They are layout references only. Their names, numbers and art are illustrative: no figures, names or geography are taken from them. Where a screen shows "A.E.", the game uses BCE/CE (Pass 1).

The card sits in the centre of the main screen. The left navigation, the World Chronicle list, the place dossier on the right, the minimap and the context action bar stay visible around it. Its regions, from top to bottom:

1. **Chronicle label:** the voice and domain plus the situation class, for example "Imperial Chronicle · Dynastic Crisis", "Environmental Chronicle · Watershed Crisis" or "Economic Chronicle · Financial Crisis". The voice comes from section 5 and the domain from section 3.
2. **Title and tagline:** a short title and a two-clause tagline ("A Crown Divided. An Empire Uncertain."). They come from templates in the chosen voice, or from the optional renderer.
3. **Illustration:** a scene from the creative team's art kit, chosen by story type, era, culture and climate. It is never generated at runtime.
4. **Narrative:** 2 to 4 paragraphs with a drop capital and a closing line in italics. Every claim cites event records (X15).
5. **Situation panel**, with a title fitted to the case ("Realm Situation", "The Watershed at a Glance", "The City in Crisis", "The Financial Situation", "The Republic's Intellectual Condition"). It holds 4 to 7 factors, each with:
   - a value;
   - a qualitative band (such as Strained, Cautious, High or Fragile);
   - a trend arrow;
   - "est." where the actor's knowledge is uncertain (X13).

   Risk figures are X14 forecasts, for example "Civil War Risk: High (41%)".
6. **Stakeholder panel**, in one of several forms: "The Claimants", "The Interested Parties", "Competing Interests" or "The Institutions and Their Positions". Each stakeholder shows:
   - a portrait or emblem (heraldry from the parts kit);
   - name and kind (faction, institution, office, enclave, foreign actor or character);
   - stance, as a motto or bullet points;
   - influence (High, Significant, Moderate or Notable);
   - autonomy where relevant ("autonomous within charter");
   - for claimants, legitimacy.
7. **Causes panel:** "Primary Causes (Simulated)" or "Underlying Pressures" lists the top 3 to 6 causes from the X10 causal links, each with one line of explanation.
8. **Causal chain strip:** "The Causal Chain" shows 3 to 5 linked stages from the story arc (section 8), drawn as icons with arrows.
9. **Testimonies** (optional): one or two short quotes from in-world characters affected. They are generated from templates or by the renderer and attributed only to in-game characters.
10. **Options:** "The Council Awaits Your Decision", "The Crown Must Decide", "Pending Policy Considerations" and similar. There are 2 to 4 options, numbered I to IV. Each has:
    - an icon, a title and a motto line ("Share the burden of stability.");
    - a one-line description of what it does;
    - effect lines, each marked + or −, with a direction arrow (one or two arrows for size) and a forecast range wherever one is computed ("Civil War Risk −15% to +25%", "Delay 6 to 18 months", "Treasury −1.8M Marks");
    - qualitative lines where no number can be honestly forecast ("Outcome depends on compliance and enforcement").

    Hovering over an option shows the commands it issues, who pays, its legality (S36), the stance shift of each stakeholder and the advice of the responsible institution (A16).
11. **Footer:**
    - event ID, trigger, scope and historical significance;
    - the buttons "Open Causal Analysis" (the X10 graph) and "View Full Dossier".
12. **If ignored:** shown on hover over the close button. This is the default under the office's delegation rules (S40). Ignoring is always possible and never hidden.

Stakeholder kinds:
- factions (OS-POLITY);
- institutions (OS-INST), including religious bodies and orders;
- offices (S35), including electors and residents;
- enclaves;
- foreign actors;
- named characters.

An **enclave** is a geographically or socially distinct community inside a polity: a minority settlement, a merchant quarter, a religious community, a frontier colony or a diaspora. It is represented by its population groups (P1, P39) and its settlement sectors.

Rules:
- Options never grant flat bonuses. Every effect line is a forecast of what the issued commands will do through the mechanics.
- A shift in stance is a real change in group legitimacy (S30) or in a faction relation.
- Each dilemma has a trigger condition, a cooldown, possible follow-ups (section 8) and an AI handling rule (A13 utility over the same options).

### 4.2 Dilemma templates (102)
Format: **ID: title.** Trigger. *Stakeholders.* Options (commands).

**NAT**
- **DL-NAT-01: Rebuild after the flood.** EV-HAZARD-REALISED (flood) damaged a settlement. *Residents, landowners, builders' guild, treasury office.* A: rebuild in place (CMD-PROJ-PROPOSE). B: rebuild on higher ground (CMD-SETTLE-FOUND, CMD-POP-MIGRATE). C: build levees first (CMD-NET-BUILD). D: leave recovery to locals (no command).
- **DL-NAT-02: Drought and the granaries.** EV-CLIMATE-UPDATED with a falling food balance. *Farmers, urban poor, grain merchants, temple granary.* A: open state granaries (CMD-STOCK-TRANSFER). B: ban grain exports (CMD-LAW-ENACT). C: buy abroad (CMD-TRADE-CONTRACT). D: let prices rise.
- **DL-NAT-03: Settle the slopes of the volcano?** Fertile volcanic land is available after an eruption. *Land-hungry farmers, priests, surveyors.* A: permit settlement (CMD-LAND-DESIGNATE). B: forbid it (CMD-LAW-ENACT). C: survey first (CMD-LAND-SURVEY).
- **DL-NAT-04: The forest is failing.** EV-ECOLOGY-CHANGED (deforestation). *Shipbuilders, charcoal burners, herders, forest communities.* A: protect the forest (CMD-ENV-CONSERVE). B: license cutting (CMD-LAW-GRANT_LICENCE). C: import timber (CMD-TRADE-CONTRACT).
- **DL-NAT-05: Water for the fields or the city.** A water allocation conflict (EV-WATER-ALLOCATED). *Irrigators, urban guilds, upstream enclave.* A: favour farms (CMD-ENV-WITHDRAW_WATER). B: favour the city. C: build storage (CMD-PROJ-PROPOSE).
- **DL-NAT-06: Locusts are coming.** EV-HAZARD-REALISED (pest) in a neighbouring region. *Farmers, levy officers, neighbours.* A: mobilise labour to fight them (CMD-POP-ASSIGN_LABOUR). B: harvest early (CMD-PROD-SCHEDULE). C: stockpile (CMD-STOCK-TRANSFER).

**POP**
- **DL-POP-01: Refugees at the border.** EV-MIGRATION toward the actor. *Border enclave, labour-short landowners, guards, co-religionists.* A: admit and settle them (CMD-POP-MIGRATE, CMD-SETTLE-FOUND). B: admit temporarily (CMD-LAW-ENACT). C: close the border (CMD-MIL-DEPLOY).
- **DL-POP-02: Famine in the capital.** EV-SERVICE-RATIONED for food. *Urban poor, bakers' guild, army, treasury.* A: free grain (CMD-STOCK-TRANSFER). B: price controls (CMD-LAW-ENACT). C: requisition (CMD-STOCK-TRANSFER, unlawful without an emergency law).
- **DL-POP-03: Epidemic quarantine (abstract).** EV-HAZARD-REALISED (epidemic). *Merchants, physicians, port enclave.* A: quarantine the port (CMD-LAW-ENACT). B: keep trade open. C: fund care (CMD-HEALTH-PROGRAMME).
- **DL-POP-04: The countryside empties.** Rural depopulation. *Landowners, peasants, towns.* A: tie labour to the land (CMD-LAW-ENACT). B: let them go. C: rural investment (CMD-PROJ-PROPOSE).
- **DL-POP-05: Count the people?** First census (CMD-POP-CENSUS). *Tax office, nobles, clergy, minority enclave.* A: full census. B: count taxpayers only. C: postpone.
- **DL-POP-06: Train or import skills.** Skilled labour shortage. *Guilds, foreign craftsmen, schools.* A: fund training (CMD-POP-TRAIN). B: invite foreign craftsmen (CMD-POP-MIGRATE). C: restrict guild entry rules (CMD-LAW-REPEAL).

**SET**
- **DL-SET-01: Where to found the new town.** A settlement opportunity (EV-SURVEY-REPORTED). *Colonists, surveyors, nearby herders.* A: river crossing. B: defensible height. C: coast (all CMD-SETTLE-FOUND).
- **DL-SET-02: Grant a city charter?** A town meets the promotion conditions. *Burghers, local lord, guilds.* A: grant the charter (CMD-LAW-ENACT). B: keep it under the lord. C: sell the charter (CMD-FIN-ISSUE).
- **DL-SET-03: The informal district.** An unplanned district grows (EV-PLACE-RESTRUCTURED). *Residents, landlords, sanitation office.* A: regularise it (CMD-LAND-DESIGNATE). B: clear it (CMD-DISTRICT-RESTRUCTURE). C: provide services (CMD-SVC-CONTRACT).
- **DL-SET-04: Move the capital?** Strategic pressure or growth. *Court, old-capital enclave, merchants, army.* A: move (CMD-LAW-ENACT, CMD-PROJ-PROPOSE). B: build a second seat. C: stay.
- **DL-SET-05: Grazing land or farmland.** EV-CLAIM-CREATED over land use. *Herders, farmers, local court.* A: enclose for farming (CMD-LAND-DESIGNATE). B: keep it common. C: split it.
- **DL-SET-06: After the great fire.** EV-HAZARD-REALISED (urban fire). *Residents, builders, insurers, planners.* A: rebuild fast as before. B: rebuild on a new plan with stone (CMD-DISTRICT-RESTRUCTURE). C: compensate and relocate.

**ECO**
- **DL-ECO-01: A new trade partner.** EV-CONNECTION-CHANGED opens a route. *Merchants, local producers, customs office.* A: open trade (CMD-TRADE-OFFER). B: tariff it (CMD-FIN-TAX). C: grant a monopoly (CMD-LAW-GRANT_LICENCE).
- **DL-ECO-02: Price spike.** EV-MARKET-CLEARED shows a staple at a multi-year high. *Consumers, producers, speculators.* A: price cap (CMD-LAW-ENACT). B: release reserves (CMD-STOCK-TRANSFER). C: do nothing.
- **DL-ECO-03: Cartel complaint.** Concentrated market power. *Small traders, the cartel, the court.* A: break it up (CMD-ORG-RESTRUCTURE). B: regulate it (CMD-LAW-ENACT). C: tax it (CMD-FIN-TAX).
- **DL-ECO-04: Embargo request from an ally.** EV-TREATY-PROPOSED asks for an embargo. *Exporters, ally, foreign traders' enclave.* A: join (CMD-LAW-ENACT). B: refuse. C: join partly.
- **DL-ECO-05: Crisis spreading.** E35 propagation reaches the actor. *Banks, employers, workers.* A: bail out (CMD-FIN-ISSUE). B: let it clear. C: public works (CMD-PROJ-PROPOSE).
- **DL-ECO-06: A concession for foreigners.** A foreign firm seeks a mine concession. *Local miners, foreign firm, treasury, landholders.* A: grant (CMD-LAW-GRANT_LICENCE). B: joint venture (CMD-ORG-FOUND). C: refuse.

**IND**
- **DL-IND-01: Accident at the works (abstract).** EV-ASSET-FAILED with casualties. *Workers, owners, safety office.* A: close for inspection (CMD-ASSET-DECOMMISSION). B: fine the owners (CMD-LAW-ENACT). C: resume quickly.
- **DL-IND-02: Strike.** Labour dispute. *Workers' association, owners, city.* A: mediate (CMD-LAW-ENACT). B: concede (CMD-TRADE-CONTRACT). C: break the strike (CMD-MIL-DEPLOY, legality shown).
- **DL-IND-03: The mine is running out.** EV-STOCK-EXTRACTED shows depletion. *Mining town, investors.* A: dig deeper (CMD-FACILITY-RETROFIT). B: close (CMD-FACILITY-DEMOLISH). C: reprocess spoil (CMD-PROD-RECOVER).
- **DL-IND-04: Modernise the works?** A better process is known. *Owners, skilled workers, lenders.* A: retrofit (CMD-FACILITY-RETROFIT). B: build new (CMD-FACILITY-COMMISSION). C: wait.
- **DL-IND-05: Nationalise the works?** A strategic facility is in private hands. *Owners, ministry, workers.* A: nationalise (CMD-ORG-NATIONALISE). B: regulate. C: buy a share (CMD-ASSET-TRANSFER).
- **DL-IND-06: Pollution complaint.** EV-ECOLOGY-CHANGED near a facility. *Downstream enclave, owners, health office.* A: impose a standard (CMD-LAW-ENACT). B: relocate (CMD-FACILITY-COMMISSION). C: compensate.

**INF**
- **DL-INF-01: Which route first.** Several network projects compete. *Regions along each route, merchants, army.* A: trade route. B: strategic route. C: poorest region (CMD-NET-BUILD).
- **DL-INF-02: The dam floods the valley.** A dam project is proposed. *Valley villages, irrigators, power users.* A: build (CMD-PROJ-COMMIT). B: smaller dam. C: cancel (CMD-PROJ-CANCEL).
- **DL-INF-03: Network capacity is full.** EV-RESERVATION-REJECTED. *Shippers, industry, households.* A: prioritise industry (CMD-SVC-RATION). B: prioritise households. C: expand capacity (CMD-NET-BUILD).
- **DL-INF-04: Who pays for the bridge.** A bridge is proposed. *Towns on both banks, ferrymen, treasury.* A: tolls (CMD-FIN-TAX). B: treasury. C: private builder (CMD-LAW-GRANT_LICENCE).
- **DL-INF-05: Ageing aqueduct.** EV-ASSET-STATE-CHANGED. *City, water guild.* A: repair (CMD-ASSET-REPAIR). B: replace. C: ration (CMD-SVC-RATION).
- **DL-INF-06: Connect the frontier.** A link to a remote enclave. *Enclave, central ministry, army.* A: build (CMD-NET-CONNECT). B: subsidise private carriers. C: decline.

**KNO**
- **DL-KNO-01: Fund the academy or the army.** Budget pressure. *Scholars, army command, treasury.* A: academy (CMD-RESEARCH-ESTABLISH). B: army (CMD-FIN-BUDGET). C: split.
- **DL-KNO-02: License a foreign technique.** A transfer is available. *Guild, foreign holder, treasury.* A: license (CMD-TECH-LICENSE). B: develop our own (CMD-RESEARCH-ESTABLISH). C: ignore.
- **DL-KNO-03: Translate the foreign books?** Foreign works are available. *Scholars, clergy, censors.* A: translate (CMD-WORK-TRANSLATE). B: translate selectively. C: ban (CMD-LAW-ENACT).
- **DL-KNO-04: Rival theories.** A scholarly controversy. *Two schools, patron, clergy.* A: back the new theory (CMD-RESEARCH-REVISE). B: back the established one. C: stay neutral.
- **DL-KNO-05: Secrecy or diffusion.** The actor holds a unique capability. *Guild, merchants, allies.* A: keep it secret (CMD-LAW-ENACT). B: license it out (CMD-TECH-LICENSE). C: publish.
- **DL-KNO-06: Expedition funding.** A proposed survey. *Explorers, merchants, treasury.* A: fund (CMD-LAND-SURVEY). B: charter merchants (CMD-LAW-GRANT_LICENCE). C: decline.

**CUL**
- **DL-CUL-01: Official language.** A multilingual polity. *Each language community, scribes, schools.* A: one official language (CMD-LANG-POLICY). B: several. C: none.
- **DL-CUL-02: Sponsor the arts?** A patronage opportunity. *Artists, clergy, treasury.* A: court patronage (CMD-CULTURE-SPONSOR). B: civic patronage. C: none.
- **DL-CUL-03: A foreign style spreads.** EV-CULTURE-SHIFT toward a foreign style. *Traditionalists, merchants, youth.* A: embrace it. B: restrict it (CMD-LAW-ENACT). C: ignore.
- **DL-CUL-04: Preserve a fading language.** A language is losing vitality. *Speakers, schools, majority community.* A: fund schooling (CMD-LANG-POLICY). B: record it (CMD-WORK-TRANSLATE). C: let it shift.
- **DL-CUL-05: Script reform.** A script reform is proposed. *Scribes, printers, clergy.* A: adopt the reform (CMD-LANG-POLICY). B: keep the old script. C: allow both.
- **DL-CUL-06: Festival or austerity.** A festival is due during hardship. *Population, clergy, treasury.* A: full festival (CMD-CULTURE-SPONSOR). B: modest festival. C: cancel.

**REL**
- **DL-REL-01: A new teaching spreads.** EV-INSTITUTION-FOUNDED (movement). *Established clergy, converts' enclave, merchants.* A: tolerate (CMD-LAW-ENACT). B: restrict. C: patronise (CMD-CULTURE-SPONSOR).
- **DL-REL-02: The schism.** EV-INSTITUTION-RESTRUCTURED (schism). *Both factions, ruler's office, regions.* A: back one side. B: convene a council (CMD-ORG-RESTRUCTURE). C: stay out.
- **DL-REL-03: The ruler's faith.** Pressure to convert. *Clergy of both faiths, nobles, foreign allies.* A: convert (personal act, recorded). B: stay. C: tolerate both (CMD-LAW-ENACT).
- **DL-REL-04: Temple lands and taxes.** The treasury needs revenue. *Clergy, treasury, peasants on temple land.* A: tax temple lands (CMD-FIN-TAX). B: confiscate (CMD-LAND-ACQUIRE, legality shown). C: exempt.
- **DL-REL-05: Pilgrims at the border.** Pilgrim traffic through the actor's land. *Pilgrims' communities, innkeepers, guards.* A: protect and tax (CMD-FIN-TAX). B: free passage. C: close.
- **DL-REL-06: Separate religion and state?** Secularising pressure. *Clergy, reformers, courts.* A: separate (CMD-LAW-ENACT). B: keep the establishment. C: partial reform.
- **DL-REL-07: Sponsor the teacher?** A charismatic religious figure gains followers (EV-INSTITUTION-FOUNDED, movement stage). *Teacher and followers, established clergy, court, enclave of converts.* A: state sponsorship (CMD-CULTURE-SPONSOR, CMD-ORG-FOUND). B: tolerate without sponsorship. C: suppress (CMD-LAW-ENACT; legality shown).
- **DL-REL-08: The call to holy war.** A religious authority calls a holy war (ST-REL-17). *Religious hierarchy, nobles seeking claims, merchants, military orders, co-religionists abroad.* A: take the vow and mobilise (CMD-MIL-MOBILISE, CMD-DIPLO-RATIFY). B: send funds only (CMD-STOCK-TRANSFER). C: decline (the legitimacy forecast is shown).
- **DL-REL-09: Who appoints the bishops?** An investiture dispute between crown and hierarchy. *Supreme see, local clergy, nobles, towns.* A: assert royal investiture (CMD-OFFICE-APPOINT). B: concede to the hierarchy. C: negotiate a concordat (CMD-DIPLO-PROPOSE).

**POL**
- **DL-POL-01: Succession dispute.** EV-OFFICE-VACATED with several claims. *Claimant factions, council, army command, clergy, regional enclaves.* A: confirm the lawful heir (CMD-OFFICE-APPOINT). B: back the strongest claimant (CMD-OFFICE-APPOINT, CMD-MIL-DEPLOY). C: refer to the council (CMD-LAW-ENACT). D: partition (CMD-LAW-ENACT).
- **DL-POL-02: Petition of the provinces.** Unrest in a region. *Regional elites, enclave, governor.* A: grant autonomy (CMD-OFFICE-DELEGATE). B: replace the governor (CMD-OFFICE-DISMISS). C: deploy troops (CMD-MIL-DEPLOY).
- **DL-POL-03: Emergency powers.** A crisis. *Assembly, ruler's office, courts.* A: take emergency powers (CMD-LAW-ENACT). B: work through the assembly. C: delegate to a commission (CMD-OFFICE-DELEGATE).
- **DL-POL-04: The corrupt minister.** EV-UNLAWFUL-ATTEMPT by an office holder. *Minister's faction, auditors, courts.* A: dismiss (CMD-OFFICE-DISMISS). B: prosecute (CMD-LAW-ENACT). C: protect them.
- **DL-POL-05: Codify the laws?** A codification opportunity (L6). *Jurists, nobles, clergy, towns.* A: full code (CMD-LAW-ENACT). B: compile customs. C: postpone.
- **DL-POL-06: Extend the franchise?** Pressure for representation. *Excluded groups, current electors, assembly.* A: extend (CMD-LAW-ENACT). B: limited reform. C: refuse.
- **DL-POL-07: Cast the electoral vote.** The actor holds an elector office in a composite empire (D25). *Candidates, the diet, the hierarchy, foreign courts offering inducements.* A: vote for the dynastic heir (CMD-OFFICE-APPOINT). B: vote for the reformer. C: sell the vote (CMD-STOCK-TRANSFER; legality shown).

**INS**
- **DL-INS-01: Charter a company.** A merchant group asks for a charter. *Merchants, rival guilds, treasury.* A: monopoly charter (CMD-ORG-FOUND, CMD-LAW-GRANT_LICENCE). B: open charter. C: refuse.
- **DL-INS-02: The guild's privileges.** Guild restrictions are slowing growth. *Guild, newcomers, consumers.* A: abolish privileges (CMD-LAW-REPEAL). B: reform. C: confirm.
- **DL-INS-03: The bank is failing.** EV-INSTITUTION-DISSOLVED is imminent. *Depositors, bank owners, treasury.* A: rescue (CMD-FIN-ISSUE). B: let it fail. C: merge (CMD-ORG-RESTRUCTURE).
- **DL-INS-04: Mandate for the ministry.** A new mandate is needed. *Ministry, rival ministry, assembly.* A: broad mandate (CMD-OFFICE-DELEGATE). B: narrow mandate. C: keep direct control.
- **DL-INS-05: Found a university?** Demand for advanced learning. *Scholars, clergy, city.* A: royal university (CMD-ORG-FOUND). B: church college. C: civic college.
- **DL-INS-06: Join the international body?** An invitation (EV-TREATY-PROPOSED). *Diplomats, sovereignty faction, traders.* A: join (CMD-DIPLO-RATIFY). B: observer status. C: refuse.

**DIP**
- **DL-DIP-01: First contact.** EV-CONNECTION-CHANGED with an unknown people. *Traders, priests, frontier enclave, guards.* A: send gifts (CMD-STOCK-TRANSFER). B: trade (CMD-TRADE-OFFER). C: watch and wait.
- **DL-DIP-02: Alliance offer.** EV-TREATY-PROPOSED (alliance). *Hawks, merchants, rival neighbour.* A: accept (CMD-DIPLO-RATIFY). B: counter-offer (CMD-DIPLO-PROPOSE). C: decline.
- **DL-DIP-03: Marriage proposal.** A dynastic marriage offer. *Dynasty, council, foreign court.* A: accept. B: seek a better match. C: refuse.
- **DL-DIP-04: Recognise the new state?** A secession abroad. *Diplomats, the old state, traders.* A: recognise (CMD-DIPLO-RECOGNISE). B: wait. C: refuse.
- **DL-DIP-05: Border arbitration.** EV-CLAIM-CREATED with a neighbour. *Border enclave, army, courts.* A: arbitration (CMD-DIPLO-PROPOSE). B: hold the line (CMD-MIL-DEPLOY). C: cede for compensation.
- **DL-DIP-06: Tribute demand.** A stronger neighbour demands tribute. *Treasury, nobles, army.* A: pay (CMD-STOCK-TRANSFER). B: negotiate. C: refuse.
- **DL-DIP-07: Accept a subordinate alliance?** A paramount power offers protection for control of foreign affairs (D26). *Court, nobles, army, the paramount's resident.* A: accept (CMD-DIPLO-RATIFY). B: negotiate the terms (CMD-DIPLO-PROPOSE). C: refuse.
- **DL-DIP-08: Annex or restore?** A subordinate ruler dies without a recognised heir (D26 lapse rules). *Claimants, the subordinate's nobility, the paramount's council, neighbours.* A: annex (CMD-DIPLO-TERMINATE; legitimacy forecast shown). B: recognise an adopted heir (CMD-DIPLO-RECOGNISE). C: install a regency (CMD-OFFICE-APPOINT).

**MIL**
- **DL-MIL-01: Mobilise now?** A threat is detected. *Army command, farmers (harvest), treasury.* A: full mobilisation (CMD-MIL-MOBILISE). B: partial. C: diplomacy first.
- **DL-MIL-02: Relieve the besieged city?** A siege (strategic). *Garrison, relief army, city enclave.* A: relieve (CMD-MIL-DEPLOY). B: negotiate surrender terms (CMD-DIPLO-PROPOSE). C: abandon.
- **DL-MIL-03: Soldiers unpaid.** Pay arrears. *Army, treasury, lenders.* A: borrow to pay (CMD-FIN-BORROW). B: grant land (CMD-LAND-DESIGNATE). C: delay (mutiny risk shown).
- **DL-MIL-04: Peace terms.** The war is ending. *War party, peace party, ally.* A: generous peace (CMD-DIPLO-PROPOSE). B: harsh terms. C: fight on.
- **DL-MIL-05: Reform the army.** Doctrine is outdated. *Officers, nobles, treasury.* A: professional army (CMD-MIL-SET_DOCTRINE). B: improve the levy. C: hire mercenaries (CMD-TRADE-CONTRACT).
- **DL-MIL-06: Demobilise.** The war is over. *Veterans, treasury, farmers.* A: full demobilisation (CMD-MIL-DEMOBILISE). B: keep a standing core. C: settle veterans on land (CMD-SETTLE-FOUND).

**FIN**
- **DL-FIN-01: Debase the coinage?** The treasury is short. *Treasury, merchants, creditors.* A: debase (CMD-FIN-ISSUE). B: borrow (CMD-FIN-BORROW). C: new tax (CMD-FIN-TAX).
- **DL-FIN-02: Tax farming.** Collection is weak. *Tax farmers, peasants, treasury office.* A: farm out the taxes (CMD-LAW-GRANT_LICENCE). B: salaried collectors (CMD-ORG-FOUND). C: keep as is.
- **DL-FIN-03: Default or austerity.** Debt service is unsustainable. *Creditors, public employees, army.* A: default (CMD-FIN-REPAY partial). B: austerity (CMD-FIN-BUDGET). C: renegotiate (CMD-DIPLO-PROPOSE).
- **DL-FIN-04: Windfall.** EV-STOCK-TRANSFERRED brings a large windfall. *Ministries, public, creditors.* A: repay debt (CMD-FIN-REPAY). B: invest (CMD-PROJ-PROPOSE). C: tax relief (CMD-FIN-TAX).
- **DL-FIN-05: Sell state assets?** Revenue is needed. *Buyers, workers, nationalist faction.* A: sell (CMD-ASSET-TRANSFER). B: lease (CMD-ASSET-LEASE). C: keep.
- **DL-FIN-06: Paper money.** Paper money becomes possible. *Merchants, bankers, treasury.* A: issue (CMD-FIN-ISSUE). B: charter a bank to issue it (CMD-ORG-FOUND). C: metal only.

**HER**
- **DL-HER-01: Commission a great work.** Surplus and ambition. *Court, builders, taxpayers, clergy.* A: monument (CMD-PROJ-PROPOSE). B: public work. C: none.
- **DL-HER-02: Finish or abandon?** The great work is over budget. *Patron, workers, treasury.* A: finish (CMD-PROJ-RESUME). B: scale down. C: abandon (CMD-PROJ-CANCEL).
- **DL-HER-03: Protect the ruins?** Ruins are being quarried for stone. *Builders, scholars, local enclave.* A: protect (CMD-HERITAGE-PROTECT). B: allow quarrying. C: excavate first (CMD-ARCH-EXCAVATE).
- **DL-HER-04: Restore the old temple?** A damaged monument. *Clergy, community, treasury.* A: faithful restoration (CMD-HERITAGE-RESTORE). B: rebuild modernised. C: leave as a ruin.
- **DL-HER-05: Return the treasures?** Recovered artifacts claimed by another polity. *Museum, claimant polity, scholars.* A: return (CMD-ASSET-TRANSFER). B: keep. C: shared exhibition (CMD-TRADE-CONTRACT).
- **DL-HER-06: The official history.** A chronicle is commissioned. *Court historian, rival faction, clergy.* A: an honest account. B: a favourable account. C: no official history. (This affects the recorded and published history layers, X16.)

**CHR**
- **DL-CHR-01: Educate the heir.** An heir comes of age. *Dynasty, tutors, clergy, army.* A: scholar's education (CMD-POP-TRAIN). B: military training. C: foreign court.
- **DL-CHR-02: The ambitious general.** A popular general. *General's faction, ruler, army.* A: promote (CMD-OFFICE-APPOINT). B: send far away (CMD-MIL-DEPLOY). C: dismiss (CMD-OFFICE-DISMISS).
- **DL-CHR-03: Regency council.** A minor heir. *Queen mother, nobles, council.* A: single regent (CMD-OFFICE-APPOINT). B: council of regency. C: early majority.
- **DL-CHR-04: The scholar's request.** A scholar asks for patronage. *Scholar, academy, clergy.* A: patronise (CMD-RESEARCH-ESTABLISH). B: refer to the academy. C: refuse.
- **DL-CHR-05: Exile returns.** An exiled notable asks to return. *Exile's faction, rivals, court.* A: pardon (CMD-LAW-ENACT). B: conditional return. C: refuse.
- **DL-CHR-06: Rivals at court.** Two ministers feud. *Both factions, ruler.* A: side with one (CMD-OFFICE-DISMISS). B: balance them. C: replace both.

## 5. Chronicle voices (three)

A voice is a style over the *same* records. Which voices are available depends on the historical memory forms present (X19). Voices never add facts.

| Voice | Available when | Layer used (X16) | Style |
|---|---|---|---|
| **The Keeper of Memory** (oral voice) | always; the only voice before writing | believed and remembered history | Present tense or timeless past; epithets ("the river-taker"); round numbers; ancestors and places foremost; exaggeration flagged as tradition ("it is said"). Short rhythmic sentences. |
| **The Annalist** (records voice) | writing and record-keeping institutions exist | recorded history | Dated, terse entries ("Year 412 of the city. The granary of X burned."); exact figures where recorded; little interpretation; uncertainty shown as "the record is damaged". |
| **The Historian** (scholarly voice) | historiographical institutions exist (K-series scholarship) | interpreted history | Causal explanation ("because", "in part owing to"); cites sources and reliability; compares; names ages (X2); acknowledges competing accounts and counterfactuals (X11). |

Rules:
- The player can switch between the available voices at any time.
- The default is the most recent voice available to the player's polity.
- Biased historians (X16) are variants of the Historian voice, with declared biases (a dynasty, a faith or a region) shown as such.
- Each voice has its own text variants per subtype (section 2) and its own word list by era. For example, the Keeper says "the moon of" rather than a calendar date; the Annalist uses the polity's calendar.

## 6. Offline language engine: llama.cpp through a Godot GDExtension (owner decision 30 Nov 2026)

The owner chose llama.cpp, run in the Godot client through a GDExtension, as the optional language engine. It is opt-in and off by default. It never affects play, decisions or the world hash, and it runs in the client only, never in the headless core.
1. **Integration:** a GDExtension wrapping llama.cpp that loads local GGUF models. Candidates to evaluate in a Pass 10 spike:
   - "Godot Llama" (mgrigajtis/godot_llama, MIT, Godot 4.5);
   - "godot-llama-cpp" (hazelnutcloud);
   - "Godot LLM" (Adriankhl, MIT);
   - "NobodyWho".

   The game code talks to one interface (`ILanguageRenderer`), so the extension can be swapped. Pin the extension and the llama.cpp versions. The model's weights licence is checked separately from the code licence.
2. **Input:** a fact packet built from committed records: event IDs, entities, names, dates, quantities, stakeholders, the chosen voice and the reader's visibility. Hidden information never enters the packet. Prompts and a constrained output grammar (llama.cpp GBNF) are versioned assets.
3. **Output:** prose in the chosen voice, used for titles, taglines, narratives and testimonies.
4. **Validation:** every name, date, number and entity in the output must appear in the packet, and no causal claim may be absent from the packet's cause links (X10). A failed output is discarded and the template text is shown instead. This implements the doctrine tests "play continues without language models" and "biased accounts distinguishable from hallucination".
5. **Storage:** accepted prose is cached in the save as presentation data, outside the world hash. Replays show the cached prose, or template text if there is none. Generation runs on a background thread and is cancelled when stale; it never blocks a turn.
6. **Open items:**
   - the model and its size;
   - minimum hardware;
   - GPU back-ends (Vulkan, Metal, CUDA);
   - export packaging (GGUF files outside the .pck);
   - the download size.

   Templates remain the complete baseline.
7. **Authoring use:** the same engine, or a larger offline model, can draft template variants for human review during development. Only reviewed text ships.

## 7. Template format (English)

```
{actor} founded {place} on the {feature}.
{actor.possessive} {count|caravan|caravans} reached {place} after {duration}.
{if voice=keeper}It is said that{/if} {subject} {verb:past}.
{pick}The harvest failed|The fields gave nothing|Hunger came early{/pick}
```

- `{x}` inserts a name or value from the fact packet. Names come from Creative 01 with romanisation.
- `{x.possessive}`, `{a:x}` (a or an) and `{count|singular|plural}` handle English grammar.
- `{pick}` chooses a variant deterministically from the event ID.
- `{if ...}{/if}` tests voice, era band, domain or subtype.
- Every template has an ID, `TXT-<story type>-<subtype>-<voice>-<n>`, and lists the fact keys it needs. The checker rejects templates that use keys not supplied by their story type.

## 8. Story arcs and chains (proposed mechanic X36)

Owner direction (30 Nov 2026): story chains, progressions, and causally linked chains of stories and events.

**How arcs work.**
- An **arc** is a connected set of story instances linked by the X10 cause graph and sharing actors, places or institutions.
- Arcs are *recognised*, never scripted. A cause of one event that is itself a recorded event joins the two into one arc.
- Each arc has an archetype (below), a current stage, its participants and a status: open, resolved or dormant.
- Arcs can span generations and outlive the polities involved.
- The World Chronicle groups entries by arc. A card's causal chain strip shows the arc's stages. Dilemmas can declare **follow-ups**: templates eligible only if a later state that the earlier choice helped produce actually occurs. A follow-up never fires just because an option was picked.

**Arc archetypes** (proposed starter set; stages refer to section 3 story types):
| ID | Arc | Typical stages | Follow-up dilemmas |
|---|---|---|---|
| ARC-01 | Succession of a contested crown | ST-CHR-02 → ST-POL-05 → ST-POL-09 or ST-POL-03 → ST-POL-12 | DL-POL-01 → DL-CHR-03 → DL-MIL-04 |
| ARC-02 | Rise of a faith | ST-REL-15 → ST-REL-01 → ST-REL-04 → ST-REL-05 → ST-REL-07 | DL-REL-07 → DL-REL-01 → DL-REL-03 |
| ARC-03 | Schism and reform | ST-REL-02 → ST-REL-08 → ST-REL-03 → ST-DIP-17 | DL-REL-02 → DL-REL-09 |
| ARC-04 | Holy war | ST-REL-17 → ST-MIL-01 → ST-MIL-02 → ST-MIL-05 → ST-MIL-14 | DL-REL-08 → DL-MIL-01 → DL-MIL-04 |
| ARC-05 | Elective empire | ST-POL-15 → ST-POL-13 → ST-DIP-17 → ST-POL-11 | DL-POL-07 → DL-POL-05 |
| ARC-06 | Paramountcy | ST-INS-06 → ST-DIP-15 → ST-DIP-16 → ST-POL-11 | DL-DIP-07 → DL-DIP-08 → DL-INS-01 |
| ARC-07 | Investiture contest | ST-REL-16 → ST-POL-06 → ST-DIP-03 | DL-REL-09 → DL-REL-04 |
| ARC-08 | Theocratic turn | ST-REL-09 → ST-POL-16 → ST-POL-10 | DL-REL-06 → DL-POL-03 |
| ARC-09 | Famine to migration | ST-NAT-02 → ST-POP-02 → ST-POP-04 → ST-SET-01 | DL-NAT-02 → DL-POP-01 |
| ARC-10 | Boom and bust | ST-ECO-01 → ST-FIN-05 → ST-FIN-07 → ST-ECO-13 | DL-ECO-05 → DL-FIN-03 |
| ARC-11 | City outgrows its walls | ST-POP-06 → ST-SET-04 → ST-SET-12 → ST-SET-14 | DL-SET-03 → DL-SET-06 |
| ARC-12 | River and land | ST-SET-06 → ST-NAT-10 → ST-NAT-09 → ST-NAT-11 | DL-NAT-05 → DL-INF-02 |
| ARC-13 | Knowledge transfer | ST-KNO-03 → ST-KNO-08 → ST-KNO-11 → ST-KNO-02 | DL-KNO-03 → DL-KNO-04 → DL-CUL-01 |
| ARC-14 | Language shift and revival | ST-CUL-04 → ST-CUL-10 → ST-CUL-12 | DL-CUL-01 → DL-CUL-04 |
| ARC-15 | Great work | ST-HER-01 → ST-HER-02 or ST-HER-03 → ST-HER-04 | DL-HER-01 → DL-HER-02 |
| ARC-16 | Dynasty from rise to end | ST-CHR-12 → ST-CHR-04 → ST-CHR-05 → ST-CHR-13 | DL-CHR-01 → DL-CHR-03 |

**Arc titles** come from templates in the active voice ("The Succession of Ashes", "The Golden Ledger"). With the language engine on, they can be rendered from the arc's facts.

# Part B: Player experience, delegation and pacing (added 30 Nov 2026, night)

Owner direction (30 Nov 2026): make the game as much fun as possible **without reducing scope**. The tools for this are delegation, pacing, goals, spectacle, rivals, discovery and several ways into the game.

Everything in Part B follows the doctrine:
- it never fabricates events;
- it never grants flat bonuses;
- presentation never changes the world hash;
- player and AI follow the same rules.

New mechanics are registered as S49 to S51, A25, A26, D27, U23, U24 and X37 to X39 (proposed).

## 9. Coverage: what already existed and what is new

| Feature | Already covered by | New (proposed) |
|---|---|---|
| Attention as a resource | S40 workload and staff throughput; S38 Direct, Guided and Autonomous modes | **S49** Attention and intervention |
| Exception thresholds | A16 "intervene on exceptions"; A17 standing orders with exception policies | **A25** Exception thresholds and escalation |
| Delegate personalities | S5 leader traits; D12 AI personalities; N12 governors gain autonomy | **S50** Office-holder competence, loyalty and ambition |
| Mandate scorecards | A16 mandates | **A26** Mandate scorecards |
| Reusable policy templates | A17 urban development packages | **S51** Regional policy templates |
| Council turn summary | X15 importance ranking; section 2 rate limits | **U23** Council turn summary |
| Pacing by selection | X15; section 2 | **X37** Pacing director |
| Goals at every timescale | N14 ruler ambitions; X33 objectives | **X38** Goals at every timescale |
| Spectacle | U13 cartographic presentation; R32 great works | **U24** Spectacle and change visualisation |
| Rivals with personality and memory | D12 AI personalities; D20 trust from memory | **D27** Rivalries and personal memory |
| Discovery | N13 exploration and fog of war; D1 contact and map knowledge; K51 regression and restoration; K66 to K69 archaeology and recovery of lost techniques | none needed: fully covered (section 15) |
| Several ways in | X30 to X35 campaigns, bookmarks, branching and prelude; U15 setup | **X39** Observer and sandbox modes; challenge and scenario content (section 16) |

## 10. Delegation (S49, A25, S50, A26, S51)

**S49 Attention and intervention** (OS-POLITY; extends S40, S38, N14).
- Each office holder, the player's ruler included, has an attention budget per turn, derived from:
  - personal traits;
  - age and health;
  - staff and secretariat;
  - communication speed;
  - the number of offices held.
- Every direct intervention costs attention: issuing an order in a delegated domain, overriding a delegate, or handling a dilemma personally. Costs scale with distance (N12), complexity and the number of stakeholders. Delegating costs nothing per turn; reviewing a scorecard costs a little.
- **S40 is preserved: attention never blocks a player decision.** Spending beyond the budget is always allowed, but it has real consequences:
  - execution delay;
  - a higher error rate in orders;
  - other offices' reviews slip;
  - bypassed delegates lose loyalty (S50).

  So delegating is a strategic choice: the player spends attention where it matters most.
- Attention recovers each turn. Building secretariats, councils, chanceries or a civil service (institutions) raises it, so administrative technology matters.

**A25 Exception thresholds and escalation** (OS-AI; extends A16, A17).
- For each domain and office, the player sets escalation rules in the X32 condition language, for example:
  - "famine affecting more than 5% of any province";
  - "any war on our borders";
  - "treasury reserve below 3 months";
  - "a governor's loyalty below 30".
- Anything below the threshold is handled by the delegate under the mandate and **logged** to the delegation log with its outcome, and the player can open it.
- Anything above it becomes a notification or a dilemma, subject to the X37 pacing limits.
- Presets ship: Hands-off, Balanced, Hands-on. AI actors use the same rules.

**S50 Office-holder competence, loyalty and ambition** (OS-CHAR; extends S5, S39, N12, D12).
- **Competence:** per domain (administration, war, finance, diplomacy, learning, faith), growing with experience and education.
- **Loyalty:** to the appointer, the dynasty, the institution and the realm, as separate values.
- **Ambition:** what the character wants, such as wealth, office, autonomy, a throne, a faith or a legacy.
- Together these drive outcomes through the mechanics:
  - a brilliant but ambitious governor raises output and may also build a power base;
  - such a governor may also seek autonomy (N12), plot (S7), or found a dynasty (ST-CHR-12).
- Delegates have **opinions** of the player's interventions, stored as S50 memory. A delegate who keeps being bypassed may resign, sulk or rebel.

**A26 Mandate scorecards** (OS-AI; extends A16).
- Every mandate carries:
  - targets, written as X32 conditions (for example "grain reserve of 6 months; unrest below 20; road network to the frontier by 1320");
  - a budget (OS-LEDGER accounts);
  - limits;
  - a review period;
  - its delegate.
- Each turn a one-line report shows progress against each target, spend against budget, and any breaches.
- The delegate's record feeds S50 competence and the player's trust. A failing mandate can trigger an A25 escalation.

**S51 Regional policy templates** (OS-POLITY; extends A17, S48, E11).
- A named, reusable bundle of settings that can be applied to many territories at once:
  - mandate targets;
  - standing orders;
  - tax and revenue system;
  - development priorities;
  - garrison levels;
  - escalation thresholds.
- Shipped examples: Frontier Province, Core Grain Region, Trade Port, Mining District, Pacified March, Holy Land, Capital District. Players can save their own.
- Applying a template issues ordinary commands, so every change remains visible and reversible.

## 11. Council turn summary (U23)

U23 (OS-UI) shows at the start of each turn, before the main map:
- **five lines**, the top five items by X15 importance and X37 pacing, each one sentence in the active voice with a link;
- **one dilemma**, the highest-importance open dilemma (if any);
- **attention left** this turn, and the mandates in breach;
- "everything else", one click deeper: the full notification list, the delegation log and the scorecards.

The summary is dismissed with one key. Players who want detail lose nothing; players who want flow get a five-second turn.

## 12. Pacing by selection, never fabrication (X37)

X37 (OS-OBS; extends X15 and section 2) is a storyteller that **only chooses among real recorded events**: what to surface, when and how prominently. It never creates, delays or changes events in the world.
- **Signals:**
  - recent intensity (how many high-importance items the player has just seen);
  - quiet duration;
  - arc stages (X36);
  - the player's chosen pacing profile.
- **Profiles:**
  - Chronicler: steady, with everything important shown;
  - Dramatist: groups items into arcs and holds minor items for quiet turns;
  - Minimalist: only critical items.
- **Guarantees:**
  - critical items (war declared on you, death of your ruler, famine above your threshold) are never held back;
  - held items are never lost, because they are in the log;
  - deferring an item never changes what the AI knows or does.
- **Quiet turns** surface discoveries, dynasty news and arc progress, so time passing still feels alive.

## 13. Goals at every timescale (X38)

X38 (OS-CAMPAIGN; extends X33, N14, S50) generates goals from the current state, never from a script, so the 10,000-year arc always has a near target.

| Timescale | Goal type | Source | Example |
|---|---|---|---|
| This turn | a dilemma (section 4) | X37 selection | "The succession of ashes" |
| This reign | 1 to 3 **personal ambitions** of the ruler, from traits and situation (S50) | ruler character | "Complete the great canal before I die"; "Be crowned emperor by the supreme see" |
| This dynasty | **legacy goals** across generations | dynasty history (S6) | "Hold the river delta for five generations"; "Found a university that outlives us" |
| This era | **era objectives** from the world's state: regional, global and comparative | X29 era windows; X6 scoring | "Be first to adopt writing in the region"; "Lead the world in a great work this era" |

- Completed goals feed the Heritage score (X6) and the historians' verdicts. They give legitimacy or prestige **only through existing mechanics** (S30, K58), never as flat bonuses.
- Failed or abandoned goals are recorded too. Historians remember overreach.
- **End-of-reign and end-of-era "historian's verdict":** a one-page illustrated chapter in the active voice (section 5), listing goals met and missed, the arcs closed and the reign's place in history. It can be exported (X27).

## 14. Spectacle (U24)

U24 (OS-UI; extends U13, R32, X12) presents real changes so the player can watch history happen:
- **Great works** show their construction stages on the map (foundations, rising structure, completion, ageing, damage, ruin), driven by project progress (OS-PROJ) and asset state. Each stage is repainted into the map; it is never animated.
- **Borders, coastlines, river courses, forests and cities:** when they change, map overlays show the change and may animate it; the engraved map is then repainted in its new state. The cartography itself is never animated (amended 30 Nov 2026, CARTO-10). The last turn's changes can be replayed.
- **Timelapse:** a replay of the whole history at any speed, as a sequence of repainted maps with their change overlays, with filters (borders, religions, languages, population, great works). Exact replay is X12; the timelapse is a presentation view of it.
- **Event moments:** an instant re-centring on, or a clickable prompt to, a newly completed great work, a founded capital or a battle site (strategic level), never a camera glide; skippable and rate-limited by X37.
- None of this changes the world hash. Everything is drawn from committed records.

## 15. Rivals and discovery

**D27 Rivalries and personal memory** (OS-DIPLO; extends D12, D20, S50).
- A rivalry forms from the state of the world: shared borders, contested claims, trade competition, religious opposition or a personal grudge between rulers. It has an intensity and a history.
- Leaders remember personally: favours, insults, betrayals and marriages. These memories pass partly to heirs and institutions, as D20 already does for trust. Rival AI uses them in its decisions (D23).
- The interface shows "Your rivals" with their history: the wars, treaties and incidents between you, each linked to the chronicle. A nemesis relationship (sustained high intensity) produces its own story arcs (X36).

**Discovery is already covered.** U24 and X37 surface it more often on quiet turns:
- fog of war and map knowledge (N13, D1);
- archaeology and site discovery (K66 to K68);
- lost techniques that decay and can be recovered from surviving evidence (K51, K69);
- decipherment (K72).

## 16. Several ways in (X39 and content)

**X39 Observer and sandbox modes** (OS-CAMPAIGN; extends X30, A14).
- **Observer:** no actor is controlled and the world runs itself. The player can follow any perspective without leaking hidden information (A14 rules), or use a declared omniscient view. It never affects the world hash.
- **Sandbox:** the player can switch controlled actors and use non-debug world settings at the start (seed, AI aggression, disaster frequency). These are recorded in the campaign manifest so achievements and scores are labelled.

**Scenario starts** (X31 bookmarks; content to author):

| ID | Start | Notes |
|---|---|---|
| SC-01 | 10,000 BCE, the Grand Campaign | the default |
| SC-02 | 3000 BCE, the first cities | built by autonomous prelude (X35) |
| SC-03 | 500 BCE, the axial age | prelude or authored bookmark |
| SC-04 | 1000 CE, the medieval world | prelude or authored bookmark |
| SC-05 | 1500 CE, the oceanic age | prelude or authored bookmark |
| SC-06 | 1800 CE, industrialisation | prelude or authored bookmark |

**Challenge campaigns** (X33 objectives; short, 2 to 6 hours):

| ID | Challenge | Goal |
|---|---|---|
| CH-01 | The River Kingdom | survive and unify a flood-plain realm before 2500 BCE |
| CH-02 | Steppe Storm | build a steppe confederation and hold it for three generations |
| CH-03 | The Elected Crown | win the imperial election in a composite empire (D25) |
| CH-04 | Faith of the Founder | sponsor a religious figure and make the faith a state religion in three realms (S43) |
| CH-05 | The Company | turn a chartered company into the paramount power of a subcontinent (PS-03) |
| CH-06 | Famine Years | bring a realm through a decade of drought without losing a province |
| CH-07 | Lost Knowledge | recover a lost technique from ruins before a rival does (K69) |
| CH-08 | First Light | reach the first FTL demonstration from a 1950 CE bookmark |

**Tutorial path:** a guided start of the 10,000 BCE campaign, plus CH-01 as the first challenge. It teaches delegation (S49, A25, A26) before scale grows.
