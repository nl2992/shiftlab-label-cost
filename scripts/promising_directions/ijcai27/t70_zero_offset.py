"""T70 per T70_PREREGISTRATION.md: timing-aware bound with zero delay offset."""
import json, multiprocessing as mp, sys
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import t68_pilot_law as Q  # noqa: E402
B, R, T = Q.B, Q.R, Q.T


def job(a):
    d, p, c = a; e = dict(d); e["delay"] = 0
    M, f = Q.Mdraws(e, p, [c, 3001], 1500)
    return B.timing_bound(d, f if p == "markov" else d["pi"], M)


if __name__ == "__main__":
    cells = T.design(); sav = json.load(open(Q.OUT / "T67_cells.json")); t68 = json.load(open(Q.OUT / "T68_cells.json"))
    with mp.get_context("fork").Pool(9) as P: v = np.array(P.map(job, [(d, p, c) for p in Q.PROCS for c, d in enumerate(cells)], chunksize=8))
    Y = [r for p in Q.PROCS for r in sav[p]]; pay = np.array([y["verdict"] == "pays" for y in Y]); lo = np.array([y["ci"][0] for y in Y]); s = np.array([y["saving"] for y in Y])
    f = np.array([r["full"] for p in Q.PROCS for r in t68[p]])
    L = ["# T70 results: zero delay offset", "", "| bound | pooled area | intervals above | point savings above | cells with no positive value | payers among them |", "|---|---|---|---|---|---|"]
    for n, x in (("offset 0 (T70)", v), ("offset D*rho (T68)", f)):
        L.append(f"| {n} | {R.auc(x, pay):.3f} | {(lo > x).sum()} | {(s > x).sum()} | {(x <= 0).sum()} | {(pay & (x <= 0)).sum()} |")
    L.append(f"\nMedian shift of the bound {np.median(v - f):.3f}, maximum {(v - f).max():.3f}.")
    (HERE.parents[2] / "docs/promising_directions/ijcai27/T70_RESULTS.md").write_text("\n".join(L) + "\n"); print("\n".join(L))
