"""Cross-specification validator for the Phase 0 engineering specifications (WP 1D).
Validates specs/phase0/*.yaml against each other, the owner register and the TIDR registry; generates the data dictionary,
interaction matrix, dependency SCC report and mechanic traceability. Exit 1 on any error. Static checks only: no runtime claims."""
import csv, json, os, re, sys
from collections import Counter, defaultdict
import yaml
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = os.path.join(ROOT, 'specs', 'phase0'); B = os.path.join(ROOT, 'build'); D = os.path.join(ROOT, 'docs', 'phase0')
os.makedirs(B, exist_ok=True); os.makedirs(D, exist_ok=True)
L = lambda n: yaml.safe_load(open(os.path.join(S, n), encoding='utf-8'))
man, amcr, ws, ix, cm, ev, inv, fx = (L(x) for x in ('manifest.yaml', 'amcr.yaml', 'world_state.yaml', 'interactions.yaml', 'commands.yaml', 'events.yaml', 'invariants.yaml', 'fixtures.yaml'))
so = yaml.safe_load(open(os.path.join(ROOT, 'registries', 'state_ownership.yaml'), encoding='utf-8'))
tidr_path = os.path.join(B, 'tidr_registry.json')
tidr = json.load(open(tidr_path, encoding='utf-8')) if os.path.exists(tidr_path) else None
errors, warnings = [], []
err = errors.append; warn = warnings.append
OWNERS = {o['id'] for o in so['owner_systems']}
NONSTATE = {'ENGINE', 'STATIC', 'DERIVED'}
CAT = {'F': 'fact', 'E': 'estimate', 'D': 'definition_ref', 'V': 'derived', 'P': 'process_variable', 'C': 'cache', 'X': 'forecast', 'K': 'commitment', 'H': 'history'}
PRES = {'R': 'required', 'C': 'conditional', 'O': 'optional'}
UPD = {'E': 'transaction_or_event', 'T': 'turn_end_stage', 'P': 'phase_stage', 'N': 'creation_only'}
VIS = {'O': 'objective (OS-INFO projection for actors)', 'A': 'public', 'P': 'privileged'}
PER = {'R': 'replay_critical', 'S': 'significant_history', 'A': 'aggregated', 'D': 'derived_rebuildable'}
UNITS = set(man['units']) | {'-'}
ENTS = set(ws['entities'])

# ---------- 1A world state: fields
fields = {}
def parse(fid, spec, ent, ent_owner):
    p = spec.split('|')
    if len(p) != 9: err(f'{fid}: field spec has {len(p)} parts'); return
    o, c, t, u, dom, pr, up, vi, pe = p
    owner = ent_owner if o == '-' else o
    if owner not in OWNERS: err(f'{fid}: unknown owner {owner}')
    for code, table, nm in ((c, CAT, 'category'), (pr, PRES, 'presence'), (up, UPD, 'update'), (vi, VIS, 'visibility'), (pe, PER, 'persistence')):
        if code not in table: err(f'{fid}: bad {nm} code {code}')
    if u not in UNITS: err(f'{fid}: unit {u} not in unit dictionary')
    for ref in re.findall(r'(?:ref|set):(ENT-[A-Z_]+)', t):
        if ref not in ENTS: err(f'{fid}: reference to unknown entity {ref}')
    if c in ('C', 'X', 'V') and pe == 'R': warn(f'{fid}: derived/cache/forecast field marked replay-critical')
    if fid in fields: err(f'duplicate field id {fid}')
    fields[fid] = {'id': fid, 'entity': ent, 'owner': owner, 'category': CAT.get(c), 'type': t, 'unit': u, 'domain': dom, 'presence': PRES.get(pr),
                   'update': UPD.get(up), 'visibility': VIS.get(vi), 'persistence': PER.get(pe), 'writers': set()}
for fid, spec in ws['common_header'].items(): parse(fid, spec, 'COMMON', 'OS-IDENT')
for ent, e in ws['entities'].items():
    if e['owner'] not in OWNERS: err(f'{ent}: unknown owner {e["owner"]}')
    for fid, spec in e['fields'].items(): parse(fid, spec, ent, e['owner'])
owners_with_entities = {e['owner'] for e in ws['entities'].values()}
for o in OWNERS - owners_with_entities: err(f'owner {o} has no entity in the world-state schema')
for r in ws['relationships']:
    if r['owner'] not in OWNERS: err(f'{r["id"]}: unknown owner')
    for side in ('from', 'to'):
        v = r[side]; vs = v if isinstance(v, list) else [v]
        for x in vs:
            if x != 'same' and x not in ENTS: err(f'{r["id"]}: unknown entity {x}')
def field_ok(f, ctx):
    if f.startswith('all') or f == 'f.branch': return True
    if f not in fields: err(f'{ctx}: unknown field {f}'); return False
    return True

# ---------- 1B interactions
stages = ix['stages']; ostages = ix['owner_stages']
for o in OWNERS:
    if o not in ostages: err(f'owner {o} has no scheduling stage')
edge_by_pair = defaultdict(list)
for e in ix['edges']:
    ctx = e['id']
    for k in ('src', 'dst'):
        if e[k] not in OWNERS: err(f'{ctx}: unknown {k} {e[k]}')
    if e['type'] not in ix['types']: err(f'{ctx}: unknown type {e["type"]}')
    if e['stage'] not in stages: err(f'{ctx}: unknown stage {e["stage"]}')
    if e['status'] not in ('specified', 'deferred_model', 'unresolved'): err(f'{ctx}: bad status')
    if not re.match(r'Pass \d+[a-e]?|Gate \d', str(e.get('pass', ''))): err(f'{ctx}: closure pass missing')
    for f in e.get('reads') or []: field_ok(f, ctx)
    for wowner, fl in (e.get('writes') or {}).items():
        if wowner not in (e['src'], e['dst']): err(f'{ctx}: writer {wowner} is neither source nor recipient')
        for f in fl:
            if field_ok(f, ctx):
                if fields[f]['owner'] != wowner: err(f'{ctx}: {wowner} writes {f} owned by {fields[f]["owner"]} (uncontrolled cross-owner write)')
                fields[f]['writers'].add(ctx)
        if e['stage'] not in ostages.get(wowner, []) and not e['stage'].startswith('P') and e.get('transaction') != 'atomic': warn(f'{ctx}: writer {wowner} applies writes at {e["stage"]}, outside its registered stages {ostages.get(wowner)}')
    if e['status'] == 'deferred_model' and not e.get('model'): err(f'{ctx}: deferred without a named model')
    edge_by_pair[(e['src'], e['dst'])].append(e)

# ---------- 1C commands and events
EVENTS = set(ev['events'])
cmd_events = set()
for cid, v in cm['commands'].items():
    fam, actors, auth, power, target, params, exe, stage, mode, writes, conflict, evs, pss = v
    if exe not in OWNERS: err(f'{cid}: unknown executing owner {exe}')
    if stage not in stages: err(f'{cid}: unknown stage {stage}')
    if auth not in ('N', 'U', 'R', 'D'): err(f'{cid}: bad authority class')
    if mode not in ('I', 'P', 'O'): err(f'{cid}: bad execution mode')
    if not set(actors.split()) <= {'P', 'A', 'S', 'C'}: err(f'{cid}: bad actors')
    if auth in ('R', 'D') and 'C' not in actors.split(): err(f'{cid}: privileged command available to non-creator')
    if target != 'any' and target not in ENTS and not target.startswith('REL-'): err(f'{cid}: unknown target {target}')
    for f in writes:
        if field_ok(f, cid):
            fo = fields[f]['owner']
            if fo != exe and not edge_by_pair.get((exe, fo)) and not edge_by_pair.get((fo, exe)):
                err(f'{cid}: writes {f} owned by {fo} with no interaction contract between {exe} and {fo}')
            fields[f]['writers'].add(cid)
    if not evs and cid != 'CMD-DEBUG-INSPECT': err(f'{cid}: no outcome event')
    for x in evs:
        if x not in EVENTS: err(f'{cid}: unknown event {x}')
        cmd_events.add(x)
for p in cm['autonomous_processes']:
    if p['owner'] not in OWNERS: err(f'{p["id"]}: unknown owner')
    if p['stage'] not in stages: err(f'{p["id"]}: unknown stage')
    for f in p.get('writes', []):
        if field_ok(f, p['id']):
            if fields[f]['owner'] != p['owner']: err(f'{p["id"]}: process writes {f} owned by {fields[f]["owner"]}')
            fields[f]['writers'].add(p['id'])
    for x in p['events']:
        if x not in EVENTS: err(f'{p["id"]}: unknown event {x}')
        cmd_events.add(x)
for x, e in ev['events'].items():
    if e['producer'] not in OWNERS: err(f'{x}: unknown producer')
    if x not in cmd_events and x != 'EV-PROJ-DEMONSTRATION': warn(f'{x}: event has no command or process cause')
# processes are legitimate writers of their own owner's process/fact fields
proc_owner = {p['owner'] for p in cm['autonomous_processes']}
for f, d in fields.items():
    if d['owner'] in proc_owner and d['update'] in ('turn_end_stage',) and not d['writers']: d['writers'].add('process:' + d['owner'])

# ---------- 1D invariants and fixtures
for iid, i in inv['invariants'].items():
    for f in i['fields']: field_ok(f, iid)
    for o in i['owners']:
        if o not in OWNERS | NONSTATE: err(f'{iid}: unknown owner {o}')
    if i['kind'] not in ('exact', 'bounded', 'semantic'): err(f'{iid}: bad kind')
    if i['kind'] == 'bounded' and 'tolerance' not in i: err(f'{iid}: bounded invariant without tolerance')
def ration(avail, reqs, key):
    out = {}; left = avail
    for prio in sorted({r['priority'] for r in reqs}):
        cls = [r for r in reqs if r['priority'] == prio]; tot = sum(r[key] for r in cls)
        if tot <= left:
            for r in cls: out[r['id']] = r[key]
            left -= tot; continue
        base = {r['id']: left * r[key] // tot for r in cls}
        rem = sorted(cls, key=lambda r: (-(left * r[key] % tot), r['id']))
        for r in rem[:left - sum(base.values())]: base[r['id']] += 1
        out.update(base); left = 0
    return out
fx_results = []
a = fx['worked_examples']['FX0-ALLOC']
for key in ('steel_t', 'labour_ph', 'network_MW'):
    got = ration(a['available'][key], a['requests'], key)
    ok = all(got[r] == a['expected'][r][key] for r in got) and sum(got.values()) <= a['available'][key]
    fx_results.append(('FX0-ALLOC', key, got, ok))
sale = fx['worked_examples']['FX0-SALE']
ok = sale['buyer_balance'] - sale['price'] == sale['expected']['buyer_balance'] and sale['failure_case']['buyer_balance'] < sale['price']
fx_results.append(('FX0-SALE', 'atomic settlement arithmetic and rejection precondition', None, ok))
it = fx['worked_examples']['FX0-INTERRUPT']
fx_results.append(('FX0-INTERRUPT', 'sunk work preserved, no refund', None, it['expected']['work_done_ph'] == it['work_done_before_suspension_ph'] and it['expected']['materials_refunded_t'] == 0))
ap = fx['worked_examples']['FX0-APPROVAL']
fx_results.append(('FX0-APPROVAL', 'majority and consent', None, (ap['votes']['council'].count('yes') * 2 > len(ap['votes']['council']) and ap['votes']['ministry'] == 'yes') == (ap['expected'] == 'approved')))
for fid, k, got, ok in fx_results:
    if not ok: err(f'{fid} {k}: expected values not reproduced ({got})')
cmd_ids, edge_ids, inv_ids = set(cm['commands']), {e['id'] for e in ix['edges']}, set(inv['invariants'])
for vid, v in fx['vertical_slices'].items():
    for o in v['owners']:
        if o not in OWNERS: err(f'{vid}: unknown owner {o}')
    for c in v['commands']:
        if c not in cmd_ids: err(f'{vid}: unknown command {c}')
    for e in v['edges']:
        if e not in edge_ids: err(f'{vid}: unknown edge {e}')
    for i in v['invariants']:
        if i not in inv_ids: err(f'{vid}: unknown invariant {i}')
    for r in v['recipes']:
        if tidr and r not in tidr['recipes']: err(f'{vid}: unknown recipe {r}')
for a_ in fx['adversarial']:
    g = a_['guard'].split()[0]
    if g.startswith('INV-') and g not in inv_ids: err(f'{a_["id"]}: unknown invariant {g}')

# ---------- reverse audit: every mutable authoritative field has a writer
no_writer = sorted(f for f, d in fields.items() if d['category'] in ('fact', 'commitment', 'process_variable', 'estimate') and d['update'] != 'creation_only' and not d['writers'] and d['entity'] != 'COMMON')
for f in no_writer: warn(f'reverse audit: {f} ({fields[f]["owner"]}) has no registered writer (command, contract or process)')

# ---------- dependency graph and SCCs over owners
adj = defaultdict(set)
for e in ix['edges']: adj[e['src']].add(e['dst'])
idx, low, st, onst, sccs, cnt = {}, {}, [], set(), [], [0]
sys.setrecursionlimit(10000)
def strong(v):
    idx[v] = low[v] = cnt[0]; cnt[0] += 1; st.append(v); onst.add(v)
    for w in sorted(adj[v]):
        if w not in idx: strong(w); low[v] = min(low[v], low[w])
        elif w in onst: low[v] = min(low[v], idx[w])
    if low[v] == idx[v]:
        comp = []
        while True:
            w = st.pop(); onst.discard(w); comp.append(w)
            if w == v: break
        if len(comp) > 1: sccs.append(sorted(comp))
for v in sorted(OWNERS):
    if v not in idx: strong(v)
scc_report = []
for comp in sccs:
    inner = [e for e in ix['edges'] if e['src'] in comp and e['dst'] in comp and e['src'] != e['dst']]
    backward = [e['id'] for e in inner if stages[e['stage']]['i'] < min(stages[s]['i'] for s in ostages[e['src']])]
    declared = [e['id'] for e in inner if e.get('coupling')]
    scc_report.append({'owners': comp, 'edges': len(inner), 'declared_coupling_resolution': declared, 'lagged_by_stage_order': backward,
                       'needs_pass3_solver_choice': [e['id'] for e in inner if e['status'] == 'deferred_model' and 'E4' == e['stage']]})

# ---------- mechanic traceability (directive s46)
index = so['mechanic_owner_index']
ent_by_owner = defaultdict(list)
for ent, e in ws['entities'].items(): ent_by_owner[e['owner']].append(ent)
edges_by_owner = defaultdict(set); cmds_by_owner = defaultdict(set); inv_by_owner = defaultdict(set); ev_by_owner = defaultdict(set)
for e in ix['edges']: edges_by_owner[e['src']].add(e['id']); edges_by_owner[e['dst']].add(e['id'])
for cid, v in cm['commands'].items(): cmds_by_owner[v[6]].add(cid)
for p in cm['autonomous_processes']: cmds_by_owner[p['owner']].add(p['id'])
for iid, i in inv['invariants'].items():
    for o in i['owners']: inv_by_owner[o].add(iid)
for x, e in ev['events'].items(): ev_by_owner[e['producer']].add(x)
PASS_OF = {'OS-TIME': 'Pass 1', 'OS-IDENT': 'Pass 2', 'OS-CAMPAIGN': 'Pass 2', 'OS-INFO': 'Pass 2', 'OS-EVENT': 'Pass 6', 'OS-OBS': 'Pass 7e', 'OS-RECORD': 'Pass 6',
           'OS-POP': 'Pass 4', 'OS-SETTLE': 'Pass 4', 'OS-HYDRO': 'Pass 4', 'OS-ECOLOGY': 'Pass 4', 'OS-CLIMATE': 'Pass 7d', 'OS-TERRAIN': 'Pass 2', 'OS-HAZARD': 'Pass 3',
           'OS-PROD': 'Pass 3', 'OS-TRANSPORT': 'Pass 3', 'OS-PROJ': 'Pass 5', 'OS-MARKET': 'Pass 7b', 'OS-LEDGER': 'Pass 3', 'OS-KNOW': 'Pass 7a', 'OS-CULTURE': 'Pass 7a',
           'OS-POLITY': 'Pass 5', 'OS-INST': 'Pass 5', 'OS-DIPLO': 'Pass 5', 'OS-MIL': 'Pass 7c', 'OS-ENTITY': 'Pass 5', 'OS-CHAR': 'Pass 5', 'OS-AI': 'Pass 5', 'OS-UI': 'Pass 10',
           'ENGINE': 'Pass 1', 'STATIC': 'Pass 2', 'DERIVED': 'Pass 6'}
trace = []
for mid in sorted(index, key=lambda k: (re.sub(r'\d', '', k), int(re.sub(r'\D', '', k) or 0))):
    m = index[mid]; owner = m['owner']; title = m.get('title', '')
    tl = title.lower()
    linked = [ent for ent in ent_by_owner.get(owner, []) if any(kw in tl for kw in ws['entities'][ent].get('keywords', []))]
    if owner in NONSTATE: status = 'engine_or_static'
    elif linked: status = 'entity_linked'
    elif ent_by_owner.get(owner): status = 'owner_linked'
    else: status = 'unlinked'
    trace.append({'mechanic': mid, 'title': title, 'owner': owner, 'owner_basis': m.get('basis'), 'entities': linked or ent_by_owner.get(owner, [])[:3],
                  'link_status': status, 'interactions': len(edges_by_owner.get(owner, ())), 'commands_or_processes': len(cmds_by_owner.get(owner, ())),
                  'events': len(ev_by_owner.get(owner, ())), 'invariants': len(inv_by_owner.get(owner, ())), 'implementation_pass': PASS_OF.get(owner, 'unassigned'),
                  'calibration': 'uncalibrated', 'implementation': 'not implemented'})
tcount = Counter(t['link_status'] for t in trace)
for t in trace:
    if t['link_status'] == 'unlinked': err(f'traceability: {t["mechanic"]} has no entity for owner {t["owner"]}')

# ---------- outputs
with open(os.path.join(B, 'traceability.csv'), 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=list(trace[0]), lineterminator='\n'); w.writeheader()
    for t in trace: w.writerow({**t, 'entities': ' '.join(t['entities'])})
with open(os.path.join(B, 'data_dictionary.csv'), 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f, lineterminator='\n'); w.writerow(['field', 'entity', 'owner', 'category', 'type', 'unit', 'domain', 'presence', 'update', 'visibility', 'persistence', 'writers'])
    for fid, d in sorted(fields.items()):
        w.writerow([fid, d['entity'], d['owner'], d['category'], d['type'], d['unit'], d['domain'], d['presence'], d['update'], d['visibility'], d['persistence'], ' '.join(sorted(d['writers']))])
with open(os.path.join(D, 'data_dictionary.md'), 'w', encoding='utf-8', newline='\n') as f:
    f.write('# World-State data dictionary (generated)\n\nGenerated by tools/phase0_validate.py from specs/phase0/world_state.yaml. Absence means unknown, never zero.\n\n')
    for ent, e in ws['entities'].items():
        f.write(f'## {ent} — owner {e["owner"]}, representation {e["rep"]}, key {e["key"]}\n\n')
        if e.get('lifecycle'): f.write('Lifecycle: ' + ' → '.join(e['lifecycle']) + '\n\n')
        f.write('| Field | Owner | Category | Type | Unit | Domain | Presence | Update | Visibility | Persistence | Writers |\n|---|---|---|---|---|---|---|---|---|---|---|\n')
        for fid in e['fields']:
            d = fields[fid]
            f.write(f'| `{fid}` | {d["owner"]} | {d["category"]} | `{d["type"]}` | {d["unit"]} | {d["domain"]} | {d["presence"]} | {d["update"]} | {d["visibility"]} | {d["persistence"]} | {", ".join(sorted(d["writers"])) or "—"} |\n')
        f.write('\n')
owners_sorted = sorted(OWNERS)
with open(os.path.join(D, 'interaction_matrix.md'), 'w', encoding='utf-8', newline='\n') as f:
    f.write('# Directed System Interaction Matrix (generated)\n\nRows are sources, columns recipients. Cells list interaction types with edge counts; drill down by edge id in specs/phase0/interactions.yaml. Empty cell: no direct interaction registered (indirect dependency only via listed edges).\n\n')
    short = {o: o.replace('OS-', '') for o in owners_sorted}
    f.write('| src \\ dst | ' + ' | '.join(short[o] for o in owners_sorted) + ' |\n|' + '---|' * (len(owners_sorted) + 1) + '\n')
    for s_ in owners_sorted:
        cells = []
        for d_ in owners_sorted:
            es = edge_by_pair.get((s_, d_), [])
            cells.append(','.join(f'{t}{n if n > 1 else ""}' for t, n in sorted(Counter(e['type'] for e in es).items())) if es else '')
        f.write(f'| **{short[s_]}** | ' + ' | '.join(cells) + ' |\n')
    f.write('\n## Edges\n\n| Edge | Source → recipient | Type | Stage | Status | Closure |\n|---|---|---|---|---|---|\n')
    for e in ix['edges']: f.write(f'| {e["id"]} | {e["src"]} → {e["dst"]} | {e["type"]} | {e["stage"]} | {e["status"]} | {e["pass"]} |\n')
    f.write('\n## Strongly connected owner groups and declared resolution\n\n')
    for r in scc_report: f.write(f'- {", ".join(r["owners"])}: {r["edges"]} internal edges; declared coupling resolution on {", ".join(r["declared_coupling_resolution"]) or "none"}; Pass 3 solver choice needed for {", ".join(r["needs_pass3_solver_choice"]) or "none"}\n')
with open(os.path.join(D, 'traceability_summary.md'), 'w', encoding='utf-8', newline='\n') as f:
    f.write('# Mechanic traceability summary (generated)\n\nFull matrix: build/traceability.csv (one row per registered mechanic).\n\n')
    f.write(f'Mechanics: {len(trace)}. Link status: {dict(tcount)}.\n\n')
    f.write('- **entity_linked**: the mechanic title matches a keyword of an entity owned by its owner.\n- **owner_linked**: its owner has schema entities, contracts, commands and invariants, but no field-level link is recorded yet (field-level mapping is Pass 2b work).\n- **engine_or_static**: owned by ENGINE, STATIC or DERIVED classes.\n\nNo mechanic is implemented or calibrated; columns say so explicitly.\n\n')
    by_owner = defaultdict(Counter)
    for t in trace: by_owner[t['owner']][t['link_status']] += 1
    f.write('| Owner | Mechanics | Entity-linked | Owner-linked | Engine/static | Contracts | Commands+processes | Invariants | Pass |\n|---|---:|---:|---:|---:|---:|---:|---:|---|\n')
    for o in sorted(by_owner):
        c = by_owner[o]
        f.write(f'| {o} | {sum(c.values())} | {c["entity_linked"]} | {c["owner_linked"]} | {c["engine_or_static"]} | {len(edges_by_owner.get(o, ()))} | {len(cmds_by_owner.get(o, ()))} | {len(inv_by_owner.get(o, ()))} | {PASS_OF.get(o)} |\n')
report = {'counts': {'entities': len(ws['entities']), 'fields': len(fields), 'relationships': len(ws['relationships']), 'interactions': len(ix['edges']),
                     'interactions_by_status': dict(Counter(e['status'] for e in ix['edges'])), 'commands': len(cm['commands']), 'autonomous_processes': len(cm['autonomous_processes']),
                     'events': len(ev['events']), 'invariants': len(inv['invariants']), 'facility_families': len(amcr['facility_families']), 'vertical_slices': len(fx['vertical_slices']),
                     'adversarial_cases': len(fx['adversarial']), 'mechanics_traced': len(trace)},
          'traceability': dict(tcount), 'fields_without_writer': no_writer, 'sccs': scc_report,
          'fixtures_executed': [{'fixture': a, 'check': b, 'result': c, 'pass': d} for a, b, c, d in fx_results], 'errors': errors, 'warnings': warnings}
json.dump(report, open(os.path.join(B, 'phase0_report.json'), 'w', encoding='utf-8', newline='\n'), indent=1, default=list)
print(f"entities {len(ws['entities'])} | fields {len(fields)} | interactions {len(ix['edges'])} | commands {len(cm['commands'])} | events {len(ev['events'])} | invariants {len(inv['invariants'])} | mechanics traced {len(trace)} {dict(tcount)}")
print(f'fixtures executed {sum(x[3] for x in fx_results)}/{len(fx_results)} | owner SCCs {len(sccs)} | fields without writer {len(no_writer)}')
print(f'ERRORS {len(errors)} | WARNINGS {len(warnings)}')
for e in errors[:80]: print('ERROR', e)
for w_ in warnings[:80]: print('WARN ', w_)
sys.exit(1 if errors else 0)
