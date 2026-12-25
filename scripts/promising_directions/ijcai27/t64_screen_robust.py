"""T64 per T64_PREREGISTRATION.md."""
import json, multiprocessing as mp, sys
from pathlib import Path
import numpy as np
from scipy.stats import qmc
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import bench_core as bc  # noqa: E402
import t48_benchmark as T  # noqa: E402
from t01_economic_bound import best_advantage  # noqa: E402
OUT = HERE.parents[2] / "docs/promising_directions/ijcai27"
PROCS = ["geometric", "uniform", "late", "gradual", "temporary", "multiple", "markov", "bursty"]
BANDS = [("<=0", -1e18, 0), ("(0,5]", 0, 5), ("(5,20]", 5, 20), ("(20,80]", 20, 80), (">80", 80, 1e18)]
NW = 120


def V_of(d, pi=None, dq=0.0):
    p1 = d["p1"] - dq / 2.0
    p1 = min(max(p1, 0.01), 0.49)
    return float(best_advantage(min(1.0, pi if pi is not None else d["pi"]), d["T"], 0.3, 1 - p1, alpha=0.05, rho=d["rho"], D=d["delay"], c_q=d["cq"], c_s=float(d["cs"]))[0])


def gross(d): return d["pi"] * (d["rho"] * (2 * (1 - d["p1"]) - 1) * (d["T"] - d["delay"]) - d["cs"])


def verdict(s):
    lo, hi = s["saving_ci"]; return "pays" if lo > 0 else ("harmful" if hi < 0 else "marginal")


def job(a):
    d, proc, seed0 = a
    sp = bc.Spec(T=d["T"], rho=d["rho"], q0=0.3, p1=d["p1"], pi=d["pi"], process=proc, delay=d["delay"], budget=d["budget"], cq=d["cq"], cs=float(d["cs"]), alpha=0.05)
    rows = [r for i in range(NW) for r in bc.run_world_arms((sp, seed0 + i, ("VE5b",), sp.H, None))]
    s = bc.summarise(rows, "VE5b"); return dict(saving=s["saving"], ci=s["saving_ci"], verdict=verdict(s))


def auc(vals, pay):
    pos = [v for v, p in zip(vals, pay) if p]; neg = [v for v, p in zip(vals, pay) if not p]
    return float(sum((a > b) + 0.5 * (a == b) for a in pos for b in neg) / max(len(pos) * len(neg), 1)) if pos and neg else float("nan")


def table(cells, res, Vs):
    out = []
    for name, lo, hi in BANDS:
        ix = [i for i, v in enumerate(Vs) if lo < v <= hi] if name != "<=0" else [i for i, v in enumerate(Vs) if v <= 0]
        out.append((name, len(ix), sum(res[i]["verdict"] == "pays" for i in ix), sum(res[i]["verdict"] == "harmful" for i in ix)))
    return out


if __name__ == "__main__":
    cells = T.design(); L = ["# T64 results: the screen across onset processes, with misestimated inputs and a spend-binding design", "", "Preregistration: T64_PREREGISTRATION.md.", ""]
    store = {}
    with mp.get_context("fork").Pool(9) as pool:
        for j, proc in enumerate(PROCS):
            res = pool.map(job, [(d, proc, 2000000 + 1000 * c + 100000 * j) for c, d in enumerate(cells)], chunksize=2)
            store[proc] = res; Vs = [V_of(d) for d in cells]; pay = [r["verdict"] == "pays" for r in res]
            tb = table(cells, res, Vs); above = sum(r["ci"][0] > v for r, v in zip(res, Vs))
            L += [f"## {proc}", "", f"Cells with a 95% interval above V*: {above}. AUC(V*) {auc(Vs, pay):.3f}, AUC(gross term) {auc([gross(d) for d in cells], pay):.3f}. VE5b pays in {sum(pay)} of 128, harmful in {sum(r['verdict']=='harmful' for r in res)}.", "", "| V* band | cells | VE5b pays | harmful |", "|---|---|---|---|"]
            L += [f"| {n} | {c} | {p} | {h} |" for n, c, p, h in tb] + [""]
        # misestimation on the T48 immediate cells (stored) and on these process cells
        A = json.loads((OUT / "T48_cells.json").read_text())["A"]
        L += ["## Misestimated inputs (immediate-onset T48 cells)", "", "| perturbation | cells with V*>20 | of which VE5b paid | AUC |", "|---|---|---|---|"]
        payA = [c["VE5b"]["verdict"] == "pays" for c in A]; dA = [{k: c[k] for k in ("pi", "p1", "delay", "rho", "cq", "cs", "T")} for c in A]
        for lab, kw in (("true", {}), ("pi x0.5", dict(pi=0.5)), ("pi x2", dict(pi=2.0)), ("Delta -0.1", dict(dq=-0.1)), ("Delta +0.1", dict(dq=0.1))):
            Vp = [V_of(d, pi=(d["pi"] * kw["pi"]) if "pi" in kw else None, dq=kw.get("dq", 0.0)) for d in dA]
            sel = [i for i, v in enumerate(Vp) if v > 20]
            L.append(f"| {lab} | {len(sel)} | {sum(payA[i] for i in sel)} | {auc(Vp, payA):.3f} |")
        # spend-binding design
        LEV2 = dict(pi=[0.01, 0.025, 0.05, 0.10], p1=[0.25, 0.35, 0.40], budget=T.LEV["budget"], delay=T.LEV["delay"], rho=T.LEV["rho"], cq=[0.10, 0.25, 0.50], cs=T.LEV["cs"], T=[500, 1000])
        u = qmc.Sobol(d=len(LEV2), scramble=True, seed=186002).random(64)
        cells2 = [{k: LEV2[k][min(int(x * len(LEV2[k])), len(LEV2[k]) - 1)] for k, x in zip(LEV2, row)} for row in u]
        def job2(a):
            d, seed0 = a
            sp = bc.Spec(T=d["T"], rho=d["rho"], q0=0.3, p1=d["p1"], pi=d["pi"], process="immediate", delay=d["delay"], budget=d["budget"], cq=d["cq"], cs=float(d["cs"]), alpha=0.05)
            rows = [r for i in range(300) for r in bc.run_world_arms((sp, seed0 + i, ("VE5b",), sp.H, None))]
            s = bc.summarise(rows, "VE5b"); return dict(saving=s["saving"], ci=s["saving_ci"], verdict=verdict(s))
        res2 = pool.map(job2, [(d, 2500000 + 1000 * c) for c, d in enumerate(cells2)], chunksize=2)
    V2 = [V_of(d) for d in cells2]; pay2 = [r["verdict"] == "pays" for r in res2]; G2 = [gross(d) for d in cells2]
    spend_share = [(g - v) / g if g > 0 else float("nan") for g, v in zip(G2, V2)]
    L += ["", "## Spend-binding design (64 cells, rare reversals, short horizons, higher label prices)", "",
          f"VE5b pays in {sum(pay2)} of 64, harmful in {sum(r['verdict']=='harmful' for r in res2)}. AUC(V*) {auc(V2, pay2):.3f}; AUC(gross term) {auc(G2, pay2):.3f}. Median share of the gross term removed by the spend term (cells with gross > 0): {np.nanmedian(spend_share):.2f}. Cells with V* <= 0: {sum(v <= 0 for v in V2)}; with a 95% interval above V*: {sum(r['ci'][0] > v for r, v in zip(res2, V2))}.", "",
          "| V* band | cells | VE5b pays | harmful |", "|---|---|---|---|"] + [f"| {n} | {c} | {p} | {h} |" for n, c, p, h in table(cells2, res2, V2)]
    (OUT / "T64_RESULTS.md").write_text("\n".join(L) + "\n"); (OUT / "T64_cells.json").write_text(json.dumps(store)); print("\n".join(L))
