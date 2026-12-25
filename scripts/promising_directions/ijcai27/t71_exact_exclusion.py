"""T71: exact exclusion criterion for the bound (Corollary), checked against the grid maximum; plus the valid no-spend area.
The objective f(a,P) is jointly concave (kl is jointly convex) with f(0,0)=0, so sup f > 0 iff some ray a = theta P, P -> 0 has positive slope:
 pi (m - c_s) > (1-pi) theta c_s + c_q [pi (log(1/theta) - 1 + theta)/KL1 + (1-pi)(theta log theta - theta + 1)/KL0], some theta in (0,1].
Here m = g(H-D) (Proposition 5) or the essential supremum of M (Proposition 9)."""
import json, multiprocessing as mp, sys
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import t68_pilot_law as Q  # noqa: E402
B, R, T = Q.B, Q.R, Q.T
TH = np.concatenate([np.logspace(-9, -1, 400), np.linspace(0.1, 1.0, 500)])


def kl(x, y): return x * np.log(x / y) + (1 - x) * np.log((1 - x) / (1 - y))


def positive(d, pi, m):
    q0, q1 = 0.3, 1 - d["p1"]; K1, K0 = kl(q1, q0), kl(q0, q1)
    rhs = (1 - pi) * TH * d["cs"] + d["cq"] * (pi * (np.log(1 / TH) - 1 + TH) / K1 + (1 - pi) * (TH * np.log(TH) - TH + 1) / K0)
    return bool((pi * (m - d["cs"]) > rhs).any())


def job(a):
    d, p, c = a; M, f = Q.Mdraws(d, p, [c, 3001], 1500); pi = f if p == "markov" else d["pi"]
    if len(M) < 5: return (False, float('nan'))
    return (positive(d, pi, float(M.max())), pi * float(np.maximum(M - d['cs'], 0).sum()) / 1500 * (1500 / max(len(M), 1)) * 1.0 if False else pi * float(np.maximum(M - d['cs'], 0).mean()))


if __name__ == "__main__":
    cells = T.design(); t68 = json.load(open(Q.OUT / "T68_cells.json")); sav = json.load(open(Q.OUT / "T67_cells.json"))
    # Proposition 5 (V*) on the 128 cells
    v = [R.V_of(d) > 0 for d in cells]; ex = [positive(d, d["pi"], d["rho"] * (2 * (1 - d["p1"]) - 1) * (d["T"] - d["delay"])) for d in cells]
    L = ["# T71 results: exact exclusion criterion", "", f"Proposition 5 on the 128 cells: grid maximum positive in {sum(v)}, exact criterion positive in {sum(ex)}, disagreements {sum(a != b for a, b in zip(v, ex))}."]
    with mp.get_context("fork").Pool(9) as P: out = P.map(job, [(d, p, c) for p in Q.PROCS for c, d in enumerate(cells)], chunksize=8)
    pos = np.array([o[0] for o in out]); nsv = np.array([o[1] for o in out])
    full = np.array([r["full"] for p in Q.PROCS for r in t68[p]]); pay = np.array([r["verdict"] == "pays" for p in Q.PROCS for r in sav[p]])
    L.append(f"Proposition 9 on the 1152 cells (m = largest sampled M): exact criterion excludes {int((~pos).sum())}, grid bound with no positive value {int((full <= 0).sum())}, disagreements {int((pos != (full > 0)).sum())}, payers among excluded {int((pay & ~pos).sum())}.")
    ok = ~np.isnan(nsv)
    L.append(f"Valid no-spend bound pi E[(M-c_s)^+]: pooled area {R.auc(nsv[ok], pay[ok]):.3f}, cells with value 0: {int((nsv[ok] <= 0).sum())}.")
    (HERE.parents[2] / "docs/promising_directions/ijcai27/T71_RESULTS.md").write_text("\n".join(L) + "\n"); print("\n".join(L))
