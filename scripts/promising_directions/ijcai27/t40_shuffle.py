"""T40 per T40_PREREGISTRATION.md."""
import gzip, json, sys, collections
import multiprocessing as mp
from pathlib import Path
import numpy as np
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
    stream, ep, L, delay, seed = a
    preds, labels = rv.build_stream(L, "zeros", np.random.default_rng(0))
    pol = VE5(L.shape[0], BUDGET, 0.05, rng=policy_rng(7919, seed, "VE5b"), start=3.0, full=30.0, name="VE5b")
    res = run_episode(pol, model_predictions=preds, labels=labels, delay=delay, budget=BUDGET, label_price=PRICE, switch_cost=SWITCH, trace=True)
    dep = np.array([r["deployed_model"] for r in res.records]); prom = np.flatnonzero(dep == 1)
    rb = (np.flatnonzero((dep[1:] == 0) & (dep[:-1] == 1)) + 1).tolist()
    return dict(stream=stream, promoted=len(prom) > 0, rb=len(rb) > 0)


def lag1(z, ep):
    a, b = z["l0"][ep][:1000].astype(int), z["l1"][ep][:1000].astype(int); d = (b - a)[a != b].astype(float)
    if len(d) < 60 or d.std() == 0: return None
    d = d - d.mean(); return float((d[:-1] * d[1:]).mean() / d.var())


if __name__ == "__main__":
    gt = P.ground_truth(); meta = P.load_meta(); tasks = []
    for name in ("usp_ForestCoverType", "usp_Electricity"):
        z = np.load(ROOT / f"docs/promising_directions/results/d2/{name}.npz")
        for ep in meta[name]["eligible_episodes"]:
            if gt[(name, ep)]["main"]: continue
            L = np.stack([z["l0"][ep], z["l1"][ep]], 1).astype(float)
            perm = np.random.default_rng(10000 + int(ep)).permutation(1000); L = L.copy(); L[:1000] = L[:1000][perm]
            for s in range(10000, 10050): tasks.append((name, ep, L, meta[name]["delay"], s))
    with Pool(9) as p: rows = p.map(task, tasks, chunksize=5)
    out = ["# T40 shuffle control and cross-family autocorrelation", ""]; ok = True
    for name in ("usp_ForestCoverType", "usp_Electricity"):
        rr = [r for r in rows if r["stream"] == name]; pr = [r for r in rr if r["promoted"]]
        rate = float(np.mean([r["rb"] for r in pr])) if pr else float("nan"); ok &= (rate <= 0.05)
        out.append(f"- {name} (events 0-999 shuffled): promoted {len(pr)} of {len(rr)} runs; rollback rate among promoted runs {rate:.3f} (unshuffled: see T30_RESULTS.md)")
    runs = collections.defaultdict(lambda: [0, 0])
    for l in gzip.open(D_ / "T28_RUNS.jsonl.gz", "rt"):
        r = json.loads(l)
        if r["arm"] != "VE5b" or r["t_prom"] < 0 or gt[(r["stream"], r["episode"])]["main"]: continue
        f = T13.fam(r["stream"]); runs[f][0] += 1; runs[f][1] += r["n_rb"] > 0
    acf = collections.defaultdict(list)
    for (name, ep), s in gt.items():
        if s["main"]: continue
        v = lag1(np.load(P.R / f"{name}.npz"), ep)
        if v is not None: acf[T13.fam(name)].append(v)
    fams = [f for f in acf if runs[f][0] > 0]
    xs = [np.mean(acf[f]) for f in fams]; ys = [runs[f][1] / runs[f][0] for f in fams]
    rx, ry = np.argsort(np.argsort(xs)), np.argsort(np.argsort(ys)); rho = float(np.corrcoef(rx, ry)[0, 1])
    out += ["", "| family | mean lag-1 autocorrelation (events 0-999, window-stable) | VE5b rollback rate among promoted stable-episode runs | promoted runs |", "|---|---|---|---|"]
    for f, x, y in sorted(zip(fams, xs, ys), key=lambda t: -t[1]): out.append(f"| {f} | {x:.2f} | {y:.3f} | {runs[f][0]} |")
    out += ["", f"Spearman rank correlation across {len(fams)} families: {rho:.2f}; families with mean lag-1 autocorrelation at least 0.3: {sum(x >= 0.3 for x in xs)}",
            "Reading (preregistered): " + ("the serial-dependence sentence stays" if ok and rho > 0 else "the cause is not established; autocorrelation is kept as a correlate")]
    (D_ / "T40_RESULTS.md").write_text("\n".join(out) + "\n"); print("\n".join(out))
