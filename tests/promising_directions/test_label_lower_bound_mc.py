"""P3-08: numeric check of the label lower bound N(P) = kl(P, alpha)/KL(Bern(p1)||Bern(1/2)) used in the economic impossibility result,
on the deployed adaptive-bet e-process with q = 1, truncated at n_max (a valid stopping time)."""
import math
import numpy as np

ALPHA, LAM_MAX, GAMMA, N0 = 0.05, 0.5, 0.97, 10.0


def kl_bin(a, b):
    f = lambda x, y: 0.0 if x == 0 else x * math.log(x / y)
    return f(a, b) + f(1 - a, 1 - b)


def run(p_neg, n_max=800, reps=3000, seed=0):
    rng = np.random.default_rng(seed); hits, stops = 0, []
    for _ in range(reps):
        logw, dn, ds, n = 0.0, 0.0, 0.0, 0
        while n < n_max:
            d = -1 if rng.random() < p_neg else 1; n += 1
            lam = min(max(-ds / (N0 + dn), 0.0), LAM_MAX); logw += math.log(1 - lam * d); dn = GAMMA * dn + 1; ds = GAMMA * ds + d
            if logw >= math.log(1 / ALPHA): hits += 1; break
        stops.append(n)
    return hits / reps, float(np.mean(stops))


def test_expected_labels_respect_wald_bound():
    for p_neg in (0.6, 0.7, 0.8):
        P, EN = run(p_neg)
        kl_alt = kl_bin(1 - p_neg, 0.5)
        assert EN * kl_alt >= kl_bin(P, ALPHA) - 0.15, (p_neg, P, EN, kl_alt * EN, kl_bin(P, ALPHA))
