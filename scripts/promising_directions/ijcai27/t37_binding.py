"""T37 per T37_PREREGISTRATION.md."""
import sys
import multiprocessing as mp
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
import t01_economic_bound as E, t3x_policy as T  # noqa: E402
ROOT = Path(__file__).resolve().parents[3]
Q0, CQ, CS, PI, B, NW, GRID, DS = 0.5, 0.05, 5.0, 0.05, 200, 4000, 401, 6
MUS = [0.0, 1.0, 2.0, 4.0, 8.0, 16.0, 32.0, 64.0, 128.0, 256.0]
MULT = (1.5, 2.0, 3.0)


def cell(a):
    Hev, m, thr = a; H = Hev // 4; q1 = 0.5 + m * thr / 2
    rel = np.minimum(np.arange(H)[None, :] + DS, H) * np.ones((NW, 1), int)
    for mu in MUS:
        act = T.solve(H, B, Q0, q1, CQ, CS, mu, GRID)
        s, rbf, rev = T.run(act, H, B, Q0, q1, CQ, CS, PI, NW, 174000, rel, 0, GRID)
        s2, rbf2, rev2 = T.run(act, H, B, Q0, q1, CQ, CS, PI, NW, 175000, rel, 0, GRID)
        fr, fr2 = rbf[~rev].mean(), rbf2[~rev2].mean()
        if (fr <= 0.05 and fr2 <= 0.05) or mu == MUS[-1]:
            v = E.best_advantage(PI, Hev, Q0, q1, alpha=0.05, c_q=CQ)[0]
            return Hev, m, thr, mu, float(fr), float(fr2), float(s2.mean()), float(s2.std(ddof=1) / np.sqrt(NW)), float(v)


if __name__ == "__main__":
    thr = {Hev: E.min_delta(PI, Hev, q0=Q0, c_q=CQ) for Hev in (1000, 3000)}
    cells = [(Hev, m, thr[Hev]) for Hev in (1000, 3000) for m in MULT]
    with mp.get_context("fork").Pool(6) as p: res = p.map(cell, cells)
    L = ["# T37 feasible constrained policy near the Proposition 5 thresholds, B = 200 (q0 0.5, c_q 0.05, pi 0.05, delay 6 steps; false-rollback <= 0.05 on selection and report seeds)", "",
         "| H events | multiplier | Delta | mu | false-rollback (sel.) | (report) | saving +- SE | z | bound | bound / saving |", "|---|---|---|---|---|---|---|---|---|---|"]
    r2 = {}
    for Hev, m, t, mu, fr, fr2, s, se, v in res:
        ratio = v / s if s > 0.05 else float("nan"); r2[(Hev, m)] = ratio
        L.append(f"| {Hev} | {m} | {m * t:.3f} | {mu} | {fr:.3f} | {fr2:.3f} | {s:.2f} +- {se:.2f} | {(s / se if se > 0 else 0):.1f} | {v:.2f} | {('%.2f' % ratio) if ratio == ratio else 'n.r.'} |")
    ok = all(r2[(Hev, 2.0)] <= 2 for Hev in (1000, 3000))
    L += ["", "Reading (preregistered): " + ("near-tight in value (bound / saving <= 2 at m = 2 for both H)" if ok else "not near-tight in value; the paper states the observed factors (loose for feasible monitors)")]
    (ROOT / "docs/promising_directions/ijcai27/T37_RESULTS.md").write_text("\n".join(L) + "\n"); print("\n".join(L))
