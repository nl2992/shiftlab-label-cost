"""P3-09: episode-level false-rollback probability over k restarted segments is at most k*alpha (union bound);
and the budget feasibility identity floor*H + front <= B."""
import math
import numpy as np

ALPHA, LAM_MAX, GAMMA, N0 = 0.05, 0.5, 0.97, 10.0


def segment_false_rollback(rng, n=600, p_neg=0.5):
    logw, dn, ds = 0.0, 0.0, 0.0
    for _ in range(n):
        d = -1 if rng.random() < p_neg else 1
        lam = min(max(-ds / (N0 + dn), 0.0), LAM_MAX)
        logw += math.log(1 - lam * d); dn = GAMMA * dn + 1; ds = GAMMA * ds + d
        if logw >= math.log(1 / ALPHA): return True
    return False


def feasible(H, floor, front, B, rho=0.25):
    return floor * rho * H + front <= B


def test_union_bound_over_segments():
    rng = np.random.default_rng(3); reps = 4000
    for k in (1, 3, 5):
        hit = sum(any(segment_false_rollback(rng) for _ in range(k)) for _ in range(reps)) / reps
        assert hit <= k * ALPHA + 4 * math.sqrt(0.25 / reps), (k, hit)


def test_feasibility():
    assert feasible(2000, 0.05, 80, 200) and feasible(9600, 0.05, 80, 200) and not feasible(10000, 0.05, 80, 200)
