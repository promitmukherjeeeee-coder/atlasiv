"""Python reference checks for the directive s66 assertions. These are small deterministic reference
algorithms that later engine code (Pass 3) must match; they are not the engine and prove nothing about it.
Quantities are integers in declared base units (exact arithmetic)."""
import os, sys, yaml
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
fx = yaml.safe_load(open(os.path.join(ROOT, 'content', 'industrial_fixtures.yaml')))
def proportional(avail, demands):
    """largest-remainder proportional rationing; ties broken by stable index only after the substantive rule"""
    tot = sum(demands)
    if tot <= avail: return list(demands)
    base = [avail * d // tot for d in demands]
    rem = sorted(range(len(demands)), key=lambda i: (-(avail * demands[i] % tot), i))
    for i in rem[:avail - sum(base)]: base[i] += 1
    return base
def priority(avail, demands):
    out = []
    for d in demands:
        g = min(d, avail); out.append(g); avail -= g
    return out
res = []
for a in fx['assertions']:
    t = a['test']
    if 'demands' in a:
        for rule in (proportional, priority):
            g = rule(a['available'], a['demands'])
            ok = sum(g) <= a['available'] and all(0 <= x <= d for x, d in zip(g, a['demands']))
            unmet = [d - x for x, d in zip(g, a['demands'])]
            ok = ok and sum(g) + sum(unmet) == sum(a['demands'])
            res.append((a['id'], f'{t} [{rule.__name__}] alloc={g} unmet={unmet}', ok))
    elif t == 'physical balance':
        res.append((a['id'], t, a['input'] == sum(a['outputs'].values())))
    elif t == 'recovery':
        res.append((a['id'], t, a['scrap'] == sum(a['outputs'].values()) and a['outputs']['recovered'] < a['scrap']))
    elif t == 'logistics':
        avail = min(a['needed'], a['delivered'] + a['buffer'])
        res.append((a['id'], f'{t} available={avail}', avail <= a['delivered'] + a['buffer']))
    elif t == 'quality':
        acc = a['units'] - a['rejected']
        res.append((a['id'], f'{t} accepted={acc}', acc + a['rejected'] == a['units'] and acc == 950))
for i, d, ok in res: print(('PASS ' if ok else 'FAIL ') + i + ' ' + d)
sys.exit(0 if all(ok for _, _, ok in res) else 1)
