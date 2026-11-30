"""One-off, idempotent: records the owner decisions of 30 Nov 2026 (creative content, religious and
politico-religious order, story arcs, language engine) in the ATLASIV repository. Run from the repository root.
Safe to run more than once: every step checks whether it was already applied, and sections from an earlier version are replaced. Prints APPLIED, UPDATED, ALREADY or SKIPPED per step.

RETIRED 30 Nov 2026 on the owner's instruction. It has been applied, and running it again would revert later
amendments (for example U24, amended for CARTO-10). The guard below stops it before it touches any file.
Kept only as a record of what was applied."""
import sys
sys.exit('apply_creative_30nov.py is retired: it was applied once on 30 Nov 2026 and must not run again. '
         'Running it would revert later amendments (for example U24, amended for CARTO-10). Nothing was changed.')

import os, re
import yaml

def rd(p): return open(p, encoding='utf-8').read()
def wr(p, s): open(p, 'w', encoding='utf-8', newline='\n').write(s)
def report(step, status, note=''): print(f'{status:8} {step}{(" - " + note) if note else ""}')

MECHANICS = '''## Politico-religious order, identity and story arcs (30 Nov 2026)

Owner-directed on 30 Nov 2026 as core capabilities; the specifications are proposed. IDs follow a collision check (highest before: S41, D23, X35). The total after this section is 500 mechanics. Content and examples are in `design/creative/` (Creative 02 sections 5 to 9, Creative 03 section 8).

- S42 Identity emergence and archetype matching. Cultures, religious traditions, languages, great works and historical personas emerge from the simulation. New identities form by divergence or hybridisation. A real-world name comes only from archetype matching on region, lineage, building blocks and preconditions. Labels never change quantities. Extends S3, S4, P41, R32. Owner: OS-CULTURE.
- S43 Religious founding and movements. Religious figures arise from the population where religious conditions are met; real founders arise only under strict birth conditions (S47). Each figure, shown with a portrait, heads an independent religious group with followers and a doctrine assembled from religion building blocks. Any player, AI polity, institution or patron can sponsor the figure, and the religion then forms under that sponsor. A group left unsponsored for about two generations forms as an independent religious pantheon. Polities and institutions can later endorse a religion and follow the defender-of-the-faith process (D7). A real-world name comes only through S42, even with a generated founder. Extends S4, S5, I13, D7. Owner: OS-CULTURE.
- S44 Religious hierarchy, law and jurisdiction. Sees and offices that cross borders (S35), councils, rights of investiture, religious courts and law, tithes and endowments, and concordats with polities. Sanctions on rulers and realms (excommunication-type and interdict-type) act only through legitimacy, obedience and the behaviour of institutions. Extends S4, S35 to S39 and the L-series. Owner: OS-INST.
- S45 Religious sovereignty and theocratic forms. Religious institutions that hold territory in their own right (papal-state type), ecclesiastical principalities ruled by clergy, and theocracies. Covers prerequisites, recognition, succession by election or appointment within the hierarchy, and secularisation. Extends the form transitions, N10 and S4. Owner: OS-POLITY.
- S46 Religious orders. Monastic, mendicant, teaching, hospital and military orders as institutions with rules, houses, endowments, cross-border membership and privileges. Military orders can hold lands and forces (strategic level). Orders can be dissolved or suppressed. Extends the I-series and S4. Owner: OS-INST.
- S47 Historical personas. There are 500 to 600 real personas (570 listed in Creative 02 section 8). DEED personas attach to the emergent character who performs a signature deed in a matched culture, often a TIDR discovery. BIRTH personas (religious founders only) are generated at the real date and place only if a strict condition holds: the place is held by the matching culture and faith at that time. Otherwise a generated figure arises instead. Each persona is used once per world. Safeguards and legal-review flags are in Creative 02 section 6. Extends S5, S6. Owner: OS-CHAR.
- D24 Holy war coalitions. A religious authority calls a holy war on a casus belli its faith recognises. Covers multinational coalitions, vows, financing, protection of pilgrims, military orders and claims to reconquest. Incentives take the form of legitimacy, merit and recognised claims, never flat bonuses. Strategic level only. Extends D7 and the M-series. Owner: OS-DIPLO.
- D25 Composite and layered sovereignty. Holy-Roman-type composite empires of 500 to 1,000 or more member entities (principalities, ecclesiastical principalities, free cities, knights, abbeys, leagues). The form covers:
  - houses holding members by inheritance, partition, marriage and pledge;
  - immediacy;
  - diet colleges with individual and shared votes attached to members;
  - an elective crown with electors (some ex officio church offices), capitulations, successor elections, interregnum and optional religious coronation;
  - regional circles with contributions;
  - imperial courts, an imperial church and a public peace;
  - religious settlements;
  - reform projects, mediatisation, secularisation, centralisation, fragmentation and dissolution.

  Members owe obligations: attendance at court or the diet (including alternate-residence rules), hostages, assessed quotas, and ranks by relationship to the crown.

  The form is available anywhere its prerequisites hold, and it can also produce shogunate, elective-commonwealth and confederal variants. Performance target: votes are linear in the number of members; at least 1,000 members per empire. A supreme religious see (S44, S45) layers on top through ex officio offices. Extends D4, N10, S6, S35 to S39. Owner: OS-DIPLO.
- D26 Paramountcy and indirect rule. Paramount powers over subordinate states that keep internal autonomy: subordinate alliances, residents, control of foreign affairs and defence, lapse and annexation rules, precedence, and transfer of administration from a chartered company to a state. The form arises from its prerequisites. Extends N10, I5, D5. Owner: OS-DIPLO.
- X36 Story arcs and chains. Arcs are recognised over the causal graph (X10), each with an archetype, stages, participants and a status. The chronicle groups entries by arc. A dilemma follow-up becomes eligible only when the later state actually occurs. Arcs never script outcomes. Extends X10, X15, X2. Owner: OS-OBS.
- S48 Territorial administration status and revenue systems. Each territory a polity holds has an administrative status: core province or presidency under appointed officials; a member domain of a composite (D25); a subordinate princely state (D26); a tributary or protectorate (N10); company-administered (I5); a concession; or a military frontier. Each status carries a rights bundle (S36), and transitions (grant, annexation, lapse, cession, reorganisation) are commands. Revenue systems are configurable per territory: direct assessment; tax farming; revenue grants to office holders (jagir, timar or fief type); land-revenue settlements (zamindari, ryotwari and kokudaka types); labour tribute (corvée). Official rotation and avoidance rules are included. Political structures such as a shogunate, a bureaucratic mandate empire or company paramountcy emerge from these choices (Creative 02 section 7.4). Extends E11, P24, N10, N12, P38, S35, S36. Owner: OS-POLITY.
'''

ADRS = '''## ADR-090 to ADR-094 (30 Nov 2026)

- ADR-090 Religion is a core politico-religious system (S42 to S46, D24). Religions are founded by people and institutions. They organise hierarchies, law and orders, can hold sovereignty, and can call holy wars. Every effect works through legitimacy, institutions, commands and forces, never through flat modifiers. Alternatives: religion as modifiers only; real religions scripted to appear on fixed dates. Status: owner-directed 30 Nov 2026; specification proposed (Passes 5, 7a and 7c).
- ADR-091 Layered sovereignty forms emerge from prerequisites (D25, D26, S45). Holy-Roman-type empires, paramountcy over subordinate states, and religious states are forms that any actor meeting the prerequisites can reach; they are never placed polities. Alternatives: hard-coded historical polities; generic vassalage only. Status: owner-directed 30 Nov 2026; specification proposed (Pass 5).
- ADR-092 Story arcs are recognised over the causal graph (X36). Dilemma follow-ups depend on state, never on which option was picked. Alternatives: authored event chains with scripted outcomes, which would break "history only from the simulation". Status: owner-directed 30 Nov 2026; specification proposed (Pass 8).
- ADR-093 The optional language engine is llama.cpp in the Godot client through a GDExtension, behind an `ILanguageRenderer` interface. It is opt-in, validated against fact packets, and kept outside the world hash. Candidate extensions are evaluated in a Pass 10 spike. Alternatives: a cloud API (rejected: network dependency during play); LLamaSharp in C# (kept as a fallback). Status: owner-decided 30 Nov 2026.
- ADR-094 Real names and personas. Great works of a matched real culture carry real names. There are 500 to 600 real personas: DEED personas by deed matching; BIRTH personas (religious founders) only under strict date-and-place conditions, a deliberate and declared exception to "dates are never gates". A failed condition means a generated figure arises instead. Safeguards: no living people; no legendary figures; an owner exclusion list; legal review of people who died in 1950 or later and of brand names; an aniconic depiction of the Prophet Muhammad is recommended (OD-45). Alternatives: generated names only; real people scripted onto fixed dates regardless of world state. Status: owner-decided 30 Nov 2026.
'''

LEDGER_A = '''## Owner decisions, 30 Nov 2026 (creative content)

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
'''

LEDGER_B = '''## Owner decisions, 30 Nov 2026 (religious order, sovereignty, arcs, names)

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
'''

OD_A = '''  - {id: OD-25, topic: Place names, proposed: "generated from in-game languages; optional Modern names overlay (presentation only, G3-a GIS names)", status: owner-decided 30 Nov 2026, decide_by: Pass 7a (overlay Pass 10), blocks_job7: false}
  - {id: OD-26, topic: Real cultures and religions by plausibility, proposed: "emergence and hybrid formation; real names only by archetype matching (S42, Creative 02)", status: "owner-decided 30 Nov 2026; matching thresholds proposed", decide_by: Pass 7a, blocks_job7: false}
  - {id: OD-27, topic: Written dilemmas, proposed: "options issue existing commands; stakeholders, factors and forecasts shown (Creative 03 section 4)", status: "owner-decided 30 Nov 2026; card aligned with owner reference screens", decide_by: Pass 8 content, Pass 10 interface, blocks_job7: false}
  - {id: OD-28, topic: Chronicle voices, proposed: "Keeper of Memory, Annalist, Historian (Creative 03 section 5)", status: "owner-decided 30 Nov 2026; designs proposed", decide_by: Pass 8, blocks_job7: false}
  - {id: OD-29, topic: Optional offline language engine, proposed: "opt-in, grounded in recorded facts, validated, never needed for play (Creative 03 section 6)", status: "owner-decided 30 Nov 2026; engine fixed by OD-36", decide_by: Pass 10, blocks_job7: false}
  - {id: OD-30, topic: Shipped languages, proposed: "English only; strings externalised", status: owner-decided 30 Nov 2026, decide_by: Pass 10, blocks_job7: false}
  - {id: OD-31, topic: Respect and safety policy for real traditions and people, proposed: "Creative 02 section 6 (real founders only under strict birth conditions; portraits for religious figures; no living or legendary people; exclusion list; legal review flags)", status: "owner-decided 30 Nov 2026 (evening); depiction of the Prophet in OD-45", decide_by: Pass 7a, blocks_job7: false}
  - {id: OD-32, topic: Event scale, proposed: "16 domains, 233 story types, about 900 subtypes, 102 dilemmas (target 100 to 120)", status: proposed, decide_by: Gate 2 tuning, blocks_job7: false}'''

OD_B = '''  - {id: OD-33, topic: Religious founding and politico-religious order, proposed: "S42 to S46, D24, ADR-090", status: "owner-decided 30 Nov 2026; specifications proposed", decide_by: Pass 5 and Pass 7a (forces Pass 7c), blocks_job7: false}
  - {id: OD-34, topic: Layered sovereignty forms, proposed: "D25 (Holy-Roman type), D26 (paramountcy), S45 (religious states), ADR-091", status: "owner-decided 30 Nov 2026; specifications proposed", decide_by: Pass 5, blocks_job7: false}
  - {id: OD-35, topic: Story arcs and chains, proposed: "X36, ADR-092, Creative 03 section 8", status: "owner-decided 30 Nov 2026; specification proposed", decide_by: Pass 8, blocks_job7: false}
  - {id: OD-36, topic: Language engine, proposed: "llama.cpp via a Godot GDExtension behind ILanguageRenderer (ADR-093)", status: "owner-decided 30 Nov 2026; extension chosen in a Pass 10 spike", decide_by: Pass 10, blocks_job7: false}
  - {id: OD-37, topic: Spelling, proposed: British spelling, status: owner-decided 30 Nov 2026, decide_by: closed, blocks_job7: false}
  - {id: OD-38, topic: Real and generated characters, proposed: "mix; real personas by deed matching (S47)", status: "owner-decided 30 Nov 2026; safeguards in OD-31", decide_by: Pass 7a, blocks_job7: false}
  - {id: OD-39, topic: Names of great works, proposed: "real names for great works of matched real cultures (Creative 02 section 9)", status: owner-decided 30 Nov 2026, decide_by: Pass 7e, blocks_job7: false}
  - {id: OD-40, topic: Dates, proposed: "epoch 1 Jan 10,000 BCE proleptic Gregorian; astronomical internal years; BCE/CE display, no year zero", status: confirmed 30 Nov 2026 (Pass 1), decide_by: closed, blocks_job7: false}'''

SPEC = '''  - {id: REL-SPEC-01, topic: "Phase 0 records for S43 to S46 and D24 (founding, sanctions, holy-war calls, orders); the first version maps onto existing commands and events", pass: Pass 5 and Pass 7a, blocks_job7: false}
  - {id: SOV-SPEC-01, topic: "World-state forms and relations for D25, D26 and S45 (elector offices, immediacy, subordinate alliances, residents)", pass: Pass 5, blocks_job7: false}
  - {id: ARC-SPEC-01, topic: "X36 arc store and follow-up eligibility (presentation, OS-OBS)", pass: Pass 8, blocks_job7: false}
  - {id: LLM-SPIKE-01, topic: "Evaluate llama.cpp GDExtensions (godot_llama, godot-llama-cpp, Godot LLM, NobodyWho); pin versions; model licence; hardware", pass: Pass 10, blocks_job7: false}
  - {id: TOOL-01, topic: "tools/state_ownership_build.py asserts 489 mechanics and predates S42 to S47, D24 to D26 and X36; do not rerun it without extending its sources", pass: Pass 2b, blocks_job7: false}'''

OD_C = '''  - {id: OD-41, topic: Religious founding lifecycle, proposed: "figure arises, heads an independent group, is sponsored (religion forms under the sponsor) or forms independently after about two generations; later endorsement and defender of the faith (Creative 02 section 7.1)", status: owner-decided 30 Nov 2026, decide_by: Pass 7a, blocks_job7: false}
  - {id: OD-42, topic: Real religious founders, proposed: "only under strict birth conditions (date, place, culture and faith); otherwise a generated figure arises", status: owner-decided 30 Nov 2026, decide_by: Pass 7a, blocks_job7: false}
  - {id: OD-43, topic: Number of real personas, proposed: "500 to 600 (570 listed, Creative 02 section 8) with legal-review flags", status: owner-decided 30 Nov 2026, decide_by: Pass 7a (legal review before release), blocks_job7: false}
  - {id: OD-44, topic: Composite empires at full depth, proposed: "500 to 1,000 or more members, houses, votes, elections, diets, circles, courts, reform, papacy layered; available anywhere prerequisites hold (Creative 02 section 7.2)", status: owner-decided 30 Nov 2026, decide_by: Pass 5, blocks_job7: false}
  - {id: OD-45, topic: Depiction of the Prophet Muhammad, proposed: "aniconic (calligraphic name or veiled figure)", status: owner-decided 30 Nov 2026, decide_by: closed, blocks_job7: false}
  - {id: OD-46, topic: Emergence of historical political structures, proposed: "shogunate, bureaucratic mandate empire, company and crown paramountcy, mansabdari, timar and millet, feudal, elective commonwealth, confederation, merchant republic and other forms emerge from mechanics by prerequisites (Creative 02 section 7.4); S48 added", status: "owner-directed 30 Nov 2026; specification proposed", decide_by: Pass 5, blocks_job7: false}'''

LEDGER_C = '''## Owner decisions, 30 Nov 2026 (evening: founding, personas, composite empires)

| Item | Decision | Status |
|---|---|---|
| OD-41 | Religious founding lifecycle: a figure arises (with a portrait) and heads an independent group. If sponsored, the religion forms under the sponsor; if not, it forms as an independent pantheon after about two generations. Later endorsement leads to defender of the faith (Creative 02 section 7.1) | Owner-decided 30 Nov |
| OD-42 | Real founders, such as Jesus of Nazareth, appear only if their birthplace is held by the matching culture and faith at the real time of birth; otherwise a generated figure arises and can still found the matching religion under its real name | Owner-decided 30 Nov |
| OD-43 | 500 to 600 real personas; 570 listed with legal-review flags (Creative 02 section 8) | Owner-decided 30 Nov |
| OD-44 | Composite empires at full depth (500 to 1,000 or more members, houses, votes, elections, reform, with the papacy layered on top), achievable anywhere its prerequisites hold (Creative 02 section 7.2) | Owner-decided 30 Nov |
| OD-45 | Depiction of the Prophet Muhammad: aniconic, as a calligraphic name or a veiled figure | Owner-decided 30 Nov |
| OD-46 | Historical political structures emerge from mechanics by prerequisites rather than scripts: shogunate, bureaucratic mandate empire (Imperial China type), company and crown paramountcy with presidencies and princely states, and others (Creative 02 section 7.4). S48 territorial administration status and revenue systems added; D25 gains member obligations | Owner-directed 30 Nov; specification proposed |
'''

SPEC_C = '''  - {id: PERSONA-LEGAL-01, topic: "Legal review of personas flagged Review Y (people who died in 1950 or later and brand names) before release", pass: before release (Gate 4), blocks_job7: false}
  - {id: SOV-PERF-01, topic: "D25 performance: votes and tallies linear in members; benchmark 1,000 members per composite empire", pass: Pass 5, blocks_job7: false}'''

MECH2 = '''## Player experience, delegation and pacing (30 Nov 2026)

Owner-directed on 30 Nov 2026 (night) to make the game as much fun as possible without reducing scope; the specifications are proposed. IDs follow a collision check (highest before: S48, A24, D26, U22, X36). The total is now 511 mechanics. Content and coverage are in `design/creative/` (Creative 03, Part B, sections 9 to 16). Nothing here fabricates events or grants flat bonuses, and presentation never changes the world hash.

- S49 Attention and intervention. Each office holder, the player's ruler included, has an attention budget per turn from traits, age, health, staff, secretariat, communication speed and the number of offices held. Direct interventions cost attention, scaled by distance, complexity and the number of stakeholders. Delegation is free and reviews are cheap. Attention never blocks a decision (S40 preserved): spending beyond the budget brings execution delay, order errors, slipped reviews and loss of delegates' loyalty. Institutions such as secretariats, councils and civil services raise the budget. Extends S40, S38, N14, N12. Owner: OS-POLITY.
- S50 Office-holder competence, loyalty and ambition. Competence per domain, growing with experience; loyalty to appointer, dynasty, institution and realm as separate values; ambitions (wealth, office, autonomy, throne, faith, legacy); and memory of interventions that bypassed them. These drive outcomes only through the mechanics: output, power bases, autonomy (N12), plots (S7), resignation and dynasty founding. Extends S5, S39, N12, D12. Owner: OS-CHAR.
- S51 Regional policy templates. Named, reusable bundles (mandate targets, standing orders, revenue system, development priorities, garrisons, escalation thresholds) applied to many territories at once by issuing ordinary commands. Shipped templates include Frontier Province, Core Grain Region, Trade Port, Mining District, Pacified March, Holy Land and Capital District; players can save their own. Extends A17, S48, E11. Owner: OS-POLITY.
- A25 Exception thresholds and escalation. Per-domain and per-office escalation rules in the X32 condition language (for example "famine above 5% of a province" or "war on our borders"). Anything below the threshold is handled by the delegate and logged with its outcome; anything above becomes a notification or dilemma within X37 limits. Presets: Hands-off, Balanced, Hands-on. AI uses the same rules. Extends A16, A17, X32. Owner: OS-AI.
- A26 Mandate scorecards. Each mandate has X32 targets, an OS-LEDGER budget, limits, a review period and a delegate, with a one-line report each turn; breaches can escalate (A25); the delegate's record feeds S50 competence. Extends A16. Owner: OS-AI.
- D27 Rivalries and personal memory. Rivalries form from borders, claims, trade, faith or personal grudges, with an intensity and a history. Leaders keep personal memory of favours, insults, betrayals and marriages, partly inherited by heirs and institutions. The interface has a "Your rivals" view; a nemesis relationship forms story arcs (X36). Extends D12, D20, D23, S50. Owner: OS-DIPLO.
- U23 Council turn summary. At the start of each turn: five lines (top items by importance and pacing), one dilemma, the attention left and mandates in breach; everything else is one click deeper. Dismissed with one key. Extends X15, S38. Owner: OS-UI.
- U24 Spectacle and change visualisation. Great works show their construction stages on the map; borders, coastlines, rivers, forests and cities animate their changes between turns; a timelapse of the whole history has filters; brief, skippable camera moments are rate-limited by X37. All of it is drawn from committed records and is hash-neutral. Extends U13, R32, X12. Owner: OS-UI.
- X37 Pacing director (selection only). Chooses among real recorded events what to surface, when and how prominently, using recent intensity, quiet duration, arc stage and a player profile (Chronicler, Dramatist, Minimalist). It never creates, delays or changes world events. Critical items are never held back, held items stay in the log, and AI knowledge is unaffected. Extends X15, X36. Owner: OS-OBS.
- X38 Goals at every timescale. Generated from state, never scripted: one dilemma per turn; 1 to 3 personal ambitions per reign (from S50 traits); dynasty legacy goals; era objectives (X29 windows). Results feed Heritage (X6) and the historians, and confer benefits only through existing mechanics. An end-of-reign and end-of-era "historian's verdict" chapter can be exported. Extends X33, N14, S50, X6. Owner: OS-CAMPAIGN.
- X39 Observer and sandbox modes. Observer: no actor controlled, with perspectives following A14 rules or a declared omniscient view. Sandbox: actor switching and labelled world settings recorded in the campaign manifest. Neither affects the world hash. Extends X30, A14. Owner: OS-CAMPAIGN.
'''

ADRS2 = '''## ADR-095 to ADR-097 (30 Nov 2026, night)

- ADR-095 Delegation is a strategic resource (S49, A25, A26, S50, S51). Attention is a budget whose overspend has consequences but never blocks a decision, which keeps S40's rule that player decisions are never capped. Alternatives: a hard cap on actions per turn (rejected: violates S40 and frustrates players); free unlimited intervention (rejected: makes delegation a mere toggle). Status: owner-directed 30 Nov 2026; specification proposed (Pass 5, interface in Pass 10).
- ADR-096 Pacing selects and never fabricates (X37, U23). The storyteller only orders and frames recorded events. Alternatives: an event director that spawns or times world events, RimWorld style (rejected: violates "history only from the simulation"). Status: owner-directed 30 Nov 2026; specification proposed (Pass 8).
- ADR-097 Goals are generated from state at four timescales (X38), with observer and sandbox modes (X39) and challenge and scenario content on existing campaign mechanics (X30 to X35). Alternatives: scripted national missions (rejected: break emergence). Status: owner-directed 30 Nov 2026; specification proposed (Passes 7e, 8 and 10).
'''

LEDGER_D = '''## Owner decisions, 30 Nov 2026 (night: player experience and delegation)

| Item | Decision | Status |
|---|---|---|
| OD-47 | Delegation as strategy: attention budget (S49), exception thresholds (A25), delegate competence, loyalty and ambition (S50), mandate scorecards (A26), regional policy templates (S51) | Owner-directed 30 Nov; specifications proposed |
| OD-48 | Council turn summary (U23) and pacing by selection, never fabrication (X37) | Owner-directed 30 Nov; specifications proposed |
| OD-49 | Goals at every timescale (X38), spectacle (U24), rivalries and personal memory (D27); discovery confirmed as already covered (N13, D1, K51, K66 to K69, K72) | Owner-directed 30 Nov; specifications proposed |
| OD-50 | Several ways in: observer and sandbox modes (X39), scenario starts SC-01 to SC-06, challenge campaigns CH-01 to CH-08, tutorial path (Creative 03 section 16) | Owner-directed 30 Nov; content to author |

New mechanics: S49 to S51, A25, A26, D27, U23, U24 and X37 to X39; total 511.
'''

OD_D = '''  - {id: OD-47, topic: Delegation as strategy, proposed: "S49 attention, A25 exception thresholds, S50 delegate traits, A26 scorecards, S51 policy templates (Creative 03 section 10)", status: "owner-directed 30 Nov 2026; specifications proposed", decide_by: Pass 5 (interface Pass 10), blocks_job7: false}
  - {id: OD-48, topic: Council summary and pacing, proposed: "U23 council turn summary; X37 pacing by selection only (Creative 03 sections 11 and 12)", status: "owner-directed 30 Nov 2026; specifications proposed", decide_by: Pass 8 (interface Pass 10), blocks_job7: false}
  - {id: OD-49, topic: Goals, spectacle and rivals, proposed: "X38 goals at four timescales; U24 spectacle; D27 rivalries; discovery already covered (Creative 03 sections 13 to 15)", status: "owner-directed 30 Nov 2026; specifications proposed", decide_by: Pass 7e and Pass 10, blocks_job7: false}
  - {id: OD-50, topic: Ways in, proposed: "X39 observer and sandbox; SC-01 to SC-06 scenario starts; CH-01 to CH-08 challenges; tutorial path (Creative 03 section 16)", status: "owner-directed 30 Nov 2026; content to author", decide_by: Gate 2 onwards, blocks_job7: false}'''

SPEC_D = '''  - {id: UX-SPEC-01, topic: "Phase 0 records for S49 attention, A25 escalation rules, A26 scorecards and S51 templates (fields, commands, events)", pass: Pass 5, blocks_job7: false}
  - {id: UX-TEST-01, topic: "Playtest delegation and pacing in the Gate 2 fun test: turn time with U23, attention overspend feel, X37 profiles", pass: Gate 2, blocks_job7: false}'''

INDEX = {'S42': ('OS-CULTURE', 'Identity emergence and archetype matching'), 'S43': ('OS-CULTURE', 'Religious founding and movements'),
         'S44': ('OS-INST', 'Religious hierarchy, law and jurisdiction'), 'S45': ('OS-POLITY', 'Religious sovereignty and theocratic forms'),
         'S46': ('OS-INST', 'Religious orders'), 'S47': ('OS-CHAR', 'Historical personas'), 'S48': ('OS-POLITY', 'Territorial administration status and revenue systems'), 'D24': ('OS-DIPLO', 'Holy war coalitions'),
         'D25': ('OS-DIPLO', 'Composite and layered sovereignty'), 'D26': ('OS-DIPLO', 'Paramountcy and indirect rule'), 'X36': ('OS-OBS', 'Story arcs and chains'),
         'S49': ('OS-POLITY', 'Attention and intervention'), 'S50': ('OS-CHAR', 'Office-holder competence, loyalty and ambition'),
         'S51': ('OS-POLITY', 'Regional policy templates'), 'A25': ('OS-AI', 'Exception thresholds and escalation'), 'A26': ('OS-AI', 'Mandate scorecards'),
         'D27': ('OS-DIPLO', 'Rivalries and personal memory'), 'U23': ('OS-UI', 'Council turn summary'), 'U24': ('OS-UI', 'Spectacle and change visualisation'),
         'X37': ('OS-OBS', 'Pacing director (selection only)'), 'X38': ('OS-CAMPAIGN', 'Goals at every timescale'), 'X39': ('OS-CAMPAIGN', 'Observer and sandbox modes')}

# 1. verify_all scripts
p = 'scripts/verify_all.sh'; s = rd(p); line = 'python3 design/creative/tools/check_creative.py design/creative design/registry'
a = '( cd design/cartography && python3 tools/verify_package.py && python3 tools/projection_eval.py )'
if line in s: report('verify_all.sh', 'ALREADY')
elif a in s: wr(p, s.replace(a, a + '\n' + line, 1)); report('verify_all.sh', 'APPLIED')
else: report('verify_all.sh', 'SKIPPED', 'cartography line not found')
p = 'scripts/verify_all.ps1'; s = rd(p); line = "python design/creative/tools/check_creative.py design/creative design/registry; if ($LASTEXITCODE -ne 0) { throw 'creative_check failed' }"
if 'check_creative.py' in s: report('verify_all.ps1', 'ALREADY')
else:
    i = s.find("foreach ($t in 'verify_package','projection_eval')")
    j = s.find('Pop-Location', i) if i >= 0 else -1
    if j >= 0: j += len('Pop-Location'); wr(p, s[:j] + '\n' + line + s[j:]); report('verify_all.ps1', 'APPLIED')
    else: report('verify_all.ps1', 'SKIPPED', 'cartography loop not found')

# 2. CLAUDE.md
p = 'CLAUDE.md'; s = rd(p); L = s.split('\n'); changed = []
def insert_after(prefix, text, key):
    global L
    if any(key in l for l in L): return
    k = [i for i, l in enumerate(L) if l.startswith(prefix)]
    if k: L.insert(k[0] + 1, text); changed.append(key)
    else: report('CLAUDE.md ' + key, 'SKIPPED', f'line starting {prefix!r} not found')
insert_after('- `design/cartography/`:', '- `design/creative/`: creative content (language seeds, culture and religion archetypes, personas, great works, event catalogue, dilemmas, story arcs, encyclopaedia) and its tools. Design data, not engine code.', '`design/creative/`')
insert_after('- Cartography (design-side):', '- Creative content: `python3 design/creative/tools/check_creative.py design/creative design/registry`. After any registry change, regenerate the encyclopaedia with `design/creative/tools/build_encyclopaedia.py` (usage in `design/creative/README.md`).', 'Creative content: `python3')
s = '\n'.join(L)
old = 'ADR-050 stays at 12:7 until the owner ratifies a projection (OD-22).'
if old in s: s = s.replace(old, 'ADR-050 is 12:7, with ALPMP re-derived for 12:7 in Pass 2 (OD-22, decided 30 Nov 2026).'); changed.append('ADR-050 rule')
rule10 = '10. **Creative content.** Use `design/creative/` when a job needs names, culture or religion data, personas, great works, event text, dilemmas, story arcs or encyclopaedia text. Story types and arcs never create simulation events. Dilemma options issue existing commands only. Follow the respect policy in Creative 02 section 6. Use British spelling. Play never requires a language model.'
if '10. **Creative content.**' in s and rule10 not in s:
    L = s.split('\n'); L = [rule10 if l.startswith('10. **Creative content.**') else l for l in L]; s = '\n'.join(L); changed.append('rule 10 refreshed')
elif '10. **Creative content.**' not in s:
    L = s.split('\n'); k = [i for i, l in enumerate(L) if l.startswith('9. **Content safety.**')]
    if k: L.insert(k[0] + 1, rule10); s = '\n'.join(L); changed.append('rule 10')
    else: report('CLAUDE.md rule 10', 'SKIPPED', 'rule 9 not found')
wr(p, s); report('CLAUDE.md', 'APPLIED' if changed else 'ALREADY', ', '.join(changed))

# 3. outstanding.yaml
p = 'design/registry/registries/outstanding.yaml'; s = rd(p); L = s.split('\n')
def last_od(L): return max(i for i, l in enumerate(L) if l.startswith('  - {id: OD-'))
if '{id: OD-25,' not in s:
    k = last_od(L); L[k + 1:k + 1] = OD_A.split('\n'); report('outstanding OD-25..32', 'APPLIED')
else:
    for new in OD_A.split('\n'):
        oid = re.search(r'id: (OD-\d+)', new).group(1)
        for i, l in enumerate(L):
            if l.startswith(f'  - {{id: {oid},'): L[i] = new
    report('outstanding OD-25..32', 'ALREADY', 'statuses refreshed')
for label, block in (('OD-33..40', OD_B), ('OD-41..46', OD_C), ('OD-47..50', OD_D)):
    added = 0
    for new in block.split('\n'):
        oid = re.search(r'id: (OD-\d+)', new).group(1)
        hit = [i for i, l in enumerate(L) if l.startswith(f'  - {{id: {oid},')]
        if hit: L[hit[0]] = new
        else: k = last_od(L); L.insert(k + 1, new); added += 1
    report('outstanding ' + label, 'APPLIED' if added else 'ALREADY', f'{added} added, others refreshed')
for label, block, key in (('spec items', SPEC, 'REL-SPEC-01'), ('spec items (evening)', SPEC_C, 'PERSONA-LEGAL-01'), ('spec items (night)', SPEC_D, 'UX-SPEC-01')):
    if not any(key in l for l in L):
        k = [i for i, l in enumerate(L) if l.startswith('specification_items:')][0]
        j = k + 1
        while j < len(L) and L[j].startswith('  - '): j += 1
        L[j:j] = block.split('\n'); report('outstanding ' + label, 'APPLIED')
    else: report('outstanding ' + label, 'ALREADY')
wr(p, '\n'.join(L)); yaml.safe_load(open(p))

# 4. state_ownership.yaml: new mechanics and counts
p = 'design/registry/registries/state_ownership.yaml'; so = yaml.safe_load(open(p)); s = rd(p)
missing = [m for m in INDEX if m not in so['mechanic_owner_index']]
if missing:
    block = ''.join(f'  {m}:\n    owner: {INDEX[m][0]}\n    basis: explicit\n    title: {INDEX[m][1]}\n' for m in missing)
    s = s.replace('mechanic_owner_index:\n', 'mechanic_owner_index:\n' + block, 1)
    so = yaml.safe_load(s)
    idx = so['mechanic_owner_index']
    from collections import Counter
    c = so['counts']; by = Counter(v['owner'] for v in idx.values()); basis = Counter(v['basis'] for v in idx.values())
    new_counts = {'mechanics': len(idx), 'explicit': basis.get('explicit', 0), 'derived': basis.get('derived', 0)}
    i = s.index('\ncounts:')
    head, tail = s[:i], s[i:]
    for k2, v2 in new_counts.items(): tail = re.sub(rf'(\n  {k2}: )\d+', rf'\g<1>{v2}', tail, count=1)
    for o, n in by.items(): tail = re.sub(rf'(\n    {re.escape(o)}: )\d+', rf'\g<1>{n}', tail, count=1)
    s = head + tail
    so2 = yaml.safe_load(s); assert so2['counts']['mechanics'] == len(so2['mechanic_owner_index'])
    wr(p, s); report('state_ownership.yaml', 'APPLIED', f"{len(missing)} mechanics; total {so2['counts']['mechanics']}")
else: report('state_ownership.yaml', 'ALREADY')

# 5. handover gate reads the count
p = 'design/registry/tools/handover_gate.py'; s = rd(p)
if 'total == 489' in s:
    s = s.replace('total == 489', "total == yaml.safe_load(open(os.path.join(ROOT, 'registries', 'state_ownership.yaml')))['counts']['mechanics']")
    wr(p, s); report('handover_gate.py', 'APPLIED')
else: report('handover_gate.py', 'ALREADY')

# 6. design docs
def append_once(p, text, marker):
    s = rd(p)
    if marker in s:
        i = s.index(marker); j = s.find('\n## ', i + len(marker))
        old = s[i:] if j < 0 else s[i:j + 1]
        new = text.rstrip('\n') + '\n' + ('' if j < 0 else '\n')
        if old.rstrip('\n') == text.rstrip('\n'): report(p + ' ' + marker[:40], 'ALREADY'); return
        wr(p, s[:i] + new + ('' if j < 0 else s[j + 1:])); report(p + ' ' + marker[:40], 'UPDATED'); return
    wr(p, s.rstrip('\n') + '\n\n' + text.rstrip('\n') + '\n'); report(p + ' ' + marker[:40], 'APPLIED')
append_once('design/docs/Mechanics.md', MECHANICS, '## Politico-religious order, identity and story arcs (30 Nov 2026)')
append_once('design/docs/Architectural_Decision_Registry.md', ADRS, '## ADR-090 to ADR-094 (30 Nov 2026)')
append_once('design/docs/Decision_Ledger.md', LEDGER_A, '## Owner decisions, 30 Nov 2026 (creative content)')
append_once('design/docs/Decision_Ledger.md', LEDGER_B, '## Owner decisions, 30 Nov 2026 (religious order, sovereignty, arcs, names)')
append_once('design/docs/Mechanics.md', MECH2, '## Player experience, delegation and pacing (30 Nov 2026)')
append_once('design/docs/Architectural_Decision_Registry.md', ADRS2, '## ADR-095 to ADR-097 (30 Nov 2026, night)')
append_once('design/docs/Decision_Ledger.md', LEDGER_C, '## Owner decisions, 30 Nov 2026 (evening: founding, personas, composite empires)')
append_once('design/docs/Decision_Ledger.md', LEDGER_D, '## Owner decisions, 30 Nov 2026 (night: player experience and delegation)')
print('apply_creative_30nov: done')
