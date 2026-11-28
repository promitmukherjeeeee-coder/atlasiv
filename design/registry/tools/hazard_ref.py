#!/usr/bin/env python3
"""Reference model for TIDR discovery hazards and capacity (Doctrine 24.4 to 24.7).

This is a specification aid, not engine code. It shows the integer arithmetic the C# core must reproduce:
  * hazards in Q32.32 fixed point per day; cumulative hazard H is a sum over exact event intervals (ADR-011/012)
  * the threshold T = -ln(1-U) is drawn once per (seed, actor, node, route, attempt) from a counter RNG (ADR-006)
  * an episode fires at the first time H >= T; no reroll ever happens while the attempt is open
  * capacity chain: installed >= available >= feasible >= realised >= saleable >= delivered
Run: python3 tools/hazard_ref.py   (runs the TD tests and exits non-zero on failure)
"""
import sys

ONE = 1 << 32           # Q32.32
MASK64 = (1 << 64) - 1

def splitmix64(x):
    x = (x + 0x9E3779B97F4A7C15) & MASK64
    z = x
    z = ((z ^ (z >> 30)) * 0xBF58476D1CE4E5B9) & MASK64
    z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & MASK64
    return z ^ (z >> 31)

def counter_u(seed, *keys):
    """Counter-based uniform in [0, 1) as Q0.32: a pure function of its keys (stand-in for the ADR-006 generator)."""
    h = seed & MASK64
    for k in keys: h = splitmix64(h ^ (k & MASK64))
    return h >> 32

LN2_Q32 = 2977044472    # ln 2 in Q32 (round(0.6931471805599453 * 2**32))

def ln_q32(x_q32):
    """Natural log of x in (0, 1] given as Q0.32 (x_q32 in 1..2**32), result Q32.32 (<= 0). Integer only."""
    assert 0 < x_q32 <= ONE
    # normalise x = m * 2^-e with m in [0.5, 1)
    e = 0; m = x_q32
    while m < (ONE >> 1): m <<= 1; e += 1
    # ln m via atanh series: ln m = 2 atanh((m-1)/(m+1)), z in [-1/3, 0]
    num = (m - ONE) << 32; den = m + ONE
    z = num // den if num >= 0 else -((-num) // den)
    z2 = (z * z) >> 32
    term = z; acc = 0; k = 1
    while term != 0 and k < 60:
        acc += term // k
        term = (term * z2) >> 32
        k += 2
    return 2 * acc - e * LN2_Q32

def threshold_q32(seed, actor, node, route, attempt):
    u = counter_u(seed, actor, node, route, attempt)       # U in [0,1)
    one_minus = ONE - u                                     # in (0, 1]
    return -ln_q32(one_minus)                               # T = -ln(1-U) >= 0

def factor_product(G, lam0, factors):
    """lambda = G * lam0 * prod(f): all Q32.32; each factor is clamped to its declared bound [lo, hi]."""
    if not G: return 0
    lam = lam0
    for f, lo, hi in factors:
        f = max(lo, min(hi, f))
        lam = (lam * f) >> 32
    return lam

def integrate(segments):
    """segments: list of (days, lambda_per_day_q32) for exact event intervals. Returns H in Q32.32."""
    return sum(d * lam for d, lam in segments)

def first_crossing(segments, T):
    """Day offset (integer days, ceiling inside the segment) at which H first reaches T, else None."""
    H, t = 0, 0
    for d, lam in segments:
        if lam > 0 and H + d * lam >= T:
            need = T - H
            return t + -(-need // lam)
        H += d * lam; t += d
    return None

def capacity_chain(installed, availability, site_ok, inputs_ratio, services_ratio, demand, transport):
    """Integer capacity chain in output units per interval. Ratios are Q32.32 in [0, 1]."""
    available = (installed * availability) >> 32
    feasible = available if site_ok else 0
    realised = (feasible * min(inputs_ratio, services_ratio)) >> 32
    saleable = min(realised, demand)
    delivered = min(saleable, transport)
    return installed, available, feasible, realised, saleable, delivered

def q(x): return int(round(x * ONE))

def tests():
    fails = []
    def check(name, cond):
        print(('PASS ' if cond else 'FAIL ') + name)
        if not cond: fails.append(name)
    # TD-01 ln accuracy
    import math
    worst = max(abs(ln_q32(q(x)) / ONE - math.log(q(x) / ONE)) for x in [1e-6, 0.01, 0.1, 0.3, 0.5, 0.7, 0.9, 0.999, 1.0])
    check(f'TD-01 integer ln within 1e-6 of float ln of the same Q32 input (worst {worst:.2e})', worst < 1e-6)
    # TD-02 threshold is a pure function of its keys: same keys, same threshold; no reroll
    a = threshold_q32(42, 7, 1001, 0, 0); b = threshold_q32(42, 7, 1001, 0, 0)
    c = threshold_q32(42, 7, 1001, 0, 1)
    check('TD-02 threshold reproducible, new attempt draws new threshold', a == b and a != c)
    # TD-03 interval split invariance: H over [0,30) equals H over [0,12)+[12,30)
    lam = q(0.002)
    check('TD-03 cumulative hazard is split-invariant', integrate([(30, lam)]) == integrate([(12, lam), (18, lam)]))
    # TD-04 gate closed means zero hazard regardless of factors
    check('TD-04 closed gate gives zero hazard', factor_product(False, q(0.05), [(q(3.0), q(0.1), q(4.0))]) == 0)
    # TD-05 factor clamping
    lam_hi = factor_product(True, q(0.01), [(q(100.0), q(0.1), q(4.0))])
    check('TD-05 factors clamp to declared bounds', lam_hi == (q(0.01) * q(4.0)) >> 32)
    # TD-06 empirical survival matches 1 - exp(-H): 20,000 actors, constant hazard, expected crossings by day 365
    lam = q(0.002); N = 20000; days = 365
    hits = sum(1 for i in range(N) if first_crossing([(days, lam)], threshold_q32(9, i, 5, 0, 0)) is not None)
    expected = 1 - math.exp(-0.002 * days)
    check(f'TD-06 crossing share {hits/N:.4f} matches 1-exp(-H) {expected:.4f} within 1.5 pct pts', abs(hits/N - expected) < 0.015)
    # TD-07 crossing time does not depend on how the timeline is segmented
    T = threshold_q32(3, 1, 2, 0, 0)
    t1 = first_crossing([(5000, q(0.003))], T)
    t2 = first_crossing([(1, q(0.003))] * 5000, T)
    check('TD-07 crossing day independent of segmentation', t1 == t2)
    # TD-08 capacity chain is monotone non-increasing
    ch = capacity_chain(1000, q(0.9), True, q(0.8), q(0.95), 600, 550)
    check(f'TD-08 capacity chain monotone {ch}', all(ch[i] >= ch[i+1] for i in range(5)))
    # TD-09 infeasible site zeroes everything downstream
    ch = capacity_chain(1000, q(0.9), False, q(1.0), q(1.0), 10**9, 10**9)
    check('TD-09 infeasible site gives zero feasible and delivered', ch[2] == 0 and ch[5] == 0)
    return fails

if __name__ == '__main__':
    f = tests()
    print(f'{9-len(f)}/9 passed')
    sys.exit(1 if f else 0)
