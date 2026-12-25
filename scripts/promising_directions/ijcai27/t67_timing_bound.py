"""T67 per T67_PREREGISTRATION.md: timing-aware bound (Proposition 9) on fresh seeds."""
import json, multiprocessing as mp, sys
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import bench_core as bc  # noqa: E402
import t48_benchmark as T  # noqa: E402
import t64_screen_robust as R  # noqa: E402
OUT = HERE.parents[2] / "docs/promising_directions/ijcai27"
PROCS = ["immediate"] + R.PROCS
NW = 300
P = np.concatenate([[1e-6, 1e-4, 1e-3], np.linspace(.005, .995, 199), [.999, 1 - 1e-6]]); A = np.concatenate([[1e-7, 1e-6, 1e-5, 1e-4, 1e-3], np.linspace(.002, .05, 49)])
PP, AA = np.meshgrid(P, A)


def klv(x, y):
    f = lambda u, v: np.where(u > 0, u * np.log(np.maximum(u, 1e-300) / v), 0.)
    return f(x, y) + f(1 - x, 1 - y)


def timing_bound(d, pi, M):
    q0 = .3; q1 = 1 - d["p1"]; m = np.sort(M)[::-1] - d["cs"]; cs = np.concatenate([[0], np.cumsum(m)]) / len(m)
    g = np.interp(P, np.arange(len(m) + 1) / len(m), cs)
    v = pi * g[None, :] - (1 - pi) * AA * d["cs"] - d["cq"] * (pi * klv(PP, AA) / klv(np.array(q1), np.array(q0)) + (1 - pi) * klv(AA, PP) / klv(np.array(q0), np.array(q1)))
    v = np.where(PP >= AA, v, -1e9); return float(v.max())


def spec(d, proc):
    return bc.Spec(T=d["T"], rho=d["rho"], q0=.3, p1=d["p1"], pi=d["pi"], process=proc, delay=d["delay"], budget=d["budget"], cq=d["cq"], cs=float(d["cs"]), alpha=.05)


def draws(d, proc, c, n=1500):
    sp = spec(d, proc); Ms = []
    for i in range(n):
        rng = np.random.default_rng([c, i, 3001]); rev, on = bc._reversed_mask(sp, rng)
        if on is None: continue
        q = bc._loss_prob(sp, rev, on, rng); s = np.cumsum((2 * q - 1)[::-1])[::-1]; s = np.append(s, 0)
        Ms.append(s[int(sp.delay * sp.rho):].max())
    return np.array(Ms), len(Ms) / n


def job(a):
    d, proc, c, j = a
    M, frac = draws(d, proc, c); pi = frac if proc == "markov" else d["pi"]
    out = dict(frac=frac, V_new=timing_bound(d, pi, M) if len(M) >= 5 else float("nan"), first=pi * max(0.0, float(M.mean()) - d["cs"]) if len(M) else float("nan"))
    out["V_old"] = R.V_of(d, pi=pi if proc == "markov" else None)
    if proc in ("late", "temporary", "bursty", "geometric"):
        M2, _ = draws(d, "uniform", c); out["V_mis"] = timing_bound(d, pi, M2) if len(M2) >= 5 else float("nan")
    sp = spec(d, proc); rows = [r for i in range(NW) for r in bc.run_world_arms((sp, 3000000 + 1000 * c + 100000 * j + i, ("VE5b",), sp.H, None))]
    s = bc.summarise(rows, "VE5b"); out.update(saving=s["saving"], ci=s["saving_ci"], verdict=R.verdict(s)); return out


if __name__ == "__main__":
    cells = T.design(); res = {}
    with mp.get_context("fork").Pool(9) as pool:
        for j, proc in enumerate(PROCS):
            res[proc] = pool.map(job, [(d, proc, c, j) for c, d in enumerate(cells)], chunksize=2); print(proc, "done", flush=True)
    json.dump(res, open(OUT / "T67_cells.json", "w"))
    L = ["# T67 results: the timing-aware bound (Proposition 9) on fresh seeds", "", "Preregistration: T67_PREREGISTRATION.md. 128 cells, 300 worlds per cell and process, VE5b.", "", "| process | AUC V_new | AUC V_old | AUC first term (timing-aware) | intervals above V_new | above V_old | VE5b pays | cells V_new<=0 | paying among them |", "|---|---|---|---|---|---|---|---|---|"]
    pool_all = dict(new=[], old=[], first=[], pay=[], harm=[], proc=[])
    for proc, rr in res.items():
        ok = [r for r in rr if r["V_new"] == r["V_new"]]; pay = [r["verdict"] == "pays" for r in ok]
        a = lambda k: R.auc([r[k] for r in ok], pay)
        L.append(f"| {proc} | {a('V_new'):.3f} | {a('V_old'):.3f} | {a('first'):.3f} | {sum(r['ci'][0] > r['V_new'] for r in ok)} | {sum(r['ci'][0] > r['V_old'] for r in ok)} | {sum(pay)} | {sum(r['V_new'] <= 0 for r in ok)} | {sum(p for r, p in zip(ok, pay) if r['V_new'] <= 0)} |")
        for r, p in zip(ok, pay):
            pool_all["new"].append(r["V_new"]); pool_all["old"].append(r["V_old"]); pool_all["first"].append(r["first"]); pool_all["pay"].append(p); pool_all["harm"].append(r["verdict"] == "harmful"); pool_all["proc"].append(proc)
    L += ["", f"Pooled over processes: AUC V_new {R.auc(pool_all['new'], pool_all['pay']):.3f}, V_old {R.auc(pool_all['old'], pool_all['pay']):.3f}, timing-aware first term {R.auc(pool_all['first'], pool_all['pay']):.3f}.", "", "| band | V_new: cells / pays / harmful | V_old: cells / pays / harmful |", "|---|---|---|"]
    for n, lo, hi in R.BANDS:
        f = lambda v: [i for i, x in enumerate(v) if (lo < x <= hi if n != "<=0" else x <= 0)]
        ix, io = f(pool_all["new"]), f(pool_all["old"])
        L.append(f"| {n} | {len(ix)} / {sum(pool_all['pay'][i] for i in ix)} / {sum(pool_all['harm'][i] for i in ix)} | {len(io)} / {sum(pool_all['pay'][i] for i in io)} / {sum(pool_all['harm'][i] for i in io)} |")
    L += ["", "Misestimated onset law (bound computed with the uniform-onset law instead of the true one): AUC true law vs uniform law", ""]
    for proc in ("late", "temporary", "bursty", "geometric"):
        ok = [r for r in res[proc] if r["V_new"] == r["V_new"] and r.get("V_mis", float("nan")) == r.get("V_mis", float("nan"))]; pay = [r["verdict"] == "pays" for r in ok]
        L.append(f"- {proc}: {R.auc([r['V_new'] for r in ok], pay):.3f} vs {R.auc([r['V_mis'] for r in ok], pay):.3f}")
    A_ = json.loads((OUT / "T48_cells.json").read_text())["A"]; hi = [c for c in A_ if c["V"] > 20]
    L += ["", f"Blind-rollback comparator (immediate onset, stored T48 cells with V*>20, n = {len(hi)}): blind rollback pays in {sum(c['LabelFree']['verdict'] == 'pays' for c in hi)}, VE5b point saving exceeds it in {sum(c['VE5b']['saving'] > c['LabelFree']['saving'] for c in hi)}."]
    (OUT / "T67_RESULTS.md").write_text("\n".join(L) + "\n"); print("\n".join(L))
