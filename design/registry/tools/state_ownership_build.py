#!/usr/bin/env python3
"""Builds registries/state_ownership.yaml: the owner-system register (ADR-038) reconstructed from the whole corpus.

Sources: owner names attested in the master doc tabs and the Interface Architecture chart (owner_systems_read);
explicit 'Owner:' statements in the Mechanics tab; ADR-038, ADR-057, ADR-066; Doctrine 18.2 and 23.1.
The original draft 0.1.0 file is not recoverable (it lived in an earlier workspace); this is the rebuilt register.
Every mechanic (489) gets exactly one primary owner, or a declared non-state class.
"""
import json, os, re, sys
from collections import Counter, defaultdict
import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MECH_IDS = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/src/mech_ids.txt'
MECH_TXT = sys.argv[2] if len(sys.argv) > 2 else '/home/claude/src/mech_now.txt'

S = lambda **k: k
SYSTEMS = [
 S(id='OS-TIME', name='Time, clock and orders', layer='L0', status='attested',
   owns=['integer clock and calendar', 'turn and phase state', 'event queue (time-to-event schedule)', 'standing and pending orders, order revalidation queue', 'interruption and tempo state', 'RNG counter keys (ADR-006)'],
   writes_by='scheduler only; domain owners execute orders'),
 S(id='OS-TERRAIN', name='Geosphere and terrain', layer='L1', status='reconstructed',
   owns=['height field and bathymetry', 'tectonic plates and stress', 'soil profiles and erosion state', 'sea level and land ice', 'mineral deposits and their true extent (W11)', 'geological site properties (seismicity, foundation class)'],
   writes_by='world physics stage; extraction depletes deposits through OS-PROD extraction events',
   note='Owner name not attested in the surviving corpus; reconstructed because the geosphere variables (W1, W2, W4, W5, W11) have no other owner. Supersedes the TIDR pending tag for deposits.'),
 S(id='OS-CLIMATE', name='Climate and atmosphere', layer='L1', status='attested',
   owns=['hierarchical climate state (W29)', 'weather fields and seasons', 'greenhouse forcing and feedback', 'space weather', 'insolation and wind classes per cell'],
   writes_by='climate stage', note='Replaces TIDR PENDING-CLIMATE-OWNER.'),
 S(id='OS-HYDRO', name='Hydrology and water', layer='L1', status='attested',
   owns=['catchment water graph and river flows', 'groundwater and aquifers', 'water allocations and abstractions', 'transboundary water', 'water quality', 'hydro head per site'],
   writes_by='hydrology stage; abstractions booked by owners through allocation orders'),
 S(id='OS-HAZARD', name='Natural and technological hazards', layer='L1', status='attested',
   owns=['hazard events (disasters, accidents, black swans)', 'hazard, exposure and vulnerability fields', 'technology accident events (K14)'],
   writes_by='hazard stage', note='Replaces TIDR PENDING-HAZARD-OWNER.'),
 S(id='OS-ECOLOGY', name='Living biological order', layer='L1', status='attested',
   owns=['biological hierarchy and populations (W33)', 'heritable traits and generations (W34)', 'domestic and wild populations, including viable seed (ADR-069)', 'ecological networks, thresholds and memory', 'biomes, vegetation and fire', 'pathogen lineages (W38)', 'pollution in ecosystems and ecosystem services', 'genetic repositories and viability (R35)'],
   writes_by='ecology stage; harvest and breeding through recorded events'),
 S(id='OS-POP', name='Population', layer='L2', status='attested',
   owns=['population groups, cohorts and households', 'demography (births, deaths, ageing)', 'migration decisions', 'health and disease compartments (P27)', 'education attainment and occupation, competence holders and levels (K26, K49)', 'human ancestry layer (P39)', 'linguistic competence of populations'],
   writes_by='population stage'),
 S(id='OS-SETTLE', name='Settlements and built environment', layer='L2', status='attested',
   owns=['settlement identity and lifecycle', 'nested geography below the province', 'districts, buildings and land development', 'urban land consumption and planning', 'public services provision state', 'civil protection and waste services', 'development proposals'],
   writes_by='settlement stage; construction through R31 projects'),
 S(id='OS-PROD', name='Production and capability', layer='L2', status='attested',
   owns=['installed equipment and facilities, with capability states (R37)', 'stocks of materials, parts and products with quality bands (R36)', 'recipes in operation and the capacity chain (24.5)', 'operational capability and deployment states (K50, K51)', 'capital formation and depreciation', 'energy generation assets', 'service capacity of production-side services (R38)', 'military industry production'],
   writes_by='production stage; allocation by proportional rationing (ADR-080)'),
 S(id='OS-TRANSPORT', name='Networks and flows', layer='L2', status='attested',
   owns=['transport networks (roads, rail, canals, sea lanes, air) and their condition', 'logistics flows and stockpile movements', 'electricity transmission and distribution networks, grid state and cascades', 'telecommunication and data carriage networks', 'network service reservations (transport, grid, telecom)'],
   writes_by='network flow stage', note='Attested readers: WS-D6, WS-E4 (energy and utility networks) and WS-E5 (communications). Replaces TIDR PENDING-UTILITY-OWNER.'),
 S(id='OS-MARKET', name='Markets and prices', layer='L2', status='attested',
   owns=['markets, prices and clearing', 'trade nodes and routes economics', 'money supply and exchange regimes', 'inflation baskets and aggregates', 'labour markets and informal economy accounts', 'supply-chain contracts in force', 'vendor service and spares markets'],
   writes_by='market stage'),
 S(id='OS-LEDGER', name='Ledger of holdings, rights and balances', layer='L2', status='attested',
   owns=['balance sheets of every actor (banks, firms, states, households)', 'debts and credit lifecycle', 'property, contracts and rights relations (I19)', 'office powers and holdings as relations (ADR-064)', 'conservation ledgers (R26)', 'ownership versus control'],
   writes_by='ledger transactions only (double entry)'),
 S(id='OS-KNOW', name='Knowledge', layer='L3', status='attested',
   owns=['knowledge artifacts, claims, editions and copies (K40 to K43)', 'knowledge lifecycle states per actor (K44)', 'discovery hazard records and thresholds (K74, ADR-079)', 'theories, synthesis and peer review state', 'historiography layers and historical works (X16 to X24)', 'site knowledge and interpretations (K66, K68)'],
   writes_by='knowledge stage; discovery episodes'),
 S(id='OS-INFO', name='Actor information and belief', layer='L3', status='attested',
   owns=['what each actor observes and believes', 'intelligence estimates and contact knowledge', 'census and population knowledge', 'credibility and information properties', 'exploration knowledge of the map', 'information access modes'],
   writes_by='observation events; never writes truth'),
 S(id='OS-CULTURE', name='Culture, language and religion', layer='L3', status='attested',
   owns=['cultural identities and traits', 'religions and their bodies of belief', 'languages, varieties, profiles and drift', 'writing systems and scripts', 'literary traditions and canons', 'ideologies and philosophies', 'media and entertainment content economy'],
   writes_by='culture stage'),
 S(id='OS-POLITY', name='Polities, government and law', layer='L4', status='attested',
   owns=['government forms, legitimacy and authority requirements', 'constitutional order and legal layers (L1 to L10)', 'factions, approval and unrest', 'taxation, budgets and public finance decisions', 'policy (trade, borders, dual-use, language)', 'administrative reach and capacity', 'office records of polities (ADR-064)'],
   writes_by='political resolution stage'),
 S(id='OS-INST', name='Institutions', layer='L4', status='attested',
   owns=['institution entities, charters and lifecycles (I1 to I18)', 'research institutions, portfolios and competence (K22 to K39)', 'companies and corporate governance', 'education, health and civil-society institutions', 'heritage institutions and collections (I21, I22)', 'standards bodies and adopted standards (R39)', 'office records of institutions (ADR-064)'],
   writes_by='institution stage'),
 S(id='OS-DIPLO', name='Diplomacy and international order', layer='L4', status='attested',
   owns=['opinion, trust and reputation between actors', 'treaties and their lifecycle', 'imperial and subject structures', 'international bodies and governance', 'covert operations state', 'territorial claims', 'aid and development programmes'],
   writes_by='diplomacy stage'),
 S(id='OS-MIL', name='Military', layer='L4', status='attested',
   owns=['forces, hierarchy, morale and readiness', 'campaigns, operations, sieges and occupation', 'military personnel and equipment lifecycle', 'doctrine and military learning', 'deterrence and escalation state'],
   writes_by='military resolution stage'),
 S(id='OS-ENTITY', name='Civilisation entities', layer='L4', status='attested',
   owns=['entity model, forms and subject status', 'fission, fusion and collapse state', 'entity traits and inheritance', 'civilisation lineage network nodes'],
   writes_by='entity transformation events'),
 S(id='OS-CHAR', name='Characters and families', layer='L4', status='attested',
   owns=['characters, leaders and their attributes', 'families and dynasties', 'acting capacity, workload and staff'],
   writes_by='character stage'),
 S(id='OS-PROJ', name='Projects', layer='L4', status='attested',
   owns=['national, joint and special projects', 'Grand Projects including FTL (X4)', 'survey and excavation projects (K67)', 'space programmes (SP1 to SP5)'],
   writes_by='project stage'),
 S(id='OS-IDENT', name='Identity and geometry', layer='L0', status='attested',
   owns=['permanent identities of every object', 'geometry identities (borders, parcels, districts)', 'universal lineage index (A23)'],
   writes_by='identity service; append-only'),
 S(id='OS-EVENT', name='Event history', layer='L5', status='attested',
   owns=['history log and chronicle', 'event identity and causal attribution', 'story-engine selections'],
   writes_by='append-only from every owner'),
 S(id='OS-OBS', name='Observation, scoring and analysis', layer='L5', status='attested',
   owns=['scores and assessments', 'statistics and forecasts', 'counterfactual and replay views', 'player career record'],
   writes_by='derived; writes no world variable'),
 S(id='OS-RECORD', name='Surviving material record', layer='L1', status='approved',
   owns=['material record and site formation (W30)', 'stratigraphic context graph (W31)', 'taphonomy and preservation (W32)', 'physical changes from excavation'],
   writes_by='record stage; OD-1 approved 27 Nov 2026'),
 S(id='OS-CAMPAIGN', name='Campaign controller', layer='L5', status='approved',
   owns=['campaign configuration and manifest', 'progress, objectives and assessments', 'branching and continuation records', 'authoring transactions and rule-parameter overrides'],
   writes_by='controller only; writes no world variable (ADR-057, OD-1)'),
 S(id='OS-AI', name='AI controllers', layer='L5', status='attested',
   owns=['AI objectives, horizons and plans', 'AI personalities', 'delegation mandates', 'controller assignment of actors'],
   writes_by='issues orders through OS-TIME only'),
 S(id='OS-UI', name='Interface state', layer='L5', status='attested',
   owns=['navigation, selection, layers and views', 'UI context and preferences'],
   writes_by='owns nothing authoritative'),
]

NON_STATE = {'ENGINE': 'engine property, no owned variables', 'STATIC': 'static content or registry, no live state',
             'DERIVED': 'derived view computed from owners'}

def rule(i):
    p = re.match(r'[A-Z]+', i).group(); n = int(re.search(r'\d+', i).group())
    R = lambda *ids: i in ids
    if p == 'T':
        return {6: 'OS-EVENT', 7: 'OS-AI'}.get(n, 'OS-TIME')
    if p == 'W':
        if n in (1, 2, 4, 5, 11): return 'OS-TERRAIN'
        if n in (3, 24, 26): return 'OS-HYDRO'
        if n in (6, 7, 25, 29): return 'OS-CLIMATE'
        if n in (10, 27): return 'OS-HAZARD'
        if n == 23: return 'OS-POP'
        if n in (30, 31, 32): return 'OS-RECORD'
        return 'OS-ECOLOGY'
    if p == 'P':
        if n in (13, 40, 41, 42): return 'OS-CULTURE'
        if n in (17, 18): return 'OS-TRANSPORT'
        if n == 19: return 'OS-INST'
        if n == 24: return 'OS-LEDGER'
        if n == 37: return 'OS-INFO'
        if n in (1, 2, 3, 4, 11, 12, 23, 25, 26, 27, 28, 30, 31, 39): return 'OS-POP'
        return 'OS-SETTLE'
    if p == 'R':
        if n in (7, 11, 24, 30): return 'OS-TRANSPORT'
        if n == 9: return 'OS-ECOLOGY'
        if n in (16, 19): return 'OS-HYDRO'
        if n == 22: return 'OS-MARKET'
        if n in (23, 39): return 'OS-INST'
        if n in (26, 29): return 'OS-LEDGER'
        if n in (34, 35): return 'OS-ECOLOGY'
        return 'OS-PROD'
    if p == 'K':
        if n in (5, 11, 12) or 22 <= n <= 39: return 'OS-INST'
        if n == 6 or n == 13: return 'OS-POLITY'
        if n == 8 or n == 59: return 'OS-DIPLO'
        if n == 14: return 'OS-HAZARD'
        if n in (15, 50, 51): return 'OS-PROD'
        if n in (63, 64): return 'OS-INFO'
        if n == 67: return 'OS-PROJ'
        if n in (71, 73): return 'OS-CULTURE'
        if n in (75, 76): return 'DERIVED'
        return 'OS-KNOW'
    if p == 'E':
        if n in (6, 7, 16, 17, 19, 29, 37, 38): return 'OS-LEDGER'
        if n == 8: return 'OS-INST'
        if n in (10, 11, 21, 30): return 'OS-POLITY'
        if n == 12: return 'OS-CULTURE'
        if n == 13: return 'OS-TRANSPORT'
        if n == 23: return 'OS-DIPLO'
        return 'OS-MARKET'
    if p == 'S':
        if n in (5, 6, 38, 40): return 'OS-CHAR'
        if n in (3, 4, 9, 10, 17, 18, 19, 21, 24, 25, 41): return 'OS-CULTURE'
        if n in (11, 12): return 'OS-INST'
        if n == 20: return 'OS-INFO'
        if n == 22: return 'OS-POP'
        if n == 36: return 'OS-LEDGER'
        if n == 37: return 'OS-TIME'
        return 'OS-POLITY'
    if p == 'N':
        if n in (3, 4): return 'OS-CULTURE'
        if n in (7, 8): return 'OS-PROJ'
        if n == 9: return 'OS-IDENT'
        if n == 11: return 'OS-POP'
        if n == 12: return 'OS-POLITY'
        if n in (13, 15): return 'OS-INFO'
        if n == 14: return 'OS-UI'
        if n == 18: return 'OS-OBS'
        return 'OS-ENTITY'
    if p == 'D':
        if n in (1, 21): return 'OS-INFO'
        if n in (12, 23): return 'OS-AI'
        if n == 17: return 'OS-POLITY'
        return 'OS-DIPLO'
    if p == 'M':
        if n in (10, 17): return 'OS-PROD'
        if n == 14: return 'OS-MARKET'
        if n in (16, 39): return 'OS-POLITY'
        if n == 18: return 'OS-DIPLO'
        if n == 28: return 'OS-AI'
        if n == 32: return 'OS-INFO'
        return 'OS-MIL'
    if p == 'X':
        if n in (1, 2, 10): return 'OS-EVENT'
        if n in (3, 4, 5, 28): return 'OS-PROJ'
        if n in (6, 11, 12, 13, 14, 15, 29): return 'OS-OBS'
        if n == 7 or 30 <= n <= 35: return 'OS-CAMPAIGN'
        if n == 8: return 'OS-HAZARD'
        if n == 9: return 'OS-RECORD'
        if 16 <= n <= 24: return 'OS-KNOW'
        return 'OS-UI'
    if p == 'A':
        if n in (1, 13, 16, 17): return 'OS-AI'
        if n == 4: return 'OS-OBS'
        if n == 14: return 'OS-INFO'
        if n == 15: return 'OS-KNOW'
        if n in (18, 19, 22): return 'OS-CAMPAIGN'
        if n == 23: return 'OS-IDENT'
        if n in (6, 21, 24): return 'STATIC'
        if n == 10: return 'OS-CAMPAIGN'
        return 'ENGINE'
    if p == 'U': return 'OS-UI'
    if p == 'L': return 'OS-KNOW' if n == 7 else 'OS-POLITY'
    if p == 'I':
        if n == 19: return 'OS-LEDGER'
        if n == 20: return 'OS-SETTLE'
        return 'OS-INST'
    if p == 'SP': return 'OS-PROJ'
    raise ValueError(i)

def main():
    ids = [l.split(':')[0] for l in open(MECH_IDS).read().split('\n') if l]
    ids = [i for i in ids if i != 'SP1'] + [f'SP{k}' for k in range(1, 6)]
    titles = dict(l.split(':', 1) for l in open(MECH_IDS).read().split('\n') if l)
    t = open(MECH_TXT).read()
    explicit = {}
    for m in re.finditer(r'^\[[^\]]*\]\s*- \*?\*?([A-Z]{1,2}\d+)\b.*?Owner[s]?:\s*([^.]*)\.', t, re.M):
        toks = re.findall(r'OS-[A-Z]+', m.group(2))
        if toks: explicit[m.group(1)] = (toks[0], m.group(2).strip())
    known = {s['id'] for s in SYSTEMS}
    index, conflicts = {}, []
    for i in ids:
        r = rule(i)
        if i in explicit:
            e = explicit[i][0]
            if e not in known: raise SystemExit(f'unknown explicit owner {e} for {i}')
            if e != r: conflicts.append((i, r, e, explicit[i][1]))
            index[i] = {'owner': e, 'basis': 'explicit', 'statement': explicit[i][1]}
        else:
            index[i] = {'owner': r, 'basis': 'derived'}
    assert len(index) == 489, len(index)
    per = defaultdict(list)
    for i, v in index.items(): per[v['owner']].append(i)
    out = {'schema': 'atlasiv.state_ownership/0.2.0', 'date': '2026-11-27',
           'status': 'rebuilt; owner names attested where marked; derived mechanic assignments need Pass 2b review',
           'provenance': ['Draft 0.1.0 of this file (28 owner systems, ADR-038) lived in an earlier workspace and is not recoverable from any artifact, doc tab or share link available here.',
                          '26 of its 28 names survive in the corpus (doc tabs and the Interface Architecture chart); OS-CAMPAIGN and OS-RECORD were approved on 27 Nov 2026 (OD-1).',
                          'One state family, the geosphere, has no surviving owner: OS-TERRAIN is reconstructed for it. No other unowned state family exists, so the second unrecovered draft name has no remaining scope.',
                          'Total: 29 owner systems. ADR-038 and the Ledger count of 30 are amended to 29 (proposed ADR-084).'],
           'rules': ['Every authoritative variable has exactly one owner system.', 'Other systems change it only through declared events, orders or ledger transactions.',
                     'Knowledge (OS-KNOW), actor belief (OS-INFO) and capability (OS-PROD) are separate owners.', 'OS-UI, OS-OBS and OS-CAMPAIGN write no world variable.'],
           'non_state_classes': NON_STATE, 'owner_systems': [], 'mechanic_owner_index': {}, 'explicit_vs_rule_differences': []}
    for s in SYSTEMS:
        d = dict(s); d['primary_mechanics'] = sorted(per.get(s['id'], []), key=lambda x: (re.match('[A-Z]+', x).group(), int(re.search(r'\d+', x).group())))
        d['mechanic_count'] = len(d['primary_mechanics']); out['owner_systems'].append(d)
    for i in sorted(index, key=lambda x: (re.match('[A-Z]+', x).group(), int(re.search(r'\d+', x).group()))):
        v = index[i]; v['title'] = titles.get(i, {'SP2':'Satellite services','SP3':'Debris and space law','SP4':'Planetary defense','SP5':'Space-derived Earth economy','SP1':'Launch and orbit'}.get(i, ''))
        out['mechanic_owner_index'][i] = v
    for i, r, e, st in conflicts: out['explicit_vs_rule_differences'].append({'mechanic': i, 'rule': r, 'explicit': e, 'statement': st})
    out['counts'] = {'owner_systems': len(SYSTEMS), 'mechanics': len(index), 'explicit': sum(1 for v in index.values() if v['basis'] == 'explicit'),
                     'derived': sum(1 for v in index.values() if v['basis'] == 'derived'),
                     'by_owner': dict(sorted(Counter(v['owner'] for v in index.values()).items()))}
    os.makedirs(os.path.join(ROOT, 'registries'), exist_ok=True)
    yaml.safe_dump(out, open(os.path.join(ROOT, 'registries', 'state_ownership.yaml'), 'w', encoding='utf-8', newline='\n'), sort_keys=False, allow_unicode=True, width=140)
    print(json.dumps(out['counts'], indent=0)); print('differences', len(conflicts))
    for c in conflicts: print(c[:3])
    empty = [s['id'] for s in SYSTEMS if not per.get(s['id'])]
    print('systems without primary mechanics:', empty)

if __name__ == '__main__': main()
