"""T52 per T52_PREREGISTRATION.md: labels of certified policies against the Wald lower bound."""
import json, math, multiprocessing as mp, sys
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import bench_core as bc  # noqa: E402
from t01_economic_bound import kl_bern  # noqa: E402
OUT = HERE.parents[2] / "docs/promising_directions/ijcai27"
P1 = [0.05, 0.10, 0.15, 0.25, 0.35, 0.40]
ARMS = ("VE5b", "FixedRate", "NativeDECuSum")
ALPHA = 0.05


def job(a):
    sp, seed = a
    return [bc.run_arm(x, sp, seed, 6.0) for x in ARMS]


if __name__ == "__main__":
    res = []
    with mp.get_context("fork").Pool(9) as pool:
        for k, p1 in enumerate(P1):
            rv = bc.Spec(p1=p1, pi=1.0, process="immediate", budget=400)
            st = bc.Spec(p1=p1, pi=0.0, process="stable", budget=400)
            R = [r for o in pool.map(job, [(rv, 1000000 + 1000 * k + i) for i in range(500)], chunksize=10) for r in o]
            S = [r for o in pool.map(job, [(st, 1100000 + 1000 * k + i) for i in range(500)], chunksize=10) for r in o]
            q1, q0 = 1 - p1, 0.3; KL1 = kl_bern(q1, q0)
            rec = dict(p1=p1, KL1=KL1, bound_P08=kl_bern(0.8, ALPHA) / KL1)
            for a in ARMS:
                rr = [r for r in R if r["arm"] == a]; ss = [r for r in S if r["arm"] == a]
                det = [r for r in rr if r["detect"]]; P = len(det) / len(rr); a_hat = float(np.mean([r["false_rb"] for r in ss]))
                lab = np.array([r["labels"] for r in det], float)
                nstar = kl_bern(P, ALPHA) / KL1 if P > ALPHA else None
                rec[a] = dict(P=P, false_rb=a_hat, labels=float(lab.mean()) if len(lab) else None, labels_ci=bc.boot_ci(lab) if len(lab) > 5 else None,
                              nstar=nstar, eff=(float(lab.mean()) / nstar) if (nstar and len(lab)) else None)
            res.append(rec)
    L = ["# T52 results: label efficiency against the Wald lower bound", "", "Preregistration: T52_PREREGISTRATION.md. Reversal worlds (immediate), q0 0.3, budget 400, delay 24, alpha 0.05, 500 + 500 worlds per strength. Labels are labels purchased in rolled-back reversal worlds (includes labels in flight).", "",
         "| p1 | KL(q1,q0) | bound at P=0.8 | arm | power P | false rb (stable twin) | mean labels [CI] | bound N* at measured P | labels / N* |", "|---|---|---|---|---|---|---|---|---|"]
    for r in res:
        for a in ARMS:
            x = r[a]
            L.append(f"| {r['p1']} | {r['KL1']:.3f} | {r['bound_P08']:.1f} | {a} | {x['P']:.2f} | {x['false_rb']:.3f} | " + (f"{x['labels']:.1f} [{x['labels_ci'][0]:.1f}, {x['labels_ci'][1]:.1f}]" if x['labels_ci'] else "-") + f" | " + (f"{x['nstar']:.1f}" if x['nstar'] else "vacuous") + " | " + (f"{x['eff']:.1f}" if x['eff'] else "-") + " |")
    (OUT / "T52_RESULTS.md").write_text("\n".join(L) + "\n"); (OUT / "T52_cells.json").write_text(json.dumps(res)); print("\n".join(L))
