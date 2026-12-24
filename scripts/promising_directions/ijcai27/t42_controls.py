"""T42 per T42_PREREGISTRATION.md."""
import gzip, json, sys, collections
import multiprocessing as mp
from pathlib import Path
import numpy as np
from scipy.stats import spearmanr
ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(Path(__file__).resolve().parent))
SOTA = ROOT / "scripts/promising_directions/sota"
sys.path.insert(0, str(SOTA)); sys.path.insert(0, str(SOTA / "competitors")); sys.path.insert(0, str(ROOT / "scripts/promising_directions"))
import t11_prevalence as P, t13_breakeven as T13  # noqa: E402
import run_vs_sota as rv  # noqa: E402
from simulator import policy_rng, run_episode  # noqa: E402
from ve5 import VE5  # noqa: E402
Pool = mp.get_context("fork").Pool
BUDGET, PRICE, SWITCH = 200, 0.05, 5.0
D_ = ROOT / "docs/promising_directions/ijcai27"


def task(a):
    kind, stream, ep, L, delay, seed, tp, p, r = a
    L = L.copy(); lo, hi = tp + 1, 1000
    if hi > lo:
        rng = np.random.default_rng((20000 if kind == "A" else 30000) + 1000 * int(ep) + seed)
        if kind == "A":
            L[lo:hi] = L[lo:hi][rng.permutation(hi - lo)]
        else:
            idx = [t for t in range(lo, hi) if L[t, 0] != L[t, 1]]; lose = None
            for t in idx:
                prev = lose; pl = p if prev is None else (p + r * (1 - p) if prev else p * (1 - r))
                lose = bool(rng.random() < pl); L[t] = (0.0, 1.0) if lose else (1.0, 0.0)
    preds, labels = rv.build_stream(L, "zeros", np.random.default_rng(0))
    pol = VE5(L.shape[0], BUDGET, 0.05, rng=policy_rng(7919, seed, "VE5b"), start=3.0, full=30.0, name="VE5b")
    res = run_episode(pol, model_predictions=preds, labels=labels, delay=delay, budget=BUDGET, label_price=PRICE, switch_cost=SWITCH, trace=True)
    dep = np.array([x["deployed_model"] for x in res.records]); prom = np.flatnonzero(dep == 1)
    rb = np.flatnonzero((dep[1:] == 0) & (dep[:-1] == 1))
    return dict(kind=kind, stream=stream, episode=ep, seed=seed, promoted_same=(len(prom) > 0 and int(prom[0]) == tp), rb=len(rb) > 0)


def stats(z, ep):
    a, b = z["l0"][ep][:1000].astype(int), z["l1"][ep][:1000].astype(int); d = (b - a)[a != b].astype(float)
    if len(d) < 60 or d.std() == 0: return None
    p = float((d > 0).mean()); dc = d - d.mean(); return p, float((dc[:-1] * dc[1:]).mean() / dc.var())


if __name__ == "__main__":
    gt = P.ground_truth(); meta = P.load_meta(); base = [json.loads(l) for l in gzip.open(D_ / "T30_B_RUNS.jsonl.gz", "rt")]
    tasks = []; L_ = {}
    for name in ("usp_ForestCoverType", "usp_Electricity"):
        z = np.load(ROOT / f"docs/promising_directions/results/d2/{name}.npz")
        for r_ in base:
            if r_["stream"] != name or r_["t_prom"] < 0: continue
            ep = r_["episode"]; st = stats(z, ep)
            if st is None: continue
            L = L_.setdefault((name, ep), np.stack([z["l0"][ep], z["l1"][ep]], 1).astype(float))
            for kind in ("A", "B"): tasks.append((kind, name, ep, L, meta[name]["delay"], r_["seed"], r_["t_prom"], st[0], st[1]))
    with Pool(9) as pool: rows = pool.map(task, tasks, chunksize=10)
    out = ["# T42 promotion-fixed shuffle and Markov-surrogate controls", ""]; ok_a = ok_b = True
    for name in ("usp_ForestCoverType", "usp_Electricity"):
        orig = [r for r in base if r["stream"] == name and r["t_prom"] >= 0 and any(t["stream"] == name and t["episode"] == r["episode"] and t["seed"] == r["seed"] for t in rows[:0])]
        keys = {(t["episode"], t["seed"]) for t in rows if t["stream"] == name and t["kind"] == "A"}
        o = [r for r in base if r["stream"] == name and (r["episode"], r["seed"]) in keys]
        ur = float(np.mean([bool(r["rollbacks"]) for r in o]))
        A = [t for t in rows if t["stream"] == name and t["kind"] == "A"]; B = [t for t in rows if t["stream"] == name and t["kind"] == "B"]
        ra, rb_ = float(np.mean([t["rb"] for t in A])), float(np.mean([t["rb"] for t in B]))
        ok_a &= ra <= 0.05; ok_b &= rb_ >= 0.5 * ur
        out.append(f"- {name}: {len(A)} originally promoted runs; unshuffled rollback rate {ur:.3f}; time shuffle after promotion {ra:.3f}; Markov surrogate {rb_:.3f}; promotion unchanged in {np.mean([t['promoted_same'] for t in A]):.3f} (A) and {np.mean([t['promoted_same'] for t in B]):.3f} (B) of runs")
    runs = collections.defaultdict(lambda: [0, 0])
    for l in gzip.open(D_ / "T28_RUNS.jsonl.gz", "rt"):
        r = json.loads(l)
        if r["arm"] != "VE5b" or r["t_prom"] < 0 or gt[(r["stream"], r["episode"])]["main"]: continue
        f = T13.fam(r["stream"]); runs[f][0] += 1; runs[f][1] += r["n_rb"] > 0
    acf = collections.defaultdict(list)
    for (name, ep), s in gt.items():
        if s["main"]: continue
        st = stats(np.load(P.R / f"{name}.npz"), ep)
        if st: acf[T13.fam(name)].append(st[1])
    fams = [f for f in acf if runs[f][0] > 0]; x = [np.mean(acf[f]) for f in fams]; y = [runs[f][1] / runs[f][0] for f in fams]
    allr = spearmanr(x, y); keep = [i for i, f in enumerate(fams) if f not in ("usp_ForestCoverType", "usp_Electricity")]
    sub = spearmanr([x[i] for i in keep], [y[i] for i in keep])
    out += ["", f"Spearman (average ranks) across {len(fams)} families: {allr.correlation:.2f} (p {allr.pvalue:.3f}); without ForestCoverType and Electricity ({len(keep)} families): {sub.correlation:.2f} (p {sub.pvalue:.3f}).",
            "Reading (preregistered): " + ("serial dependence suffices to produce the rollbacks" if ok_a and ok_b else "only the temporal structure of these streams is shown to produce them")]
    (D_ / "T42_RESULTS.md").write_text("\n".join(out) + "\n"); print("\n".join(out))
