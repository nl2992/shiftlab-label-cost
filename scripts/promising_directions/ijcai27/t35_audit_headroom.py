"""T35 per T35_PREREGISTRATION.md."""
import json, sys
import multiprocessing as mp
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
import t01_economic_bound as E, t3x_policy as T  # noqa: E402
ROOT = Path(__file__).resolve().parents[3]
meta = json.load(open(ROOT / "docs/promising_directions/ijcai27/T31_META.json"))
Q0, Q1, H, B, CQ, CS, RHO, DEL, NW = meta["q0"], 0.635, 185, 200, 0.05, 5.0, 0.253, 24, 4000
MUS = [0.0, 1.0, 2.0, 4.0, 8.0, 16.0, 32.0, 64.0]


def release_matrix(nw, seed):
    rng = np.random.default_rng(seed)
    pos = np.cumsum(rng.geometric(RHO, (nw, H)), axis=1)
    rel = np.empty((nw, H), int)
    for i in range(nw): rel[i] = np.searchsorted(pos[i], pos[i] + DEL)       # = H when beyond the horizon
    return rel


def cell(a):
    pi, onset = a
    relS, relR = release_matrix(NW, 170001), release_matrix(NW, 171001)
    for mu in MUS:
        act = T.solve(H, B, Q0, Q1, CQ, CS, mu, 801)
        s, rbf, rev = T.run(act, H, B, Q0, Q1, CQ, CS, pi, NW, 170000, relS, onset)
        if rbf[~rev].mean() <= 0.05 or mu == MUS[-1]:
            s2, rbf2, rev2 = T.run(act, H, B, Q0, Q1, CQ, CS, pi, NW, 171000, relR, onset)
            return pi, onset, mu, float(rbf[~rev].mean()), float(rbf2[~rev2].mean()), float(s2.mean()), float(s2.std(ddof=1) / np.sqrt(NW))


if __name__ == "__main__":
    cells = [(pi, on) for on in (0, 28) for pi in (0.02, 0.04, 0.063, 0.10, 0.17, 0.25)]
    with mp.get_context("fork").Pool(9) as p: res = p.map(cell, cells)
    L = ["# T35 headroom at the audit's parameters (q0 %.4f, Delta 0.27, 185 steps = 730 events, c_q 0.05, c_s 5, B 200, delay 24 events on event positions)" % Q0, "",
         "| onset model | pi | mu | false-rollback (selection) | (report) | saving over Stop +- SE | z | bound (T26-B form, 730 events) |", "|---|---|---|---|---|---|---|---|"]
    out = {}
    for pi, on, mu, fr, fr2, s, se in res:
        v = E.best_advantage(pi, 730, Q0, Q1, alpha=0.05, c_q=CQ, rho=RHO)[0]
        out[(pi, on)] = (s, se)
        L.append(f"| {'from promotion' if on == 0 else 'onset at step 28'} | {pi} | {mu} | {fr:.3f} | {fr2:.3f} | {s:.2f} +- {se:.2f} | {s / se:.1f} | {v:.2f} |")
    for on in (0, 28):
        s, se = out[(0.063, on)]
        L.append(f"\nAt pi 0.063, {'from promotion' if on == 0 else 'onset at step 28'}: saving {s:.2f} +- {se:.2f} ({'exceeds' if s > 2 * se else 'does not exceed'} 2 SE).")
    (ROOT / "docs/promising_directions/ijcai27/T35_RESULTS.md").write_text("\n".join(L) + "\n"); print("\n".join(L))
