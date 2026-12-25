"""T69 per T69_PREREGISTRATION.md: onset law from n reversal paths."""
import json, multiprocessing as mp, sys
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import t68_pilot_law as Q  # noqa: E402
import t67_timing_bound as B  # noqa: E402
import t64_screen_robust as R  # noqa: E402
import t48_benchmark as T  # noqa: E402
bc = Q.bc; _orig = bc._reversed_mask


class Open:
    """Forces the reversal-world gate (the first uniform draw) open."""
    def __init__(s, r): s.r = r; s.n = 0
    def random(s, *a):
        s.n += 1
        return 0.0 if s.n == 1 and not a else s.r.random(*a)
    def __getattr__(s, k): return getattr(s.r, k)


bc._reversed_mask = lambda sp, rng: _orig(sp, rng) if sp.process == "markov" else _orig(sp, Open(rng))


def job(a):
    d, p, c, pi = a; o = {}
    for n in (10, 30, 100):
        o[n] = [B.timing_bound(d, pi, Q.Mdraws(d, p, [c, 6900 + n, rep], n)[0]) if True else 0.0 for rep in range(20)]
    return o


if __name__ == "__main__":
    cells = T.design(); sav = json.load(open(Q.OUT / "T67_cells.json"))
    Y = [r for p in Q.PROCS for r in sav[p]]; pay = np.array([y["verdict"] == "pays" for y in Y]); lo = np.array([y["ci"][0] for y in Y])
    J = [(d, p, c, sav[p][c]["frac"] if p == "markov" else d["pi"]) for p in Q.PROCS for c, d in enumerate(cells)]
    with mp.get_context("fork").Pool(9) as P: X = P.map(job, J, chunksize=8)
    L = ["# T69 results: onset law from n reversal paths (bounds only)", "", "| paths | mean pooled area | 5th percentile | mean intervals above | mean payers excluded | mean cells excluded |", "|---|---|---|---|---|---|"]
    for n in (10, 30, 100):
        a = np.array([x[n] for x in X]); aucs = [R.auc(a[:, j], pay) for j in range(20)]
        L.append(f"| {n} | {np.mean(aucs):.3f} | {np.percentile(aucs, 5):.3f} | {(lo[:, None] > a).sum() / 20:.1f} | {(pay[:, None] & (a <= 0)).sum() / 20:.1f} | {(a <= 0).sum() / 20:.0f} |")
    (HERE.parents[2] / "docs/promising_directions/ijcai27/T69_RESULTS.md").write_text("\n".join(L) + "\n"); print("\n".join(L))
