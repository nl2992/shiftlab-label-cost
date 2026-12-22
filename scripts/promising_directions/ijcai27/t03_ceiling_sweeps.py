"""T03 (P3-14C): detection ceiling (Theorem 2'') against simulated rollback probability.

Preregistered reading rule (fixed before the run):
 - VIOLATION: any cell with simulated power > bound + 4 binomial SE -> stop, find the proof or simulation error.
 - TRACKS: median (bound - power_maxbet) over cells with bound in (0.02, 0.98) is <= 0.10 -> promote the bound.
 - RULES OUT: >= 3 cells with bound <= 0.01 -> keep as an impossibility result.
 - otherwise: the bound is loose and explains no failure regime -> demote.
power_maxbet: constant bet lam_max (the proof's most favourable bet). power_adaptive: the deployed adaptive-bet e-process.
Baseline cell: W0 1, m 0, R 100, D 24, p_win 0.3 (p_- 0.7), h 500, rho 0.25, qbar 0.5.  Sweeps: one factor at a time, then two 2-D grids.
"""
import json
import math
import sys
from pathlib import Path

import numpy as np
from scipy.stats import binom

ALPHA, LAM, GAMMA, N0 = 0.05, 0.5, 0.97, 10.0
BASE = dict(W0=1.0, m=0, R=100, D=24, pwin=0.3, h=500, rho=0.25, qbar=0.5)


def bound(W0, m, R, D, pwin, h, rho, qbar):
    pm = 1 - pwin
    k = max(0, math.ceil((math.log(1 / ALPHA) - math.log(W0)) / math.log(1 + LAM) - 1e-12))
    if k <= 0:
        return 1.0
    f = lambda n, p: 1.0 if k - m <= 0 else float(binom.sf(k - m - 1, n, p))
    return min(f(max(h - D, 0), rho * qbar * pm), f(R, pm))


def simulate(W0, m, R, D, pwin, h, rho, qbar, reps=4000, seed=0, adaptive=False):
    rng = np.random.default_rng(seed)
    pm = 1 - pwin
    thr = math.log(1 / ALPHA)
    logw = np.full(reps, math.log(W0) + m * math.log(1 + LAM))
    hit = logw >= thr
    used = np.zeros(reps, int)
    dn = np.zeros(reps); ds = np.zeros(reps)
    ev = np.zeros((h, reps), np.int8)
    for t in range(h):
        do = (rng.random(reps) < rho) & (rng.random(reps) < qbar) & (used < R)
        used += do
        neg = rng.random(reps) < pm
        ev[t] = np.where(do, np.where(neg, -1, 1), 0)
        s = t - D
        if s < 0:
            continue
        d = ev[s].astype(float)
        live = (d != 0) & ~hit
        lam = np.clip(-ds / (N0 + dn), 0.0, LAM) if adaptive else np.full(reps, LAM)
        logw = np.where(live, logw + np.log(1 - lam * d), logw)
        upd = d != 0
        dn = np.where(upd, GAMMA * dn + 1, dn); ds = np.where(upd, GAMMA * ds + d, ds)
        hit |= logw >= thr
    return float(hit.mean())


def run_cell(c, reps):
    b = bound(**c)
    pm = simulate(**c, reps=reps, adaptive=False)
    pa = simulate(**c, reps=reps, adaptive=True, seed=1)
    se = math.sqrt(0.25 / reps)
    return dict(**c, bound=b, power_maxbet=pm, power_adaptive=pa, violation=bool(max(pm, pa) > b + 4 * se))


SWEEPS = dict(W0=[0.25, 0.5, 1, 3, 10], R=[10, 25, 50, 100, 200], m=[0, 1, 3, 8], D=[0, 5, 24, 100],
              pwin=[0.1, 0.2, 0.3, 0.4, 0.45], h=[100, 300, 500, 1000])


def main(reps=4000):
    cells = []
    for k, vals in SWEEPS.items():
        for v in vals:
            c = dict(BASE); c[k] = v
            r = run_cell(c, reps); r["sweep"] = k; cells.append(r)
    for R in (10, 25, 50, 100):          # budget x strength near the feasibility boundary
        for pw in (0.1, 0.3, 0.45):
            c = dict(BASE, R=R, pwin=pw); r = run_cell(c, reps); r["sweep"] = "R x pwin"; cells.append(r)
    for D in (0, 24, 100):               # delay x horizon
        for h in (100, 300, 1000):
            c = dict(BASE, D=D, h=h); r = run_cell(c, reps); r["sweep"] = "D x h"; cells.append(r)
    return cells


def summarise(cells):
    viol = [c for c in cells if c["violation"]]
    mid = [c for c in cells if 0.02 < c["bound"] < 0.98]
    gap = float(np.median([c["bound"] - c["power_maxbet"] for c in mid])) if mid else float("nan")
    gap_ad = float(np.median([c["bound"] - c["power_adaptive"] for c in mid])) if mid else float("nan")
    ruled = [c for c in cells if c["bound"] <= 0.01]
    if viol:
        verdict = "VIOLATION"
    elif mid and gap <= 0.10:
        verdict = "TRACKS"
    elif len(ruled) >= 3:
        verdict = "RULES OUT"
    else:
        verdict = "LOOSE"
    return dict(verdict=verdict, n_cells=len(cells), n_violations=len(viol), n_mid=len(mid), median_gap_maxbet=gap,
                median_gap_adaptive=gap_ad, n_ruled_out=len(ruled))


if __name__ == "__main__":
    cells = main()
    s = summarise(cells)
    dest = Path(__file__).resolve().parents[3] / "docs" / "promising_directions" / "ijcai27"
    (dest / "T03_CEILING.json").write_text(json.dumps(dict(summary=s, cells=cells), indent=1))
    L = ["# T03 detection ceiling against simulation", "", "Reading rule fixed in `t03_ceiling_sweeps.py` before the run. Baseline: " + json.dumps(BASE) + ". 4000 runs per cell per bet.", "",
         "Summary: " + json.dumps(s), "", "| sweep | W0 | m | R | D | p_win | h | bound | max-bet power | adaptive power |", "|---|---|---|---|---|---|---|---|---|---|"]
    for c in cells:
        L.append(f"| {c['sweep']} | {c['W0']} | {c['m']} | {c['R']} | {c['D']} | {c['pwin']} | {c['h']} | {c['bound']:.3f} | {c['power_maxbet']:.3f} | {c['power_adaptive']:.3f} |")
    (dest / "T03_CEILING.md").write_text("\n".join(L) + "\n")
    print(json.dumps(s))
