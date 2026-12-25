"""T68 per T68_PREREGISTRATION.md: corrected delay offset, pilot-estimated onset law, spend-term value (bounds only)."""
import json, multiprocessing as mp, sys
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import bench_core as bc  # noqa: E402
import t48_benchmark as T  # noqa: E402
import t64_screen_robust as R  # noqa: E402
import t67_timing_bound as B  # noqa: E402
OUT = HERE.parents[2] / "docs/promising_directions/ijcai27"
PROCS = B.PROCS


def Mdraws(d, proc, seedkey, n):
    sp = B.spec(d, proc); Ms = []; k = sp.delay * sp.rho
    for i in range(n):
        rng = np.random.default_rng(seedkey + [i]); rev, on = bc._reversed_mask(sp, rng)
        if on is None: continue
        q = bc._loss_prob(sp, rev, on, rng); s = np.append(np.cumsum((2 * q - 1)[::-1])[::-1], 0.0)
        lo = int(np.floor(k)); fr = k - lo
        first = s[lo] * (1 - fr) + s[min(lo + 1, len(s) - 1)] * fr
        Ms.append(max(first, s[int(np.ceil(k)):].max()))
    return np.array(Ms), len(Ms) / n


def nospend(d, pi, M):
    m = np.sort(M)[::-1] - d["cs"]; return max(0.0, pi * float(np.maximum.accumulate(np.cumsum(m) / np.arange(1, len(m) + 1)).max())) if len(m) else 0.0


def job(a):
    d, proc, c = a; out = {}
    M, frac = Mdraws(d, proc, [c, 3001], 1500); pi = frac if proc == "markov" else d["pi"]
    out["full"] = B.timing_bound(d, pi, M) if len(M) >= 5 else float("nan")
    out["nospend"] = nospend(d, pi, M) if len(M) >= 5 else float("nan")
    if proc in ("late", "temporary", "bursty", "geometric"):
        M2, _ = Mdraws(d, "uniform", [c, 3001], 1500); out["uni"] = B.timing_bound(d, pi, M2) if len(M2) >= 5 else float("nan")
    for n in (10, 30, 100):
        v = []
        for rep in range(20):
            Mp, _ = Mdraws(d, proc, [c, 6800 + n, rep], n); v.append(B.timing_bound(d, pi, Mp) if len(Mp) >= 2 else 0.0)
        out[f"pilot{n}"] = v
    return out


def pooled_auc(vals, pay): return R.auc(vals, pay)


if __name__ == "__main__":
    cells = T.design(); sav = json.load(open(OUT / "T67_cells.json")); res = {}
    with mp.get_context("fork").Pool(9) as pool:
        for proc in PROCS:
            res[proc] = pool.map(job, [(d, proc, c) for c, d in enumerate(cells)], chunksize=2); print(proc, flush=True)
    json.dump(res, open(OUT / "T68_cells.json", "w"))
    pay, harm, ciLo, sv, proc_l = [], [], [], [], []
    for proc in PROCS:
        for r in sav[proc]: pay.append(r["verdict"] == "pays"); harm.append(r["verdict"] == "harmful"); ciLo.append(r["ci"][0]); sv.append(r["saving"]); proc_l.append(proc)
    pay = np.array(pay); ciLo = np.array(ciLo); sv = np.array(sv); P_ = np.array(proc_l)
    flat = lambda k: np.array([r[k] for proc in PROCS for r in res[proc]], float)
    full, nsp = flat("full"), flat("nospend"); ok = ~np.isnan(full)
    L = ["# T68 results: corrected offset, pilot onset law, spend-term value", "", "Preregistration: T68_PREREGISTRATION.md. Bounds only; savings from T67_cells.json.", ""]
    oldv = np.array([r["V_old"] for proc in PROCS for r in sav[proc]], float)
    L.append(f"1. Corrected offset (true law, 1500 draws): pooled area {pooled_auc(full[ok], pay[ok]):.3f}; intervals above the bound {int((ciLo[ok] > full[ok]).sum())}; point savings above {int((sv[ok] > full[ok]).sum())} (above V*: {int((sv[ok] > oldv[ok]).sum())}); bound <= 0 in {int((full[ok] <= 0).sum())} cells with {int((pay[ok] & (full[ok] <= 0)).sum())} payers; cells where the bound exceeds V*: {int((full[ok] > oldv[ok] + 1e-9).sum())}.")
    L.append("   per process area: " + ", ".join(f"{p} {pooled_auc(full[ok & (P_ == p)], pay[ok & (P_ == p)]):.3f}" for p in PROCS))
    sel = np.isin(P_, ["late", "temporary", "bursty", "geometric"]); uni = np.array([r.get("uni", np.nan) for proc in PROCS for r in res[proc]], float); m2 = sel & ok & ~np.isnan(uni)
    L.append(f"   late+temporary+bursty+geometric pooled: true law {pooled_auc(full[m2], pay[m2]):.3f}, uniform law {pooled_auc(uni[m2], pay[m2]):.3f}, V* {pooled_auc(oldv[m2], pay[m2]):.3f}; intervals above the uniform-law bound {int((ciLo[m2] > uni[m2]).sum())}")
    L.append("")
    L.append("2. Pilot-estimated onset law (20 repetitions):"); L.append(""); L.append("| pilot draws | mean pooled area | 5th percentile | mean intervals above | mean payers with bound <= 0 | mean cells excluded |"); L.append("|---|---|---|---|---|---|")
    for n in (10, 30, 100):
        arr = np.array([[r[f"pilot{n}"][k] for proc in PROCS for r in res[proc]] for k in range(20)], float)
        aucs = [pooled_auc(arr[k][ok], pay[ok]) for k in range(20)]
        L.append(f"| {n} | {np.mean(aucs):.3f} | {np.percentile(aucs, 5):.3f} | {np.mean([(ciLo[ok] > arr[k][ok]).sum() for k in range(20)]):.1f} | {np.mean([(pay[ok] & (arr[k][ok] <= 0)).sum() for k in range(20)]):.1f} | {np.mean([(arr[k][ok] <= 0).sum() for k in range(20)]):.0f} |")
    L.append(""); L.append(f"3. Spend term: valid bound without the spend bracket excludes {int((nsp[ok] <= 0).sum())} cells ({int((pay[ok] & (nsp[ok] <= 0)).sum())} payers); the full bound excludes {int((full[ok] <= 0).sum())} ({int((pay[ok] & (full[ok] <= 0)).sum())} payers).")
    t48 = json.load(open(OUT / "T48_cells.json"))["A"]; hi = [i for i, c in enumerate(t48) if c["V"] > 20]; v = [sav["immediate"][i]["verdict"] for i in hi]
    L.append(f"4. Replication (immediate onset, T67 worlds, the {len(hi)} configurations with V*>20 in T48): VE5b pays in {v.count('pays')}, harmful in {v.count('harmful')}.")
    (OUT / "T68_RESULTS.md").write_text("\n".join(L) + "\n"); print("\n".join(L))
