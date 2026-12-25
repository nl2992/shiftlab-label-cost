"""T49 per T48_T49_PREREGISTRATION.md: Part C ten reversal processes, Part D dependence at fixed marginals. Seeds as registered."""
import json
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import bench_core as bc  # noqa: E402

OUT = HERE.parents[2] / "docs/promising_directions/ijcai27"
CELLS = [(0.25, 0.15), (0.5, 0.30), (0.10, 0.15)]
HGRID = [2, 3, 4, 5, 6, 8, 10, 12, 15, 20]
NCAL, NC, ND = 200, 500, 1000
if os.environ.get("T49_SMOKE"):
    NCAL, NC, ND = 12, 12, 16
    OUT = Path(os.environ["T49_SMOKE"])
ARMS = ("VE5b", "FixedRate", "NativeDECuSum")


def _cal(a):
    k, pi, p1, h, i = a
    sp = bc.Spec(pi=pi, p1=p1, process="stable")
    return k, h, bc.run_arm("NativeDECuSum", sp, 336000 + 1000 * k + i, h)["false_rb"]


def _blind(sp, seed0):
    H = sp.H
    cand = sorted(set([H] + [int(x) for x in np.linspace(0, H, 11)[:-1]]))
    ws = [bc.make_world(sp, seed0 + i) for i in range(150)]
    tot = {k: sum(bc.analytic_costs(sp, w, k)["LabelFree"]["cost"] for w in ws) for k in cand}
    return min(tot, key=tot.get)


def _job(a):
    sp, seed, h, bs = a
    return bc.run_world_arms((sp, seed, ARMS, bs, h))


def summarise_cell(rows):
    out = {}
    for arm in ARMS + ("LabelFree", "OracleOnset"):
        s = bc.summarise(rows, arm)
        out[arm] = dict(saving=s["saving"], ci=s["saving_ci"], false_rb=s["false_rb"], false_ci=s["false_rb_ci"], detect=s["detect"], detect_ci=s["detect_ci"],
                        labels=s["labels"], median_delay=s["median_delay"], n=s["n"])
    return out


if __name__ == "__main__":
    t = time.time()
    with mp.get_context("fork").Pool(9) as pool:
        # native thresholds at alpha 0.05 per (pi, p1) from development stable worlds (independent steps)
        fr = {}
        for k, h, f in pool.imap_unordered(_cal, [(k, pi, p1, h, i) for k, (pi, p1) in enumerate(CELLS) for h in HGRID for i in range(NCAL)], chunksize=50):
            fr.setdefault((k, h), []).append(f)
        hsel = {k: next((h for h in HGRID if np.mean(fr[(k, h)]) <= 0.05), HGRID[-1]) for k in range(len(CELLS))}
        C = []
        for j, proc in enumerate(bc.PROCESSES):
            for k, (pi, p1) in enumerate(CELLS):
                sp = bc.Spec(pi=pi, p1=p1, process=proc)
                bs = _blind(sp, 336000 + 1000 * k)
                kk = j * 3 + k
                rows = [r for o in pool.map(_job, [(sp, 600000 + 1000 * kk + i, hsel[k], bs) for i in range(NC)], chunksize=10) for r in o]
                C.append(dict(process=proc, pi=pi, p1=p1, h=hsel[k], cells=summarise_cell(rows)))
        print("C done", time.time() - t, flush=True)
        D = []
        k = 0
        for persist in (None, 0.8, 0.95, 0.99):
            for proc in ("stable", "geometric"):
                sp = bc.Spec(pi=0.25, p1=0.15, process=proc, persist=persist)
                bs = _blind(sp, 336000)
                rows = [r for o in pool.map(_job, [(sp, 800000 + 1000 * k + i, hsel[0], bs) for i in range(ND)], chunksize=10) for r in o]
                D.append(dict(persist=persist, process=proc, h=hsel[0], cells=summarise_cell(rows)))
                k += 1
        print("D done", time.time() - t, flush=True)
    (OUT / "T49_cells.json").write_text(json.dumps(dict(C=C, D=D, hsel={str(k): v for k, v in hsel.items()})))
    print("written")
