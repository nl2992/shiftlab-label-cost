"""T71b (post-run correction disclosed): exclusion with m = the essential supremum of M over the generator support.
For geometric and uniform onsets the supremum is attained by onset 0 (a permanent reversal from the start, i.e. the immediate path); for gradual onset by the gradual path with onset 0. The sampled maximum used in T71 can fall below it."""
import json, multiprocessing as mp, sys
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import t71_exact_exclusion as X  # noqa: E402
Q, B, T, R = X.Q, X.B, X.T, X.R
import bench_core as bc  # noqa: E402


def m_support(d, proc, c):
    e = dict(d); e["delay"] = 0
    M, f = Q.Mdraws(e, proc, [c, 3001], 1500)
    top = float(M.max()) if len(M) else 0.0
    sp = B.spec(e, "gradual" if proc == "gradual" else "immediate")
    if proc in ("geometric", "uniform", "gradual"):
        H = sp.H; q = np.full(H, sp.q0); q1 = 1 - sp.p1
        if proc == "gradual":
            ramp = max(H // 4, 1); w = np.clip(np.arange(H) / ramp, 0, 1); q = sp.q0 + w * (q1 - sp.q0)
        else:
            q = np.full(H, q1)
        s = np.append(np.cumsum((2 * q - 1)[::-1])[::-1], 0.0); top = max(top, float(s.max()))
    return top, f


def job(a):
    d, p, c = a; m, f = m_support(d, p, c); pi = f if p == "markov" else d["pi"]
    return X.positive(d, pi, m)


if __name__ == "__main__":
    cells = X.T.design() if hasattr(X.T, "design") else None
    cells = X.T.design(); t68 = json.load(open(X.Q.OUT / "T68_cells.json")); sav = json.load(open(X.Q.OUT / "T67_cells.json"))
    with mp.get_context("fork").Pool(9) as P: pos = np.array(P.map(job, [(d, p, c) for p in X.Q.PROCS for c, d in enumerate(cells)], chunksize=8))
    full = np.array([r["full"] for p in X.Q.PROCS for r in t68[p]]); pay = np.array([r["verdict"] == "pays" for p in X.Q.PROCS for r in sav[p]])
    L = ["# T71b results: exclusion with the support supremum of M", "", f"Cells excluded {int((~pos).sum())} (T71 with the sampled maximum: 199); payers among them {int((pay & ~pos).sum())}; cells where the verdicts of the support criterion and the sampled-quantile bound differ {int((pos != (full > 0)).sum())}."]
    (X.Q.OUT / "T71B_RESULTS.md").write_text("\n".join(L) + "\n"); print("\n".join(L))
