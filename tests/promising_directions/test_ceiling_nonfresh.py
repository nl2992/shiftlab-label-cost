"""P3-07: detection ceiling for a reversal that starts from non-fresh wealth W_tau with m queried labels pending at tau.
Bound: P(rollback within h | F_tau) <= min{ P(m + Bin(max(h-D,0), rho*qbar*p_-) >= k), P(m + Bin(R, p_-) >= k) },
k = max(0, ceil((log(1/alpha) - log W_tau) / log(1 + lam_max))). Simulation: constant bet lam_max (the most favourable bet), all pending labels negative (worst case)."""
import math
import numpy as np
from scipy.stats import binom

ALPHA, LAM = 0.05, 0.5


def bound(W0, m, h, D, rho, qbar, pm, R):
    k = max(0, math.ceil((math.log(1 / ALPHA) - math.log(W0)) / math.log(1 + LAM) - 1e-12))
    if k <= 0:
        return 1.0
    f = lambda n, p: 1.0 if k - m <= 0 else float(binom.sf(k - m - 1, n, p))
    return min(f(max(h - D, 0), rho * qbar * pm), f(R, pm))


def simulate(W0, m, h, D, rho, qbar, pm, R, reps=20000, seed=0):
    rng = np.random.default_rng(seed); hit = 0
    for _ in range(reps):
        logw = math.log(W0) + m * math.log(1 + LAM)                 # m pending negatives released immediately after tau (worst case)
        if logw >= math.log(1 / ALPHA): hit += 1; continue
        used, rel = 0, []                                          # post-onset queries released D events after issue
        for t in range(h):
            if t - D >= 0 and rel and rel[0][0] == t - D:
                pass
            if rng.random() < rho and rng.random() < qbar and used < R:
                used += 1; d = -1 if rng.random() < pm else 1; rel.append((t, d))
            while rel and rel[0][0] + D <= t:
                _, d = rel.pop(0); logw += math.log(1 - LAM * d)
            if logw >= math.log(1 / ALPHA): hit += 1; break
    return hit / reps


def test_bound_holds_and_reduces_to_fresh_case():
    cases = [(1.0, 0, 300, 24, 0.25, 0.3, 0.7, 60), (0.5, 0, 300, 24, 0.25, 0.5, 0.7, 80), (3.0, 2, 300, 24, 0.25, 0.3, 0.6, 40),
             (10.0, 1, 150, 24, 0.25, 0.2, 0.7, 30), (1.0, 3, 200, 10, 0.4, 0.15, 0.55, 50)]
    for c in cases:
        b, e = bound(*c), simulate(*c, reps=4000)
        assert e <= b + 4 * math.sqrt(0.25 / 4000), (c, e, b)
    assert abs(bound(1.0, 0, 10**6, 0, 1.0, 1.0, 0.7, 10**6) - 1.0) < 1e-9
    assert math.ceil(math.log(20) / math.log(1.5)) == 8            # k* = 8 at W_tau = 1, no pending labels
