"""T65 per T65_PREREGISTRATION.md: bound at the simulated reversal-world probability."""
import json, multiprocessing as mp, sys
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import bench_core as bc  # noqa: E402
import t48_benchmark as T  # noqa: E402
import t64_screen_robust as R  # noqa: E402
OUT = HERE.parents[2] / "docs/promising_directions/ijcai27"


def pe(a):
    d, proc, c = a
    sp = bc.Spec(T=d["T"], rho=d["rho"], q0=0.3, p1=d["p1"], pi=d["pi"], process=proc, delay=d["delay"], budget=d["budget"], cq=d["cq"], cs=float(d["cs"]), alpha=0.05)
    return float(np.mean([bc.make_world(sp, 2600000 + 3000 * c + i).onset_event is not None for i in range(3000)]))


if __name__ == "__main__":
    cells = T.design(); store = json.loads((OUT / "T64_cells.json").read_text())
    L = ["# T65 results: the bound at the simulated reversal-world probability", "", "Preregistration: T65_PREREGISTRATION.md.", "", "| process | median pi_eff / pi | cells with interval above V*(pi) | above V*(pi_eff) | cells VE5b pays | pays with V*(pi_eff) > 20 |", "|---|---|---|---|---|---|"]
    with mp.get_context("fork").Pool(9) as pool:
        for proc in R.PROCS:
            pis = pool.map(pe, [(d, proc, c) for c, d in enumerate(cells)], chunksize=4); res = store[proc]
            V0 = [R.V_of(d) for d in cells]; V1 = [R.V_of(d, pi=p) for d, p in zip(cells, pis)]
            a0 = sum(r["ci"][0] > v for r, v in zip(res, V0)); a1 = sum(r["ci"][0] > v for r, v in zip(res, V1))
            pay = [r["verdict"] == "pays" for r in res]; hi = [i for i, v in enumerate(V1) if v > 20]
            L.append(f"| {proc} | {np.median([p / d['pi'] for p, d in zip(pis, cells)]):.2f} | {a0} | {a1} | {sum(pay)} | {sum(pay[i] for i in hi)} of {len(hi)} |")
    (OUT / "T65_RESULTS.md").write_text("\n".join(L) + "\n"); print("\n".join(L))
