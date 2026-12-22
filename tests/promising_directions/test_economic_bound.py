"""T01: unit tests and Monte Carlo checks of the corrected economic bound (Proposition 5')."""
import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts" / "promising_directions" / "ijcai27"))
import t01_economic_bound as eb  # noqa: E402


def test_kl_values():
    assert abs(eb.kl_bern(0.8, 0.05) - 1.9065) < 1e-3          # recorded in THEORY_IJCAI.md
    assert abs(eb.kl_bern(0.05, 0.8) - 1.3417) < 1e-3
    assert eb.kl_bern(0.0, 0.5) == math.log(2)
    assert eb.kl_bern(0.3, 0.3) == 0.0


def test_wald_label_numbers():
    n1, n0 = eb.wald_labels(0.8, 0.05, 0.5, 0.6)
    assert abs(n1 - 94.8) < 0.3                                 # 94.8 labels at p1 = 0.4 recorded earlier
    assert abs(n0 - eb.kl_bern(0.05, 0.8) / eb.kl_bern(0.5, 0.6)) < 1e-9


def test_old_numbers_reproduced():
    assert [round(eb.old_min_delta(1.0, H), 2) for H in (300, 1000, 3000)] == [0.18, 0.11, 0.07]
    assert [round(eb.old_min_delta(0.05, H), 2) for H in (300, 1000, 3000)] == [0.43, 0.28, 0.19]


def test_prevalence_weighting_changes_spend():
    # at pi = 1 the two-sided spend reduces to the reversal-world term only
    s1 = eb.spend_lb(1.0, 0.8, 0.05, 0.5, 0.6, 0.05)
    assert abs(s1 - 0.05 * eb.wald_labels(0.8, 0.05, 0.5, 0.6)[0]) < 1e-12
    # at pi = 0.05 the old unweighted spend overstated the bound
    assert eb.spend_lb(0.05, 0.8, 0.05, 0.5, 0.6, 0.05) < 0.05 * eb.wald_labels(0.8, 0.05, 0.5, 0.6)[0]


def test_threshold_monotone():
    for q0 in (0.5, 0.4):
        for pi in (0.05, 0.5):
            d = [eb.min_delta(pi, H, q0=q0) for H in (300, 1000, 3000)]
            assert d[0] > d[1] > d[2]
    for H in (300, 1000):
        d = [eb.min_delta(pi, H) for pi in (0.05, 0.25, 0.5, 0.8, 1.0)]
        assert all(x > y for x, y in zip(d, d[1:]))


def test_best_advantage_at_threshold_is_zero_and_never_beats_grid():
    d = eb.min_delta(0.25, 1000)
    q1 = 0.5 + d / 2
    v, P, a = eb.best_advantage(0.25, 1000, 0.5, q1)
    assert abs(v) < 1e-6
    rng = np.random.default_rng(0)
    for _ in range(2000):
        a_ = rng.uniform(0, 0.05); P_ = rng.uniform(a_, 1)
        assert eb.advantage_ub(0.25, P_, a_, 1000, 0.5, q1) <= v + 1e-6


def _sprt(q, n_max, upper, lower, reps, rng):
    """Truncated SPRT on i.i.d. negative-label indicators with true P(neg) = q; returns (stop count, rejected flag)."""
    llr_neg, llr_pos = math.log(0.6 / 0.5), math.log(0.4 / 0.5)
    S = np.zeros(reps); n = np.zeros(reps, int); rej = np.zeros(reps, bool); alive = np.ones(reps, bool)
    for t in range(1, n_max + 1):
        idx = np.where(alive)[0]
        if idx.size == 0:
            break
        neg = rng.random(idx.size) < q
        S[idx] += np.where(neg, llr_neg, llr_pos); n[idx] = t
        hit = S[idx] >= upper; low = S[idx] <= lower
        rej[idx[hit]] = True
        alive[idx[hit | low]] = False
    return n, rej


def test_monte_carlo_wald_and_net_advantage_across_prevalence():
    rng = np.random.default_rng(123)
    H, D, rho, c_q, c_s = 1000, 24, 0.25, 0.05, 5.0
    q0, q1 = 0.5, 0.6
    reps = 6000
    for upper, lower, n_max in ((math.log(20.0), -2.0, 600), (math.log(8.0), -1.5, 300)):
        n1, rej1 = _sprt(q1, n_max, upper, lower, reps, rng)
        n0, rej0 = _sprt(q0, n_max, upper, lower, reps, rng)
        P, a = rej1.mean(), rej0.mean()
        se1 = n1.std() / math.sqrt(reps); se0 = n0.std() / math.sqrt(reps)
        # conservative plug-in: kl(P, a) rises in P and falls in a on P > a, so use P low and a high (4 standard errors)
        P_lo = max(P - 4 * math.sqrt(P * (1 - P) / reps), 0.0); a_hi = a + 4 * math.sqrt(a * (1 - a) / reps)
        N1 = eb.kl_bern(P_lo, a_hi) / eb.kl_bern(q1, q0)
        N0 = eb.kl_bern(a_hi, P_lo) / eb.kl_bern(q0, q1) if a_hi < P_lo else 0.0
        assert n1.mean() + 4 * se1 >= N1 and n0.mean() + 4 * se0 >= N0, (n1.mean(), N1, n0.mean(), N0)
        g1 = rho * (2 * q1 - 1)
        t_det = n1 / rho + D                                  # one label per 1/rho events, plus delay
        benefit1 = np.where(rej1, g1 * np.maximum(H - t_det, 0) - c_s, 0.0)
        adv1 = benefit1 - c_q * n1
        adv0 = -np.where(rej0, c_s, 0.0) - c_q * n0           # g0 = 0: only the switch cost of a false rollback
        for pi in (0.05, 0.25, 0.5, 0.8):
            real = pi * adv1.mean() + (1 - pi) * adv0.mean()
            se = math.sqrt(pi ** 2 * adv1.var() / reps + (1 - pi) ** 2 * adv0.var() / reps)
            ub = eb.advantage_ub(pi, P, a, H, q0, q1, rho=rho, D=D, c_q=c_q, c_s=c_s)
            assert real <= ub + 4 * se + 1e-9, (pi, real, ub)
            vbest = eb.best_advantage(pi, H, q0, q1, rho=rho, D=D, c_q=c_q, c_s=c_s)[0]
            assert real <= vbest + 4 * se + 1e-9
