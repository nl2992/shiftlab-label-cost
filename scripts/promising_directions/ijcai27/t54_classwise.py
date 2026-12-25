"""T54 per T54_PREREGISTRATION.md: detection of the class-wise certificate against delay and budget."""
import json, math, multiprocessing as mp, sys
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import bench_core as bc  # noqa: E402
OUT = HERE.parents[2] / "docs/promising_directions/ijcai27"
DS, BS = [1, 2, 4, 8, 16, 24], [120, 400, 1000, 2500]
ARMS = ("VE5cw", "VE5cw-lam0.9", "VE5b")
ALPHA, Q1, LAMS = 0.05, 0.85, (0.5, 0.7)


def G(lam): return Q1 * math.log(1 + lam) + (1 - Q1) * math.log(1 - lam)


def job(a):
    sp, seed = a
    return [bc.run_arm(x, sp, seed) for x in ARMS]


if __name__ == "__main__":
    res, k = [], 0
    with mp.get_context("fork").Pool(9) as pool:
        for D in DS:
            for B in BS:
                rv = bc.Spec(T=10000, p1=0.15, pi=1.0, process="immediate", delay=D, budget=B)
                R = [r for o in pool.map(job, [(rv, 1200000 + 1000 * k + i) for i in range(300)], chunksize=5) for r in o]
                rec = dict(D=D, B=B, bstar=D * math.log(D / ALPHA) / G(0.5) if D > 1 else math.log(1 / ALPHA) / G(0.5))
                for a in ARMS:
                    rr = [r for r in R if r["arm"] == a]; det = [r for r in rr if r["detect"]]
                    rec[a] = dict(P=len(det) / len(rr), ci=bc.wilson(len(det), len(rr)), labels=float(np.mean([r["labels"] for r in rr])),
                                  med_delay=float(np.median([r["delay_events"] for r in det])) if det else None)
                if D in (8, 24) and B == 400:
                    st = bc.Spec(T=10000, p1=0.15, pi=0.0, process="stable", delay=D, budget=B)
                    S = [r for o in pool.map(job, [(st, 1300000 + 1000 * k + i) for i in range(300)], chunksize=5) for r in o]
                    for a in ARMS:
                        ss = [r for r in S if r["arm"] == a]; rec[a]["false_rb"] = float(np.mean([r["false_rb"] for r in ss])); rec[a]["false_ci"] = bc.wilson(int(sum(r["false_rb"] for r in ss)), len(ss))
                res.append(rec); k += 1
    L = ["# T54 results: budget needed by the class-wise certificate", "", "Preregistration: T54_PREREGISTRATION.md. T 10000, rho 0.25, q0 0.3, q1 0.85, alpha 0.05, 300 reversal worlds per cell.",
         f"Predicted minimal budget B* = D log(D/alpha)/G with G(0.5) = {G(0.5):.3f} (class count D; for D = 1 the single process needs log(1/alpha)/G).", "",
         "| D | B | B* | VE5cw power | VE5cw-lam0.9 power | VE5b power | VE5cw labels | median delay (cw) |", "|---|---|---|---|---|---|---|---|"]
    for r in res:
        L.append(f"| {r['D']} | {r['B']} | {r['bstar']:.0f} | {r['VE5cw']['P']:.2f} | {r['VE5cw-lam0.9']['P']:.2f} | {r['VE5b']['P']:.2f} | {r['VE5cw']['labels']:.0f} | {r['VE5cw']['med_delay']} |")
    L += ["", "False-rollback frequency in the stable twin (B 400):", "", "| D | arm | false rb [CI] |", "|---|---|---|"]
    for r in res:
        if "false_rb" in r["VE5cw"]:
            for a in ARMS: L.append(f"| {r['D']} | {a} | {r[a]['false_rb']:.3f} [{r[a]['false_ci'][0]:.3f}, {r[a]['false_ci'][1]:.3f}] |")
    (OUT / "T54_RESULTS.md").write_text("\n".join(L) + "\n"); (OUT / "T54_cells.json").write_text(json.dumps(res)); print("\n".join(L))
