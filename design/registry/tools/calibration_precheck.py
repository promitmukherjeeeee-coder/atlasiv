#!/usr/bin/env python3
"""Calibration pre-check for the adopted discovery parameters (RP-T01, RP-T02).

A deliberately simple single-world model, not the engine: one connected world actor, every observation
accessible, non-tech tokens assumed available once their providing techs are held (the build's bootstrap
proof guarantees a supply route exists). The practitioner factor fC follows a reference world population
curve, fC = clamp(sqrt(P(t) / P_ref[family]), lo, hi), and every other factor is 1. Thresholds are drawn
once per node (T = -ln(1-U)). Output: medians and 10th/90th percentiles of arrival years for the
calibration targets, compared with their CAL ranges.

Usage: python3 tools/calibration_precheck.py [runs] [seed]
"""
import heapq, json, math, os, random, sys
import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R = json.load(open(os.path.join(ROOT, 'build', 'tidr_registry.json')))
D = yaml.safe_load(open(os.path.join(ROOT, 'content', 'discovery.yaml')))
P = D['parameters']
L0 = P['lambda0_per_year']
FC = P['factors']['fC']
WMUL, WMAX = P['weighted_enabler']['multiplier_each'], P['weighted_enabler']['max_counted']

# reference world population in millions (piecewise linear in log space); a reference, not a script
POP = [(-10000, 4), (-5000, 15), (-3000, 30), (-1000, 50), (1, 200), (1000, 300), (1500, 450), (1700, 600),
       (1800, 1000), (1900, 1650), (1950, 2500), (2000, 6100), (2100, 10000)]
# population scale at which the family's fC = 1 (millions); research families need literate institutions
P_REF = {'CRAFT_EXPOSURE': 2000, 'BIO_GENERATIONAL': 2000, 'OBSERVATION': 20000, 'THEORY_EFFORT': 20000, 'SYNTHESIS': 20000,
         'ENGINEERING_WORK': 20000, 'INDUSTRIAL_TRIAL': 20000, 'FRONTIER_STAGED': 1000, 'INITIAL_ONLY': 1}
FUNDED = {'THEORY_EFFORT', 'SYNTHESIS', 'ENGINEERING_WORK', 'INDUSTRIAL_TRIAL', 'FRONTIER_STAGED'}
def fR_proxy(fam, y):
    # funded research effort proxy: no organised R&D before 1700, rising to the fR cap by 1950; Grand Project funded at cap
    if fam == 'FRONTIER_STAGED': return P['factors']['fR']['hi']
    if fam not in FUNDED: return 1.0
    return max(1.0, min(P['factors']['fR']['hi'], 1 + 3 * (y - 1700) / 250))

def pop(y):
    for (a, pa), (b, pb) in zip(POP, POP[1:]):
        if y <= b:
            f = (y - a) / (b - a); return math.exp(math.log(pa) + f * (math.log(pb) - math.log(pa)))
    return POP[-1][1]

def lam(fam, y, wcount):
    if fam == 'INITIAL_ONLY': return 0.0
    fc = max(FC['lo'], min(FC['hi'], math.sqrt(pop(y) / P_REF[fam])))
    return L0[fam] * fc * fR_proxy(fam, y) * (WMUL ** min(WMAX, wcount))

techs = R['techs']
REV = {k: set() for k in techs}
for n, t in techs.items():
    for r in t['routes']:
        for g in r['all_of']:
            for x in g:
                if x.startswith('t:'): REV[x[2:]].add(n)
NO_TECH = [n for n, t in techs.items() if any(all(not x.startswith('t:') for g in r['all_of'] for x in g) for r in t['routes'])]
def run(seed):
    rng = random.Random(seed)
    arrive = {s: -10000.0 for s, t in techs.items() if t['initial'] in ('Y', 'R')}
    T = {s: -math.log(1.0 - rng.random()) for s in techs}
    heap = [(-10000.0, s) for s in arrive]; heapq.heapify(heap)
    done = set()
    def gate_time(t):
        best = None
        for r in t['routes']:
            g_t = -10000.0; ok = True
            for g in r['all_of']:
                cand = [arrive[x[2:]] for x in g if x.startswith('t:') and x[2:] in arrive]
                if any(not x.startswith('t:') for x in g) and not cand: cand = [-10000.0]
                if not cand: ok = False; break
                g_t = max(g_t, min(cand))
            if ok and (best is None or g_t < best[0]): best = (g_t, r)
        return best
    pending = set(techs) - set(arrive)
    first = True
    while heap:
        y, s = heapq.heappop(heap)
        if s in done: continue
        done.add(s)
        cands = (REV[s] | set(NO_TECH)) if first else REV[s]
        first = False
        for n in [c for c in cands if c not in done]:
            t = techs[n]; gt = gate_time(t)
            if gt is None: continue
            g, r = gt
            w = sum(1 for x in r['weighted'] if x.startswith('t:') and x[2:] in arrive and arrive[x[2:]] <= g)
            H, yy = 0.0, g
            while yy < 2600:
                step = 10.0 if yy < 1500 else 1.0
                H += lam(t['discovery_model'], yy, w) * step
                yy += step
                if H >= T[n]: break
            if yy >= 2600: continue
            if n not in arrive or yy < arrive[n]:
                arrive[n] = yy; heapq.heappush(heap, (yy, n))
    return arrive

if __name__ == '__main__':
    runs = int(sys.argv[1]) if len(sys.argv) > 1 else 60
    seed0 = int(sys.argv[2]) if len(sys.argv) > 2 else 7
    targets = {'cultivation': 'CAL-002 cultivation (regional start present)', 'written_record': 'writing', 'bronze_casting': 'bronze',
               'bloomery_iron': 'iron', 'printing_press': 'printing press', 'steam_engine_rotary': 'CAL-009 rotary steam engine',
               'ac_grid': 'AC grid', 'transistor': 'transistor', 'microprocessor': 'microprocessor', 'ftl_metric_framework': 'FTL first stage',
               'ftl_first_demonstration': 'FTL first demonstration'}
    res = {k: [] for k in targets}
    for i in range(runs):
        a = run(seed0 + i)
        for k in targets: res[k].append(a.get(k, float('inf')))
    out = {}
    for k, label in targets.items():
        v = sorted(res[k]); n = len(v)
        q = lambda p: v[min(n - 1, int(p * n))]
        out[k] = {'label': label, 'p10': round(q(0.1)), 'median': round(q(0.5)), 'p90': round(q(0.9)), 'reached': sum(1 for x in v if x != float('inf'))}
        print(f"{label:40s} p10 {out[k]['p10']:>6}  median {out[k]['median']:>6}  p90 {out[k]['p90']:>6}  reached {out[k]['reached']}/{n}")
    ftl = [b - a for a, b in zip(res['ftl_metric_framework'], res['ftl_first_demonstration']) if b != float('inf')]
    ftl.sort()
    if ftl: print(f"CAL-008 FTL project duration: median {ftl[len(ftl)//2]:.0f} y (target 40 to 150)")
    st = sorted(res['steam_engine_rotary']); med = st[len(st)//2] + 10000
    print(f"CAL-009 years from 10,000 BCE to rotary steam: median {med:.0f} (target 9,000 to 13,000)")
    json.dump({'runs': runs, 'targets': out, 'ftl_duration_median': ftl[len(ftl)//2] if ftl else None, 'steam_years_median': med},
              open(os.path.join(ROOT, 'build', 'calibration_precheck.json'), 'w', encoding='utf-8', newline='\n'), indent=1)
