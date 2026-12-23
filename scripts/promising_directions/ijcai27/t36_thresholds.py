"""T36 per T36_PREREGISTRATION.md."""
import sys
import multiprocessing as mp
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
import t01_economic_bound as E, t3x_policy as T  # noqa: E402
ROOT = Path(__file__).resolve().parents[3]
Q0, CQ, CS, RHO, PI, B, NW, GRID, DS = 0.5, 0.05, 5.0, 0.25, 0.05, 100, 4000, 401, 6
MUS = [0.0, 1.0, 2.0, 4.0, 8.0, 16.0, 32.0, 64.0, 128.0]
MULT = (1.0, 1.25, 1.5, 2.0, 3.0)


def cell(a):
    Hev, m, thr = a; H = Hev // 4; q1 = 0.5 + m * thr / 2
    rel = np.minimum(np.arange(H)[None, :] + DS, H) * np.ones((NW, 1), int)
    for mu in MUS:
        act = T.solve(H, B, Q0, q1, CQ, CS, mu, GRID)
        s, rbf, rev = T.run(act, H, B, Q0, q1, CQ, CS, PI, NW, 172000, rel, 0, GRID)
        if rbf[~rev].mean() <= 0.05 or mu == MUS[-1]:
            s2, rbf2, rev2 = T.run(act, H, B, Q0, q1, CQ, CS, PI, NW, 173000, rel, 0, GRID)
            return Hev, m, thr, mu, float(rbf[~rev].mean()), float(rbf2[~rev2].mean()), float(s2.mean()), float(s2.std(ddof=1) / np.sqrt(NW))


if __name__ == "__main__":
    thr = {Hev: E.min_delta(PI, Hev, q0=Q0, c_q=CQ) for Hev in (1000, 3000)}
    print(thr, flush=True)
    cells = [(Hev, m, thr[Hev]) for Hev in (1000, 3000) for m in MULT]
    with mp.get_context("fork").Pool(10) as p: res = p.map(cell, cells)
    L = ["# T36 feasible constrained policy near the Proposition 5 thresholds (q0 0.5, c_q 0.05, pi 0.05, delay 6 steps, B 100)", "",
         "| H events | Delta* | multiplier | Delta | mu | false-rollback (sel.) | (report) | saving +- SE | z |", "|---|---|---|---|---|---|---|---|---|"]
    first = {}
    for Hev, m, t, mu, fr, fr2, s, se in res:
        L.append(f"| {Hev} | {t:.3f} | {m} | {m * t:.3f} | {mu} | {fr:.3f} | {fr2:.3f} | {s:.2f} +- {se:.2f} | {(s / se if se > 0 else 0):.1f} |")
        if se > 0 and s > 2 * se and Hev not in first: first[Hev] = m
    L += [""] + [f"H = {Hev}: smallest multiplier with saving above 2 SE: {first.get(Hev, 'none up to 3')}" for Hev in (1000, 3000)]
    ok = all(first.get(Hev, 99) <= 1.5 for Hev in (1000, 3000))
    L.append("Reading (preregistered): " + ("near-tight (both smallest multipliers at most 1.5)" if ok else "not shown near-tight; smallest multipliers reported above"))
    (ROOT / "docs/promising_directions/ijcai27/T36_RESULTS.md").write_text("\n".join(L) + "\n"); print("\n".join(L))
