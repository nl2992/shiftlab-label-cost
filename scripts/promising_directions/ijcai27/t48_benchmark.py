"""T48 per T48_T49_PREREGISTRATION.md: Part A feasibility map over a Sobol design, Part B matched-risk comparison. Seeds as registered."""
import json
import multiprocessing as mp
import sys
import time
from pathlib import Path
import numpy as np
from scipy.stats import qmc

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import bench_core as bc  # noqa: E402
from t01_economic_bound import best_advantage  # noqa: E402

ROOT = HERE.parents[2]
OUT = ROOT / "docs/promising_directions/ijcai27"
LEV = dict(pi=[0.01, 0.025, 0.05, 0.10, 0.25, 0.50, 0.75], p1=[0.05, 0.10, 0.15, 0.25, 0.35, 0.40], budget=[100, 200, 400], delay=[1, 2, 4, 8, 16, 24],
           rho=[0.05, 0.10, 0.25, 0.50], cq=[0.01, 0.05, 0.10, 0.25], cs=[0, 1, 5, 10, 20], T=[500, 1000, 2000, 5000])
KEYS = list(LEV)
NCELL, NDEV_BLIND, NCONF_A, NCAL, NCONF_B = 128, 150, 300, 200, 600
HGRID = [2, 3, 4, 5, 6, 8, 10, 12, 15, 20]
ALPHAS = (0.01, 0.025, 0.05, 0.10)
import os
if os.environ.get('T48_SMOKE'):
    NCELL, NDEV_BLIND, NCONF_A, NCAL, NCONF_B = 16, 10, 12, 12, 12
    OUT = Path(os.environ['T48_SMOKE'])


def design():
    u = qmc.Sobol(d=len(KEYS), scramble=True, seed=186001).random(NCELL)
    cells = []
    for row in u:
        d = {k: LEV[k][min(int(x * len(LEV[k])), len(LEV[k]) - 1)] for k, x in zip(KEYS, row)}
        cells.append(d)
    return cells


def spec_of(d, alpha=0.05):
    return bc.Spec(T=d["T"], rho=d["rho"], q0=0.3, p1=d["p1"], pi=d["pi"], process="immediate", delay=d["delay"], budget=d["budget"], cq=d["cq"], cs=float(d["cs"]), alpha=alpha)


def bound(d):
    v, P, a = best_advantage(d["pi"], d["T"], 0.3, 1 - d["p1"], alpha=0.05, rho=d["rho"], D=d["delay"], c_q=d["cq"], c_s=float(d["cs"]))
    return float(v)


def blind_step(sp, c):
    """Best fixed rollback step on development worlds (never = H, or ten equally spaced steps)."""
    H = sp.H
    cand = sorted(set([H] + [int(x) for x in np.linspace(0, H, 11)[:-1]]))
    worlds = [bc.make_world(sp, 186000 + 1000 * c + i) for i in range(NDEV_BLIND)]
    tot = {k: sum(bc.analytic_costs(sp, w, k)["LabelFree"]["cost"] for w in worlds) for k in cand}
    return min(tot, key=tot.get)


def jobA(a):
    c, d, bs = a
    sp = spec_of(d)
    out = []
    for i in range(NCONF_A):
        out.append(bc.run_world_arms((sp, 400000 + 1000 * c + i, ("VE5b", "FixedRate"), bs, None)))
    return c, [r for o in out for r in o]


def verdict(s):
    lo, hi = s["saving_ci"]
    return "pays" if lo > 0 else ("harmful" if hi < 0 else "marginal")


def partA(cells, pool):
    bs = pool.map(_bs, [(c, d) for c, d in enumerate(cells)])
    res = dict(pool.imap_unordered(jobA, [(c, d, bs[c]) for c, d in enumerate(cells)]))
    rows = []
    for c, d in enumerate(cells):
        r = res[c]
        rec = dict(cell=c, **d, V=bound(d), blind_step=bs[c])
        for arm in ("VE5b", "FixedRate", "LabelFree", "OracleOnset"):
            s = bc.summarise(r, arm)
            rec[arm] = dict(saving=s["saving"], ci=s["saving_ci"], verdict=verdict(s), labels=s["labels"], false_rb=s["false_rb"], detect=s["detect"])
        rows.append(rec)
    return rows


def _bs(a):
    c, d = a
    return blind_step(spec_of(d), c)


def _cal(a):
    c, d, h, i = a
    sp = bc.Spec(**{**spec_of(d).__dict__, "process": "stable"})
    return c, h, bc.run_arm("NativeDECuSum", sp, 186000 + 1000 * c + 200 + i, h)["false_rb"]


def _wB(a):
    c, d, alpha, h, i = a
    sp = spec_of(d, alpha)
    return c, alpha, bc.run_world_arms((sp, 400000 + 1000 * c + 300 + i, ("VE5b", "NativeDECuSum"), sp.H, h))


def partB(cells, rowsA, pool):
    chosen = [r["cell"] for r in rowsA if r["V"] > 0][:24]
    jobs = [(c, cells[c], h, i) for c in chosen for h in HGRID for i in range(NCAL)]
    fr = {}
    for c, h, f in pool.imap_unordered(_cal, jobs, chunksize=50):
        fr.setdefault((c, h), []).append(f)
    hsel = {}
    for c in chosen:
        for al in ALPHAS:
            ok = [h for h in HGRID if np.mean(fr[(c, h)]) <= al]
            hsel[(c, al)] = ok[0] if ok else None
    jobs = [(c, cells[c], al, hsel[(c, al)], i) for c in chosen for al in ALPHAS if hsel[(c, al)] is not None for i in range(NCONF_B)]
    acc = {}
    for c, al, rows in pool.imap_unordered(_wB, jobs, chunksize=20):
        acc.setdefault((c, al), []).extend(rows)
    out = []
    for (c, al), rows in sorted(acc.items()):
        rec = dict(cell=c, alpha=al, h=hsel[(c, al)])
        sv = {a: bc.summarise(rows, a) for a in ("VE5b", "NativeDECuSum")}
        for a, s in sv.items():
            rec[a] = dict(saving=s["saving"], ci=s["saving_ci"], false_rb=s["false_rb"], false_ci=s["false_rb_ci"], detect=s["detect"], detect_ci=s["detect_ci"],
                          labels=s["labels"], median_delay=s["median_delay"])
        by = {a: {r["seed"]: r for r in rows if r["arm"] == a} for a in ("VE5b", "NativeDECuSum", "Stop")}
        seeds = sorted(set(by["VE5b"]) & set(by["NativeDECuSum"]))
        diff = np.array([by["Stop"][s]["cost"] - by["NativeDECuSum"][s]["cost"] - (by["Stop"][s]["cost"] - by["VE5b"][s]["cost"]) for s in seeds])
        rec["price"] = float(diff.mean()); rec["price_ci"] = bc.boot_ci(diff)
        out.append(rec)
    return out, {f"{c}|{al}": h for (c, al), h in hsel.items()}


if __name__ == "__main__":
    t = time.time()
    cells = design()
    with mp.get_context("fork").Pool(9) as pool:
        rowsA = partA(cells, pool); print("A done", time.time() - t, flush=True)
        rowsB, hsel = partB(cells, rowsA, pool); print("B done", time.time() - t, flush=True)
    (OUT / "T48_cells.json").write_text(json.dumps(dict(A=rowsA, B=rowsB, hsel=hsel)))
    print("written")
