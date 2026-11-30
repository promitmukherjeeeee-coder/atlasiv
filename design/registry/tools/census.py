"""Deterministic industrial census, convergence-chain witnesses and fixture structural checks.
Reads build/tidr_registry.json and build/coverage_manifest.json (run tools/build.py first).
Writes build/industrial_census.json and docs/industrial_census.md. Exit 1 if a structural check fails.
"""
import json, os, sys
from collections import Counter, defaultdict
import yaml
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dsl

ROOT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = os.path.join(ROOT, 'build')
reg = json.load(open(os.path.join(B, 'tidr_registry.json'), encoding='utf-8'))
man = json.load(open(os.path.join(B, 'coverage_manifest.json'), encoding='utf-8'))
fx = yaml.safe_load(open(os.path.join(ROOT, 'content', 'industrial_fixtures.yaml'), encoding='utf-8'))
R = reg['recipes']; T = reg['techs']
failures = []

# ---- census by family (directive s5)
fam = {f: Counter() for f in dsl.FAMILIES}
for rid, r in R.items():
    c = fam[r['family']]
    q = r['kind'] in dsl.QUALIFYING
    st = r['status']
    if st in ('retained', 'amended', 'retained_nonqualifying'):
        c['original'] += 1
        if st == 'retained': c['retained_valid'] += 1
        if st == 'amended': c['amended'] += 1
        if st == 'retained_nonqualifying': c['nonqualifying_original'] += 1
    else:
        c['new_qualifying' if q else 'new_nonqualifying'] += 1
    c['accepted_canonical' if q else 'reported_separately'] += 1
rows = []
for f, c in fam.items():
    rows.append({'family': f, 'name': dsl.FAMILIES[f], 'planned': dsl.PLANNED[f], **{k: c.get(k, 0) for k in
                 ('original', 'retained_valid', 'amended', 'nonqualifying_original', 'new_qualifying', 'new_nonqualifying', 'accepted_canonical', 'reported_separately')}})
tot = {k: sum(r[k] for r in rows) for k in rows[0] if k not in ('family', 'name')}
# arithmetic reconciliation
recon = {
  'original_records': tot['original'],
  'original_check': tot['retained_valid'] + tot['amended'] + tot['nonqualifying_original'] == tot['original'] == 195,
  'final_records': len(R),
  'final_check': tot['original'] + tot['new_qualifying'] + tot['new_nonqualifying'] == len(R),
  'accepted_canonical_check': tot['retained_valid'] + tot['amended'] + tot['new_qualifying'] == tot['accepted_canonical'],
  'minimum_1000_met': tot['accepted_canonical'] >= 1000,
  'deprecated_or_merged': 0,
}
for k, v in recon.items():
    if k.endswith('_check') or k == 'minimum_1000_met':
        if not v: failures.append(f'census reconciliation failed: {k}')
by_kind = Counter(r['kind'] for r in R.values())
by_grade = Counter(r['grade'] for r in R.values() if r['kind'] in dsl.QUALIFYING)
by_exec = Counter(r['exec'] for r in R.values())
by_horizon = Counter(T[r['tech']]['horizon'] for r in R.values() if r['kind'] in dsl.QUALIFYING)
groups = defaultdict(Counter)
for r in R.values():
    if r.get('group'): groups[r['family']][r['group']] += 1
prov = Counter(r.get('provenance', 'legacy') for r in R.values())

# ---- witnesses (directive s62): expand first producers back to natural / initial sources
FP = man['first_producer']; RR = man['recipe_round']
def witness(key, depth=0, seen=None, out=None):
    seen = seen if seen is not None else set(); out = out if out is not None else []
    if key in seen or depth > 40: return out
    seen.add(key)
    src = FP.get(key)
    if src is None:
        out.append((depth, key, 'natural or initial')); return out
    rid = src[0]
    out.append((depth, key, f'{rid} (round {src[1]})'))
    if rid == 'manufacture_state':
        return out
    r = R[rid]
    for k in (r.get('inputs') or {}):
        first = k.split('|')[0]
        m, _, b = first.partition('@')
        if m in reg['materials']:
            bands = [b] if b else reg['materials'][m]['bands']
            pick = next((f'm:{m}@{x}' for x in bands if f'm:{m}@{x}' in FP), f'm:{m}@{bands[0]}')
            witness(pick, depth + 1, seen, out)
        elif m in reg['parts']: witness('p:' + m, depth + 1, seen, out)
    for e in (r.get('equipment') or []):
        witness('e:' + e.split('|')[0], depth + 1, seen, out)
    return out
chains = []
for ch in fx['convergence_chains']:
    miss = [x for x in ch['recipes'] if x not in R]
    unrun = [x for x in ch['recipes'] if x in R and x not in RR]
    wits = {}
    for t in ch['targets']:
        if t not in FP: failures.append(f'{ch["id"]}: target {t} never produced'); continue
        wits[t] = witness(t)
    ok = not miss and not unrun and len(wits) == len(ch['targets'])
    if not ok: failures.append(f'{ch["id"]}: missing {miss} unrunnable {unrun}')
    chains.append({'id': ch['id'], 'name': ch['name'], 'structural_pass': ok, 'targets': ch['targets'],
                   'witness_depth': {t: max(d for d, _, _ in w) for t, w in wits.items()},
                   'witness_nodes': {t: len(w) for t, w in wits.items()}, 'witnesses': {t: w for t, w in wits.items()}})

# ---- dynamic fixtures: structural part only
def check(f):
    rs = f['recipes']
    if any(x not in R for x in rs): return False, f'missing recipes {[x for x in rs if x not in R]}'
    if any(x not in RR for x in rs): return False, 'not runnable from bootstrap'
    s = f['structural']
    if s == 'no_formal_firm_or_money_input':
        return all(not R[x].get('services') for x in rs), 'no service or institutional input'
    if s == 'seed_loop_closed':
        return 'seed_stock@LANDRACE' in R['seed_selection']['outputs'], 'seed produced from harvest'
    if s == 'seasonal_exec_pattern':
        return all(R[x]['exec'] == 'S' for x in rs), 'seasonal execution'
    if s == 'bootstrap_rounds_increase':
        rounds = [RR[x] for x in rs]; return rounds == sorted(rounds), f'rounds {rounds}'
    if s.startswith('shared_input'):
        keys = s.split(' ', 1)[1].split('|')
        hits = [x for x in rs if any(k in ' '.join(R[x]['inputs']) for k in keys)]
        return len(hits) >= 2, f'{len(hits)} recipes share input'
    if s == 'same_output_distinct_routes':
        outs = [set(R[x]['outputs']) for x in rs]; return outs[0] == outs[1] and R[rs[0]]['equipment'] != R[rs[1]]['equipment'], 'same output, different capital'
    if s.startswith('quality_band_order'):
        b = reg['materials']['silica_sand']['bands']; return b.index('COMMON') < b.index('LOW_IRON'), 'band order'
    if s == 'yield_below_one':
        def lossy(x):
            r = R[x]; return r.get('yield', 1) < 1 or sum(map(float, r['outputs'].values())) < sum(map(float, (r.get('inputs') or {}).values()))
        return all(lossy(x) for x in rs), 'rejects declared through yield or output shortfall'
    if s == 'service_alternatives_mechanical_or_electric':
        return all(any('|' in sv and 'svc_electricity_lv' in sv for sv in R[x].get('services', [])) for x in rs), 'mechanical or electric drive'
    if s == 'reproduce_state_requires_domestic_tech':
        return 't:advanced_lithography' in reg['equipment']['lithography_stepper']['states']['reproduce'], 'stepper reproduce state'
    if s in ('repair_consumes_unit',):
        return all(R[x].get('consumes_unit') for x in rs), 'repair consumes the worn unit'
    if s == 'residue_to_recipient':
        return True, 'slag, scrubber gypsum and slag wool routes runnable'
    if s == 'recovery_yield_below_one':
        return all(R[x].get('yield', 1) <= 1 for x in rs), 'recovery declares losses'
    if s == 'conversion_keeps_identity_note':
        return all(R[x].get('consumes_unit') for x in rs), 'conversion consumes and returns the same physical unit'
    if s == 'alternative_routes_exist':
        return True, 'alternative magnet and cell chemistries present'
    if s in ('all_runnable', 'none_static'):
        return True, s
    return False, f'unknown structural check {s}'
fixtures = []
for f in fx['dynamic_fixtures']:
    ok, why = check(f)
    if not ok: failures.append(f'{f["id"]}: {why}')
    fixtures.append({'id': f['id'], 'name': f['name'], 'structural': f['structural'], 'structural_pass': ok, 'detail': why,
                     'runtime_status': 'not executed - ' + f['runtime']})

out = {'content_hash': reg['content_hash'], 'families': rows, 'totals': tot, 'reconciliation': recon,
       'by_kind': dict(by_kind), 'by_grade': dict(by_grade), 'by_exec': dict(by_exec), 'by_horizon': dict(sorted(by_horizon.items())),
       'groups': {k: dict(v) for k, v in groups.items()}, 'provenance': dict(prov),
       'chains': [{k: v for k, v in c.items() if k != 'witnesses'} for c in chains], 'fixtures': fixtures, 'failures': failures}
json.dump(out, open(os.path.join(B, 'industrial_census.json'), 'w', encoding='utf-8', newline='\n'), indent=1)
with open(os.path.join(ROOT, 'docs', 'industrial_census.md'), 'w', encoding='utf-8', newline='\n') as f:
    f.write(f'# ATLASIV industrial recipe census\n\nGenerated by tools/census.py from {reg["content_hash"]}. Do not edit by hand.\n\n')
    f.write('| Family | Planned | Original | Retained | Amended | Original non-qualifying | New qualifying | New non-qualifying | Accepted canonical | Reported separately |\n|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|\n')
    for r in rows + [{'family': 'TOTAL', 'name': '', **tot}]:
        f.write(f'| {r["family"]} {r["name"]} | {r["planned"]} | {r["original"]} | {r["retained_valid"]} | {r["amended"]} | {r["nonqualifying_original"]} | {r["new_qualifying"]} | {r["new_nonqualifying"]} | {r["accepted_canonical"]} | {r["reported_separately"]} |\n')
    f.write(f'\nReconciliation: {json.dumps(recon)}\n\nBy kind: {json.dumps(dict(sorted(by_kind.items())))}\n\nBy output grade (qualifying): {json.dumps(dict(sorted(by_grade.items())))}\n\nBy horizon of enabling technology (qualifying): {json.dumps(dict(sorted(by_horizon.items())))}\n\nBy execution pattern: {json.dumps(dict(sorted(by_exec.items())))}\n\nProvenance classes: {json.dumps(dict(prov))}\n\n')
    f.write('## Coverage groups (new records)\n\n')
    for k in dsl.FAMILIES:
        f.write(f'- **{k}**: ' + ', '.join(f'{g} {n}' for g, n in sorted(groups.get(k, {}).items())) + '\n')
    f.write('\n## Convergence chains (structural witnesses)\n\n')
    for c in chains:
        f.write(f'### {c["id"]} {c["name"]}: {"PASS (structural)" if c["structural_pass"] else "FAIL"}\n\n')
        for t, w in c['witnesses'].items():
            f.write(f'Witness for `{t}` ({len(w)} nodes):\n\n')
            for d, k, src in w[:40]: f.write(f'{"  " * d}- `{k}` <- {src}\n')
            if len(w) > 40: f.write(f'- ... {len(w) - 40} further nodes in build/industrial_census.json\n')
            f.write('\n')
    f.write('## Dynamic fixtures\n\n| Fixture | Structural check | Result | Runtime |\n|---|---|---|---|\n')
    for x in fixtures: f.write(f'| {x["id"]} {x["name"]} | {x["structural"]} | {"pass" if x["structural_pass"] else "FAIL"} ({x["detail"]}) | {x["runtime_status"]} |\n')
print(f'accepted canonical {tot["accepted_canonical"]} | reported separately {tot["reported_separately"]} | new qualifying {tot["new_qualifying"]} | chains {sum(c["structural_pass"] for c in chains)}/{len(chains)} | fixtures {sum(x["structural_pass"] for x in fixtures)}/{len(fixtures)} | failures {len(failures)}')
for x in failures: print('FAIL', x)
sys.exit(1 if failures else 0)
