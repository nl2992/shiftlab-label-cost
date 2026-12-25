"""T55 per T55_PREREGISTRATION.md: level of the rollback e-process under variable and out-of-order label release."""
import math, sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
from bench_core import wilson  # noqa: E402
OUT = Path(__file__).resolve().parents[3] / "docs/promising_directions/ijcai27"
H, KAPPA, Q0, N, ALPHA = 500, 0.3, 0.5, 4000, 0.05


def world(rng, regime):
    d = np.where(rng.random(H) < Q0, -1, 1)           # -1: challenger loses; mean 0 at q0 = 0.5
    q = np.flatnonzero(rng.random(H) < KAPPA)
    dq = d[q]
    if regime == "A": delay = np.full(len(q), 6.0)
    elif regime in ("B", "E"): delay = rng.integers(1, 31, len(q)).astype(float)
    else: delay = np.where(dq == -1, 1.0, 40.0)
    rel = q + delay
    if regime in ("A", "B", "C"):                       # FIFO: never released before an earlier-issued label
        rel = np.maximum.accumulate(rel)
    order = np.lexsort((q, rel))                        # release order, ties by issue order
    return dq[order]


def crosses(labels):
    logw, S, n = 0.0, 0.0, 0.0
    thr = math.log(1 / ALPHA)
    for dd in labels:
        lam = min(max(-S / (n + 10.0), 0.0), 0.5)
        logw += math.log(1 - lam * dd); S += dd; n += 1
        if logw >= thr: return True
    return False


L = ["# T55 results: level under variable and out-of-order release", "", "Preregistration: T55_PREREGISTRATION.md. H 500 steps, query probability 0.3, q0 0.5 (null boundary), alpha 0.05, 4000 worlds per regime, plug-in bet cap 0.5.", "",
     "| regime | release | crossing frequency [95% CI] | within level 0.05 |", "|---|---|---|---|"]
desc = {"A": "constant delay 6, FIFO", "B": "uniform 1..30, label-independent, FIFO", "C": "outcome-dependent (1 or 40), FIFO", "D": "outcome-dependent (1 or 40), not FIFO", "E": "uniform 1..30, label-independent, not FIFO"}
for r in "ABCDE":
    rng = np.random.default_rng(1400000)
    k = sum(crosses(world(rng, r)) for _ in range(N))
    lo, hi = wilson(k, N)
    L.append(f"| {r} | {desc[r]} | {k / N:.4f} [{lo:.4f}, {hi:.4f}] | {'yes' if hi <= ALPHA + 1e-9 or k / N <= ALPHA else 'no'} |")
(OUT / "T55_RESULTS.md").write_text("\n".join(L) + "\n"); print("\n".join(L))
