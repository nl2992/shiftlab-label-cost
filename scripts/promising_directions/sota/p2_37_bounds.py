"""P2-37: information-theoretic label lower bound for any valid rollback detector, and Neyman-Pearson fixed-n power ceiling."""
import json, math
import numpy as np
from scipy.stats import binom


def kl_bern(p, q):
    return p * math.log(p / q) + (1 - p) * math.log((1 - p) / (1 - q))


def wald_lower_bound(p1, alpha=0.05, power=0.8, p0=0.5):
    return kl_bern(power, alpha) / kl_bern(p1, p0)


def np_power(n, p1, alpha=0.05, p0=0.5):
    """Max power of any level-alpha test (randomised) of Bern(p0) vs Bern(p1<p0) from n labels (Neyman-Pearson)."""
    k = np.arange(n + 1)
    # reject for small number of challenger wins; find randomised critical value under p0
    cdf0 = binom.cdf(k, n, p0)
    c = int(np.searchsorted(cdf0, alpha, side="right")) - 1  # largest c with cdf0[c] <= alpha
    size_c = cdf0[c] if c >= 0 else 0.0
    pmf0_next = binom.pmf(c + 1, n, p0)
    gamma = (alpha - size_c) / pmf0_next if pmf0_next > 0 else 0.0
    pw = (binom.cdf(c, n, p1) if c >= 0 else 0.0) + gamma * binom.pmf(c + 1, n, p1)
    return float(pw)


if __name__ == "__main__":
    out = {"wald": {}, "np_power": {}}
    for p1 in (0.4, 0.3, 0.2, 0.1):
        out["wald"][str(p1)] = round(wald_lower_bound(p1), 1)
    for p1 in (0.4, 0.3):
        out["np_power"][str(p1)] = {str(n): round(np_power(n, p1), 3) for n in (5, 8, 12, 25, 50, 100, 250)}
    print(json.dumps(out, indent=1))
