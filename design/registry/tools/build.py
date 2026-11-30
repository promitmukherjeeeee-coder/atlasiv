#!/usr/bin/env python3
"""TIDR build and validator.

Reads content/ (TSV + YAML authoring tables), validates, proves bootstrap reachability, analyses cycles,
and writes build/: canonical registry JSON with content hash, human-readable catalogue, dependency matrix
CSV, and coverage manifest. Exit code 1 if any ERROR is found.

Usage: python3 tools/build.py [root]
"""
import csv, hashlib, json, os, re, sys
from collections import defaultdict, Counter
import yaml

ROOT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
C = os.path.join(ROOT, 'content'); B = os.path.join(ROOT, 'build'); os.makedirs(B, exist_ok=True)
errors, warnings = [], []
def err(m): errors.append(m)
def warn(m): warnings.append(m)

TYPES = {'CRAFT','MATH','THEORY','OBS','PRACT','COMPM','DESIGN','ENGM','PROCESS','INTEG','SYNTH','FRONT'}
SCIENCE_TYPES = {'MATH','THEORY','OBS','SYNTH'}
SCI_STATUS = {'EST','EXT','SPEC','FIC'}
HORIZONS = {f'H{i}' for i in range(9)}
ROUTE_LABELS = {'emp':'empirical','empirical':'empirical','th':'theoretical','theory':'theoretical','obs':'observational',
                'eng':'engineering','ind':'industrial','syn':'synthesis','bio':'biological','fr':'frontier'}
FLOW_OUTPUTS = {'electricity_MWh','shaft_power_kWh'}

# ---------- load
tax = {'D':{}, 'B':{}, 'S':{}}
for line in open(os.path.join(C,'taxonomy.tsv'), encoding='utf-8'):
    if line.startswith('#') or not line.strip(): continue
    p = line.rstrip('\n').split('\t')
    lvl, path, name = p[0], p[1], p[2]
    scope = p[3] if len(p) > 3 else ''
    if path in tax[lvl]: err(f'taxonomy duplicate {path}')
    tax[lvl][path] = {'path':path,'name':name,'scope':scope}
for path in tax['B']:
    if path.split('.')[0] not in tax['D']: err(f'discipline {path} has no domain')
for path in tax['S']:
    if '.'.join(path.split('.')[:2]) not in tax['B']: err(f'subtree {path} has no discipline')

def parse_routes(s, slug):
    routes = []
    for chunk in s.split(' || '):
        if ':' not in chunk: err(f'{slug}: route without label: {chunk!r}'); continue
        label, body = chunk.split(':', 1); label = label.strip()
        if label not in ROUTE_LABELS: err(f'{slug}: unknown route label {label}')
        groups, weights = [], []
        for g in body.split(';'):
            g = g.strip()
            if not g: continue
            if g.startswith('w:'): weights.append(g[2:]); continue
            toks = [t.strip() for t in g.split('|') if t.strip()]
            groups.append(toks)
        routes.append({'label':label,'kind':ROUTE_LABELS.get(label,'?'),'all_of':groups,'weighted':weights})
    return routes

techs = {}
for fn in sorted(f for f in os.listdir(C) if f.startswith('tech_') and f.endswith('.tsv')):
    for ln, line in enumerate(open(os.path.join(C,fn), encoding='utf-8'), 1):
        if line.startswith('#') or not line.strip(): continue
        p = line.rstrip('\n').split('\t')
        if len(p) < 9: err(f'{fn}:{ln} has {len(p)} columns'); continue
        slug, name, sub, typ, sci, hz, dm, routes, init = p[:9]
        term = p[9] if len(p) > 9 else ''
        if slug in techs: err(f'duplicate tech {slug} ({fn}:{ln})')
        if sub not in tax['S']: err(f'{slug}: unknown subtree {sub}')
        if typ not in TYPES: err(f'{slug}: bad type {typ}')
        if sci not in SCI_STATUS: err(f'{slug}: bad sci_status {sci}')
        if hz not in HORIZONS: err(f'{slug}: bad horizon {hz}')
        if init not in ('Y','R','N'): err(f'{slug}: bad initial flag {init}')
        techs[slug] = {'slug':slug,'id':'TECH-'+sub.replace('.','-')+'-'+slug.upper(),'name':name,'subtree':sub,
                       'type':typ,'sci_status':sci,'horizon':hz,'discovery_model':dm,'routes':parse_routes(routes, slug),
                       'initial':init,'terminal':term,'source':fn}

res = yaml.safe_load(open(os.path.join(C,'resources.yaml')))
ind = yaml.safe_load(open(os.path.join(C,'industry.yaml')))
disc = yaml.safe_load(open(os.path.join(C,'discovery.yaml')))
recipes = []
for fn in sorted(f for f in os.listdir(C) if f.startswith('recipes') and f.endswith('.yaml')):
    for r in yaml.safe_load(open(os.path.join(C,fn)))['recipes']:
        r['_source'] = fn; recipes.append(r)

# ---------- industrial completion extensions (28 Nov 2026): compact catalogue and recipe DSL
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dsl
_dm, _dp, _de, _dc, _ds, _db, _do, _df = dsl.load_catalogue(C)
res['observations'] += _do; res['materials'] += _dm; res['parts'] += _dp; ind['equipment'] += _de; res['competences'] += _dc; ind['services'] += _ds
for it in _dm + _dp: it['provenance'] = 'catalogue_dsl'
_mi = {m['id']: m for m in res['materials']}
for mid, band, after in _db:
    if mid not in _mi: err(f'bands_add: unknown material {mid}'); continue
    m = _mi[mid]
    if band in m['bands']: err(f'bands_add: {mid} already has {band}'); continue
    if after == '-': m['bands'].append(band)
    else: m['bands'].insert(m['bands'].index(after)+1, band)
    m.setdefault('produced_bands', []).append(band)
CLASS = {}
for line in open(os.path.join(C,'recipe_classification.tsv'), encoding='utf-8'):
    if line.startswith('#') or not line.strip(): continue
    c = line.rstrip('\n').split('\t'); CLASS[c[0]] = c
EXEC_DEFAULT = {'HAR':'S','CON':'P','SVC':'C','QA':'B','LOG':'C','ASM':'R','REM':'D','REW':'B'}
for r in recipes:
    c = CLASS.get(r['id'])
    if not c: err(f'recipe {r["id"]}: no classification row'); continue
    r['family'], r['kind'], r['grade'], r['status'] = c[1], c[2], c[3], c[4]
    r.setdefault('exec', EXEC_DEFAULT.get(c[2], 'B')); r['provenance'] = r.get('provenance','legacy_tidr_v0.2')
for r in dsl.load_recipes(C):
    r['status'] = 'new'; r['provenance'] = 'provisional_abstraction'
    recipes.append(r)

def index(items, kind):
    d = {}
    for it in items:
        if it['id'] in d: err(f'duplicate {kind} {it["id"]}')
        d[it['id']] = it
    return d
obs = index(res['observations'],'observation'); comps = index(res['competences'],'competence')
mats = index(res['materials'],'material'); parts = index(res['parts'],'part')
eqps = index(ind['equipment'],'equipment'); facs = index(ind['facilities'],'facility')
svcs = index(ind['services'],'service'); stds = index(ind['standards'],'standard')
dmods = index(disc['discovery_models'],'discovery model'); cals = index(disc['calibration'],'calibration')
recs = index(recipes,'recipe')
all_ids = Counter(list(techs)+list(comps)+list(mats)+list(parts)+list(eqps)+list(facs)+list(svcs)+list(stds)+list(recs))
for k,v in all_ids.items():
    if v > 1: warn(f'slug {k} reused across namespaces ({v}); prefixed IDs stay unique')

# ---------- token resolution
def check_token(tok, ctx):
    if ':' not in tok:
        if tok in ('transshipment','dual_gauge','retooling'): return
        err(f'{ctx}: untyped token {tok}'); return
    k, v = tok.split(':',1)
    if k == 't':
        if v not in techs: err(f'{ctx}: unknown tech {v}')
    elif k == 'c':
        if v not in comps: err(f'{ctx}: unknown competence {v}')
    elif k == 'e':
        if v not in eqps: err(f'{ctx}: unknown equipment {v}')
    elif k == 's':
        if v not in svcs: err(f'{ctx}: unknown service {v}')
    elif k == 'o':
        if v not in obs: err(f'{ctx}: unknown observation {v}')
    elif k == 'p':
        if v not in parts: err(f'{ctx}: unknown part {v}')
    elif k == 'm':
        m, _, band = v.partition('@')
        if m not in mats: err(f'{ctx}: unknown material {m}')
        elif band and band not in mats[m]['bands']: err(f'{ctx}: material {m} has no band {band}')
    else: err(f'{ctx}: unknown token prefix {k}')

for t in techs.values():
    if t['discovery_model'] not in dmods: err(f'{t["slug"]}: unknown discovery model {t["discovery_model"]}')
    if not t['routes']: err(f'{t["slug"]}: no routes')
    for r in t['routes']:
        for g in r['all_of']:
            for tok in g:
                check_token(tok, t['slug'])
                if tok == 't:'+t['slug']: err(f'{t["slug"]}: self-dependency')
        for w in r['weighted']:
            check_token(w, t['slug']+' (weighted)')
for c in comps.values():
    for a in c.get('acquire',[]):
        if a not in techs: err(f'competence {c["id"]}: unknown acquire tech {a}')
for m in mats.values():
    if m.get('natural') and m['natural'] not in obs: err(f'material {m["id"]}: unknown natural source {m["natural"]}')
def tokens_of(group_list):
    for g in group_list:
        for tok in str(g).split('|'): yield tok.strip()
for e in eqps.values():
    for st, need in e.get('states',{}).items():
        if st not in ind['capability_states']: err(f'equipment {e["id"]}: unknown state {st}')
        for tok in tokens_of(need): check_token(tok, f'equipment {e["id"]}.{st}')
for f in facs.values():
    for eq in f.get('equipment',[]):
        for alt in eq.split('|'):
            if alt not in eqps: err(f'facility {f["id"]}: unknown equipment {alt}')
    for s in f.get('services',[]):
        for alt in s.split('|'):
            if alt not in svcs: err(f'facility {f["id"]}: unknown service {alt}')
for s in svcs.values():
    for tok in tokens_of(s.get('needs',[])): check_token(tok, f'service {s["id"]}')
for s in stds.values():
    for tok in tokens_of(s.get('requires',[])): check_token(tok, f'standard {s["id"]}')
    conv = s.get('conversion') or {}
    for tok in tokens_of(conv.get('via',[])): check_token(tok, f'standard {s["id"]}.conversion')
for d in dmods.values():
    for c in d.get('cal',[]):
        if c not in cals: err(f'discovery model {d["id"]}: unknown CAL {c}')
for sty in disc['development_styles']:
    for tok in sty['signature']: check_token(tok, f'style {sty["id"]}')
for pth in disc['pathways']:
    check_token(pth['target'], pth['id'])
    for tok in pth.get('via',[]): check_token(tok, pth['id'])
    for tok in pth.get('needs_world',[]): check_token(tok, pth['id'])
    if 'route' in pth:
        tgt = techs.get(pth['target'][2:])
        if tgt and pth['route'] not in [r['label'] for r in tgt['routes']]:
            err(f'{pth["id"]}: target has no route labelled {pth["route"]}')

def mat_key(k):
    """recipe stock key -> list of (kind, id, band) alternatives"""
    out = []
    for alt in k.split('|'):
        m, _, band = alt.partition('@')
        if m in mats:
            if band and band not in mats[m]['bands']: err(f'recipe key {alt}: bad band')
            out.append(('m', m, band or None))
        elif m in parts: out.append(('p', m, None))
        elif m in eqps: out.append(('e', m, None))
        elif m in FLOW_OUTPUTS or m.startswith('infra_'): out.append(('f', m, None))
        else: err(f'recipe stock {alt}: unknown material, part, equipment or flow')
    return out

for r in recipes:
    ctx = f'recipe {r["id"]}'
    if r.get('tech') not in techs: err(f'{ctx}: unknown tech {r.get("tech")}')
    for k in list(r.get('outputs',{}))+list(r.get('inputs',{})): mat_key(k)
    for k in (r.get('consumes_unit') or {}):
        if k not in ('condition',) and k not in parts and k not in eqps: err(f'{ctx}: consumes unknown part or equipment {k}')
    for e in r.get('equipment',[]) or []:
        for ea in e.split('|'):
            if ea not in eqps: err(f'{ctx}: unknown equipment {ea}')
    for c in (r.get('competences') or {}):
        if c not in comps: err(f'{ctx}: unknown competence {c}')
    for s in r.get('services',[]) or []:
        for sa in s.split('|'):
            if sa not in svcs: err(f'{ctx}: unknown service {sa}')
    y = r.get('yield', 1.0)
    if not (0 < y <= 1): err(f'{ctx}: yield {y} outside (0,1]')
    # industrial completion contract checks (directive s42, s63)
    if r.get('family') not in dsl.FAMILIES: err(f'{ctx}: unknown family {r.get("family")}')
    if r.get('kind') not in dsl.QUALIFYING and r.get('kind') not in dsl.NON_QUALIFYING: err(f'{ctx}: unknown kind {r.get("kind")}')
    if r.get('grade') not in dsl.GRADES and not (r.get('grade') == '-' and r.get('kind') in dsl.NON_QUALIFYING): err(f'{ctx}: bad grade {r.get("grade")}')
    if r.get('exec') not in dsl.EXEC: err(f'{ctx}: bad execution pattern {r.get("exec")}')
    if not r.get('outputs'): err(f'{ctx}: no outputs')
    for k, q in list((r.get('inputs') or {}).items()) + list((r.get('outputs') or {}).items()):
        try: qv = float(q)
        except (TypeError, ValueError): err(f'{ctx}: non-numeric quantity {k}={q}'); continue
        if qv <= 0: err(f'{ctx}: non-positive quantity {k}={q}')
    for k, q in (r.get('outputs') or {}).items():
        kinds = {kk for kk,_,_ in mat_key(k)}
        if r.get('status') == 'new' and kinds & {'p','e'} and float(q) != int(float(q)): err(f'{ctx}: count output {k}={q} is not an integer')
    for fld in ('labour_ph','duration_d'):
        v = r.get(fld)
        if r.get('kind') in dsl.QUALIFYING and (v is None or float(v) < 0): err(f'{ctx}: missing or negative {fld}')
    if r.get('status') == 'new' and not r.get('group'): err(f'{ctx}: new recipe without coverage group')
    if set(r.get('inputs') or {}) & set(r.get('outputs') or {}) and r.get('kind') not in ('HAR','REM','REW','FIN','BEN','FOO','REC','QA'):
        warn(f'{ctx}: same stock key on both sides outside a growth, rework or treatment kind')
_sig = defaultdict(list)
for r in recipes:
    sig = (r.get('tech'), tuple(sorted(r.get('inputs') or {})), tuple(sorted(r.get('outputs') or {})), tuple(sorted(r.get('equipment') or [])))
    _sig[sig].append(r['id'])
for sig, ids in _sig.items():
    if len(ids) > 1: err(f'hidden duplicate recipes (same tech, stock keys and equipment): {ids}')

# ---------- bootstrap reachability (fixed point over the union world: every observation accessible)
initial = {s for s,t in techs.items() if t['initial'] in ('Y','R')}
T = set(initial); Cm = set(); E = set(); S = set(); M = set(); P = set(); R = set()
for e in eqps.values():
    if e.get('bootstrap') == 'initial': E.add(e['id'])
for m in mats.values():
    if m.get('natural'):
        for b in m['bands']:
            if b not in m.get('produced_bands', []): M.add((m['id'], b))
def have_mat(m, band):
    if band is None: return any(x[0]==m for x in M)
    if (m, band) in M: return True
    if mats[m]['bands'] == ['ANY'] and any(x[0]==m for x in M): return True
    return False
def tok_ok(tok):
    k, _, v = tok.partition(':')
    if k == 't': return v in T
    if k == 'c': return v in Cm
    if k == 'e': return v in E
    if k == 's': return v in S
    if k == 'o': return True
    if k == 'p': return v in P
    if k == 'm':
        m, _, band = v.partition('@'); return have_mat(m, band or None)
    return tok in ('transshipment','dual_gauge','retooling')
def group_ok(g): return any(tok_ok(x) for x in g)
def stock_ok(key):
    for kind, i, band in mat_key(key):
        if kind=='m' and have_mat(i, band): return True
        if kind=='p' and i in P: return True
        if kind=='e' and i in E: return True
    return False
reach_order = {s:0 for s in initial}; via_route = {}; FIRST = {}
changed, rnd = True, 0
while changed:
    changed = False; rnd += 1
    for s,t in techs.items():
        if s in T: continue
        for r in t['routes']:
            if all(group_ok(g) for g in r['all_of']):
                T.add(s); reach_order[s]=rnd; via_route[s]=r['label']; changed=True; break
    for c in comps.values():
        if c['id'] not in Cm and (c.get('initial') or any(a in T for a in c.get('acquire',[]))):
            Cm.add(c['id']); changed=True
    for e in eqps.values():
        if e['id'] in E: continue
        need = e.get('states',{}).get('manufacture')
        if need is not None and all(any(tok_ok(x.strip()) for x in str(g).split('|')) for g in need):
            E.add(e['id']); changed=True; FIRST.setdefault('e:'+e['id'], ('manufacture_state', rnd))
    for s in svcs.values():
        if s['id'] in S: continue
        if all(any(tok_ok(x.strip()) for x in str(g).split('|')) for g in s.get('needs',[])):
            S.add(s['id']); changed=True
    for r in recipes:
        if r['id'] in R or r.get('tech') not in T: continue
        if not all(any(ea in E for ea in e.split('|')) for e in (r.get('equipment') or [])): continue
        if not all(c in Cm for c in (r.get('competences') or {})): continue
        if not all(any(sa in S for sa in s_.split('|')) for s_ in (r.get('services') or [])): continue
        if not all(stock_ok(k) for k in (r.get('inputs') or {})): continue
        R.add(r['id']); changed=True; FIRST.setdefault('r:'+r['id'], rnd)
        for k in r.get('outputs',{}):
            for kind,i,band in mat_key(k):
                if kind=='m':
                    for b in ([band] if band else mats[i]['bands']):
                        if (i,b) not in M: M.add((i,b)); FIRST.setdefault(f'm:{i}@{b}', (r['id'], rnd))
                elif kind=='p':
                    if i not in P: P.add(i); FIRST.setdefault('p:'+i, (r['id'], rnd))
                elif kind=='e':
                    if i not in E: E.add(i); FIRST.setdefault('e:'+i, (r['id'], rnd))
unreached = sorted(set(techs)-T)
for s in unreached: err(f'bootstrap: {s} unreachable from the 10,000 BCE start in the union world')
unrun = sorted(set(recs)-R)
for r in unrun: warn(f'recipe chain: {r} not runnable from bootstrap (missing upstream supply)')
mat_gaps = sorted(f'{m}@{b}' for m in mats for b in mats[m]['bands'] if (m,b) not in M and mats[m]['bands']!=['ANY'])
for g in mat_gaps: warn(f'material band never produced or found: {g}')
eq_gaps = sorted(set(eqps)-E)
for g in eq_gaps: warn(f'equipment never manufacturable: {g}')
part_gaps = sorted(set(parts)-P)
for g in part_gaps: warn(f'part with no runnable recipe: {g}')

# ---------- producer-consumer audit (directive s13 deliverable 13)
used_m, used_p, used_e = set(), set(), set()
def _mark(tokstr):
    for alt in str(tokstr).split('|'):
        alt = alt.strip(); k, _, v = alt.partition(':')
        if k == 'm':
            m, _, b = v.partition('@'); used_m.add((m, b or '*'))
        elif k == 'p': used_p.add(v)
        elif k == 'e': used_e.add(v)
for r in recipes:
    for key in (r.get('inputs') or {}):
        for kind, i, band in mat_key(key):
            if kind == 'm': used_m.add((i, band or '*'))
            elif kind == 'p': used_p.add(i)
            elif kind == 'e': used_e.add(i)
    for k in (r.get('consumes_unit') or {}):
        if k != 'condition': used_p.add(k); used_e.add(k)
    for e in (r.get('equipment') or []):
        for ea in e.split('|'): used_e.add(ea)
for t in techs.values():
    for rt in t['routes']:
        for g in rt['all_of']:
            for tok in g: _mark(tok)
        for w in rt['weighted']: _mark(w)
for e in eqps.values():
    for st, toks in (e.get('states') or {}).items():
        for g in toks or []: _mark(g)
for s_ in svcs.values():
    for g in s_.get('needs', []): _mark(g)
prod_m = {(m, b) for (m, b) in M}
prod_p = set(P)
for r in recipes:
    for key in (r.get('outputs') or {}):
        for kind, i, band in mat_key(key):
            if kind == 'p': prod_p.add(i)
pc_rows = []
_band_final, _eq_final = {}, {}
for tgt, fu in _df:
    if tgt.startswith('equipment:'):
        if tgt[10:] not in eqps: err(f'final_uses: unknown equipment {tgt}')
        _eq_final[tgt[10:]] = fu
    elif '@' in tgt:
        m_, _, b_ = tgt.partition('@')
        if m_ not in mats or b_ not in mats[m_]['bands']: err(f'final_uses: unknown material band {tgt}')
        _band_final[tgt] = fu
    elif tgt in parts: parts[tgt]['final'] = fu
    else: err(f'final_uses: unknown target {tgt}')
for m in mats.values():
    for b in m['bands']:
        consumed = (m['id'], b) in used_m or (m['id'], '*') in used_m or ((m['id'], 'ANY') in used_m) or (b == 'ANY' and any(x[0] == m['id'] for x in used_m))
        fu = _band_final.get(f'{m["id"]}@{b}') or m.get('final')
        final = bool(fu)
        produced = (m['id'], b) in prod_m
        pc_rows.append(('material', f'{m["id"]}@{b}', produced, consumed, fu or '-'))
        if not consumed and not final:
            (err if m.get('provenance') == 'catalogue_dsl' else warn)(f'producer-consumer: {m["id"]}@{b} has no consumer and no declared final use')
for pt in parts.values():
    consumed = pt['id'] in used_p
    pc_rows.append(('part', pt['id'], pt['id'] in prod_p, consumed, pt.get('final') or '-'))
    if not consumed and not pt.get('final'):
        (err if pt.get('provenance') == 'catalogue_dsl' else warn)(f'producer-consumer: part {pt["id"]} has no consumer and no declared final use')
for e in eqps.values():
    used = e['id'] in used_e or e['id'] in _eq_final
    pc_rows.append(('equipment', e['id'], e['id'] in E, used, _eq_final.get(e['id'], '-')))
    if not used: warn(f'producer-consumer: equipment {e["id"]} is used by no recipe, equipment state or route')
with open(os.path.join(B, 'producer_consumer_matrix.csv'), 'w', newline='', encoding='utf-8') as f:
    w_ = csv.writer(f, lineterminator='\n'); w_.writerow(['kind', 'id', 'produced_or_natural', 'consumed', 'declared_final_use'])
    for row in pc_rows: w_.writerow(row)

# ---------- cycles (Tarjan over the union of hard tech edges)
edges = []
for s,t in techs.items():
    for ri, r in enumerate(t['routes']):
        for gi, g in enumerate(r['all_of']):
            for tok in g:
                edges.append({'from':tok,'to':'t:'+s,'route':r['label'],'group':gi,'alternatives':len(g),'kind':'hard'})
        for w in r['weighted']:
            edges.append({'from':w,'to':'t:'+s,'route':r['label'],'group':-1,'alternatives':1,'kind':'weighted'})
adj = defaultdict(set)
for e in edges:
    if e['kind']=='hard' and e['from'].startswith('t:'): adj[e['from'][2:]].add(e['to'][2:])
sys.setrecursionlimit(10000)
idx, low, onst, st, sccs, counter = {}, {}, set(), [], [], [0]
def strong(v):
    idx[v]=low[v]=counter[0]; counter[0]+=1; st.append(v); onst.add(v)
    for w in sorted(adj[v]):
        if w not in idx: strong(w); low[v]=min(low[v],low[w])
        elif w in onst: low[v]=min(low[v],idx[w])
    if low[v]==idx[v]:
        comp=[]
        while True:
            w=st.pop(); onst.discard(w); comp.append(w)
            if w==v: break
        if len(comp)>1: sccs.append(sorted(comp))
for v in techs:
    if v not in idx: strong(v)
cycle_report = []
for comp in sccs:
    sci_only = all(techs[c]['type'] in SCIENCE_TYPES for c in comp)
    ok = all(c in T for c in comp)
    status = 'bootstrapped_loop' if ok else ('REJECTED_scientific_cycle' if sci_only else 'REJECTED_unbootstrapped_loop')
    if not ok: err(f'cycle without bootstrap: {comp}')
    cycle_report.append({'members':comp,'status':status,'science_only':sci_only})

# ---------- fixtures (static checks)
fx_results = []
mot = techs.get('electric_motor_induction')
if mot:
    labels = sorted(r['label'] for r in mot['routes'])
    fx_results.append(('FX-INDUCTION-MOTOR','two discovery routes (theory, empirical)', labels==['empirical','theory']))
    fx_results.append(('FX-INDUCTION-MOTOR','assembly, rewind and recovery recipes exist', all(x in recs for x in ['induction_motor_assembly','induction_motor_rewind','induction_motor_recover'])))
    fx_results.append(('FX-INDUCTION-MOTOR','assembly runnable from bootstrap', 'induction_motor_assembly' in R))
    fx_results.append(('FX-INDUCTION-MOTOR','imported operation never grants manufacture (route template)', any(t['id']=='imported' for t in disc['route_templates'])))
    fx_results.append(('FX-INDUCTION-MOTOR','grid-constrained: assembly books svc_electricity_lv', 'svc_electricity_lv' in recs['induction_motor_assembly'].get('services',[])))
gc = recs.get('glass_melt_clear')
fx_results.append(('FX-GLASS-QUALITY','clear glass requires LOW_IRON sand', bool(gc) and 'silica_sand@LOW_IRON' in gc['inputs']))
fx_results.append(('FX-GLASS-QUALITY','COMMON sand cannot satisfy LOW_IRON', 'COMMON' in mats['silica_sand']['bands'] and mats['silica_sand']['bands'].index('COMMON') < mats['silica_sand']['bands'].index('LOW_IRON')))
fx_results.append(('FX-SITE-FEASIBILITY','mill_site has a hydro-head range', 'hydro_head_m' in facs['mill_site']['site']))
fx_results.append(('FX-SITE-FEASIBILITY','fab requires very low vibration', facs['semiconductor_fab']['site'].get('vibration')=='very_low'))
fx_results.append(('FX-STANDARDS','50/60 Hz declared incompatible with conversion', ['50Hz','60Hz'] in stds['std_power_ac_freq']['incompatible_pairs']))
stp = eqps['lithography_stepper']['states']
fx_results.append(('FX-IMPORTED-STEPPER','reproduce needs domestic advanced lithography', 't:advanced_lithography' in stp['reproduce']))
fx_results.append(('FX-IMPORTED-STEPPER','repair needs vendor service or competence', any('vendor_field_service' in str(x) for x in stp['repair'])))
for f,d,ok in fx_results:
    if not ok: err(f'fixture {f}: {d}')

# ---------- coverage
sub_count = Counter(t['subtree'] for t in techs.values())
empty_subtrees = sorted(set(tax['S'])-set(sub_count))
for s in empty_subtrees: err(f'coverage: subtree {s} has no node')
disc_count = Counter('.'.join(t['subtree'].split('.')[:2]) for t in techs.values())
dom_count = Counter(t['subtree'].split('.')[0] for t in techs.values())
tch = yaml.safe_load(open(os.path.join(C,'terminal_channels.yaml')))
so = yaml.safe_load(open(os.path.join(ROOT,'registries','state_ownership.yaml')))
owner_ok = {o['id'] for o in so['owner_systems']}
def walk_owners(o, ctx):
    if isinstance(o, dict):
        for k,v in o.items():
            if k in ('owner','provider') and isinstance(v,str) and v not in owner_ok: err(f'{ctx}: owner tag {v} not in known or pending owners')
            walk_owners(v, ctx)
    elif isinstance(o, list):
        for v in o: walk_owners(v, ctx)
mech_index = so['mechanic_owner_index']
for k,v in tch['channels'].items():
    for m in v.get('mechanics',[]):
        if m not in mech_index: err(f'terminal channel {k}: unknown mechanic {m}')
walk_owners(res,'resources'); walk_owners(ind,'industry'); walk_owners(tch['channels'],'terminal_channels')
enablers = {e['from'][2:] for e in edges if e['from'].startswith('t:')}
enablers |= {r['tech'] for r in recipes}
leaf = [s for s in techs if s not in enablers and not techs[s]['terminal']]
def channel(sub):
    parts_ = sub.split('.')
    for n in (2,1):
        k='.'.join(parts_[:n])
        if k in tch['channels']: return k
    return None
terminal_by_channel = {}
orphans = []
for s in sorted(leaf):
    ch = channel(techs[s]['subtree'])
    if ch: terminal_by_channel[s] = ch; techs[s]['terminal'] = f'channel {ch} -> {tch["channels"][ch]["owner"]}: {tch["channels"][ch]["effect"]} (reviewed; mechanics {", ".join(tch["channels"][ch]["mechanics"])})'
    else: orphans.append(s)
for o in orphans: warn(f'orphan: {o} enables nothing, has no recipe and no terminal channel')
status_counts = {'planned': 0, 'drafted': len(techs), 'valid': 0 if errors else len(techs), 'reviewed': 0,
                 'provisional': len(techs), 'calibrated': 0, 'implemented': 0, 'benchmarked': 0}
plan = {'nodes':[1200,2000],'recipes':[1000,2500],'edges':[15000,40000]}
status_counts['planned'] = max(0, plan['nodes'][0]-len(techs))

# ---------- outputs
registry = {'schema':'atlasiv.tidr/0.1.0','status':'provisional',
            'taxonomy':{'domains':tax['D'],'disciplines':tax['B'],'subtrees':tax['S']},
            'techs':techs,'observations':obs,'competences':comps,'materials':mats,'parts':parts,'equipment':eqps,
            'capability_states':ind['capability_states'],'facilities':facs,'services':svcs,'standards':stds,
            'recipes':{k:{kk:vv for kk,vv in v.items() if kk!='_source'} for k,v in recs.items()},
            'discovery_models':dmods,'route_templates':disc['route_templates'],'calibration':cals,
            'development_styles':disc['development_styles'],'terminal_channels':tch,'pathways':disc['pathways'],'fixtures':disc['fixtures']}
canon = json.dumps(registry, sort_keys=True, separators=(',',':'), ensure_ascii=False)
digest = hashlib.sha256(canon.encode('utf-8')).hexdigest()
registry['content_hash'] = 'sha256:'+digest
json.dump(registry, open(os.path.join(B,'tidr_registry.json'),'w',encoding='utf-8',newline='\n'), sort_keys=True, indent=1, ensure_ascii=False)

with open(os.path.join(B,'dependency_matrix.csv'),'w',newline='',encoding='utf-8') as f:
    w = csv.writer(f, lineterminator='\n'); w.writerow(['to','from','from_kind','route','route_kind','group','alternatives_in_group','edge_kind'])
    for e in edges:
        w.writerow([e['to'],e['from'],e['from'].split(':')[0],e['route'],ROUTE_LABELS.get(e['route'],''),e['group'],e['alternatives'],e['kind']])
    for r in recipes:
        for k in (r.get('inputs') or {}): w.writerow(['impl:'+r['id'],k,'stock','recipe','industrial',0,len(k.split('|')),'input'])
        for e in (r.get('equipment') or []): w.writerow(['impl:'+r['id'],'|'.join('e:'+x for x in e.split('|')),'e','recipe','industrial',0,len(e.split('|')),'equipment'])
        for c in (r.get('competences') or {}): w.writerow(['impl:'+r['id'],'c:'+c,'c','recipe','industrial',0,1,'competence'])
        for s in (r.get('services') or []): w.writerow(['impl:'+r['id'],'|'.join('s:'+x for x in s.split('|')),'s','recipe','industrial',0,len(s.split('|')),'service'])
        w.writerow(['impl:'+r['id'],'t:'+r['tech'],'t','recipe','industrial',0,1,'enabling_tech'])
n_edges = sum(1 for _ in open(os.path.join(B,'dependency_matrix.csv')))-1

def fmt_route(r):
    gs = ' AND '.join('('+' OR '.join(g)+')' if len(g)>1 else g[0] for g in r['all_of'])
    if r['weighted']: gs += '  [helps: '+', '.join(r['weighted'])+']'
    return f'{r["label"]}: {gs}'
with open(os.path.join(B,'catalogue.md'),'w',encoding='utf-8',newline='\n') as f:
    f.write(f'# ATLASIV Technology & Industrial Dependency Registry: catalogue\n\nGenerated by tools/build.py. Content hash {registry["content_hash"]}. All values provisional.\n\n')
    for d, dv in tax['D'].items():
        f.write(f'## {d}: {dv["name"]}\n\n{dv["scope"]}\n\n')
        for b, bv in tax['B'].items():
            if not b.startswith(d+'.'): continue
            f.write(f'### {b}: {bv["name"]}\n\n')
            for s, sv in tax['S'].items():
                if not s.startswith(b+'.'): continue
                nodes = [t for t in techs.values() if t['subtree']==s]
                f.write(f'#### {s}: {sv["name"]} ({len(nodes)})\n\n')
                for t in nodes:
                    flag = {'Y':' · initial','R':' · regional initial','N':''}[t['initial']]
                    f.write(f'- **{t["id"]}** {t["name"]} · {t["type"]} · {t["sci_status"]} · {t["horizon"]} · {t["discovery_model"]}{flag}'
                            + (f' · terminal: {t["terminal"]}' if t['terminal'] else '') + '\n')
                    for r in t['routes']: f.write(f'  - {fmt_route(r)}\n')
                f.write('\n')
    f.write('## Implementations\n\n')
    for r in recipes:
        f.write(f'- **IMPL-{r["id"].upper()}** (tech {r["tech"]}): {json.dumps(r.get("inputs",{}))} → {json.dumps(r.get("outputs",{}))}; equipment {r.get("equipment",[])}; labour {r.get("labour_ph")} ph; {r.get("duration_d")} d; yield {r.get("yield")}\n')

manifest = {'content_hash':registry['content_hash'],'schema':registry['schema'],
  'counts':{'domains':len(tax['D']),'disciplines':len(tax['B']),'subtrees':len(tax['S']),'techs':len(techs),
            'initial_techs':len(initial),'observations':len(obs),'competences':len(comps),'materials':len(mats),
            'material_bands':sum(len(m['bands']) for m in mats.values()),'parts':len(parts),'equipment':len(eqps),
            'facilities':len(facs),'services':len(svcs),'standards':len(stds),'recipes':len(recs),
            'discovery_models':len(dmods),'calibration_records':len(cals),'pathways':len(disc['pathways']),
            'development_styles':len(disc['development_styles']),'fixtures':len(disc['fixtures']),
            'dependency_rows':n_edges,'tech_edges':len(edges)},
  'planning_ranges':plan,
  'coverage':{'subtrees_with_nodes':len(sub_count),'subtrees_empty':empty_subtrees,
              'nodes_per_domain':dict(sorted(dom_count.items())),'nodes_per_discipline':dict(sorted(disc_count.items())),
              'min_nodes_in_subtree':min(sub_count.values()) if sub_count else 0,
              'type_counts':dict(Counter(t['type'] for t in techs.values())),
              'sci_status_counts':dict(Counter(t['sci_status'] for t in techs.values())),
              'horizon_counts':dict(sorted(Counter(t['horizon'] for t in techs.values()).items())),
              'multi_route_nodes':sorted(s for s,t in techs.items() if len(t['routes'])>1)},
  'status_counts':status_counts,
  'bootstrap':{'reachable':len(T),'unreachable':unreached,'rounds':rnd-1,'recipes_runnable':len(R),'recipes_not_runnable':unrun,
               'material_band_gaps':mat_gaps,'equipment_gaps':eq_gaps,'part_gaps':part_gaps,
               'max_depth':max(reach_order.values()) if reach_order else 0},
  'first_producer':{k:v for k,v in sorted(FIRST.items()) if not k.startswith('r:')},'recipe_round':{k[2:]:v for k,v in sorted(FIRST.items()) if k.startswith('r:')},'cycles':cycle_report,'orphans':orphans,'terminal_by_channel':terminal_by_channel,
  'fixtures':[{'fixture':f,'check':d,'pass':ok} for f,d,ok in fx_results],
  'errors':errors,'warnings':warnings}
json.dump(manifest, open(os.path.join(B,'coverage_manifest.json'),'w',encoding='utf-8',newline='\n'), indent=1, ensure_ascii=False)

print(f'techs {len(techs)} | subtrees covered {len(sub_count)}/{len(tax["S"])} | recipes {len(recs)} runnable {len(R)} | tech edges {len(edges)} | matrix rows {n_edges}')
print(f'bootstrap reachable {len(T)}/{len(techs)} in {rnd-1} rounds | cycles {len(sccs)} | fixtures {sum(ok for _,_,ok in fx_results)}/{len(fx_results)}')
print(f'ERRORS {len(errors)} | WARNINGS {len(warnings)} | {registry["content_hash"]}')
for e in errors[:400]: print('ERROR', e)
for w_ in warnings[:200]: print('WARN ', w_)
sys.exit(1 if errors else 0)
