"""T38 per T38_PREREGISTRATION.md."""
import gzip, json, sys
import multiprocessing as mp
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(Path(__file__).resolve().parent))
SOTA = ROOT / "scripts/promising_directions/sota"
sys.path.insert(0, str(SOTA)); sys.path.insert(0, str(SOTA / "competitors")); sys.path.insert(0, str(ROOT / "scripts/promising_directions"))
import t11_prevalence as P  # noqa: E402
import run_vs_sota as rv  # noqa: E402
from simulator import policy_rng, run_episode  # noqa: E402
from ve5_cw import VE5CW  # noqa: E402
Pool = mp.get_context("fork").Pool
BUDGET, PRICE, SWITCH = 200, 0.05, 5.0
D_ = ROOT / "docs/promising_directions/ijcai27"


def task(a):
    stream, ep, L, delay, seed = a
    preds, labels = rv.build_stream(L, "zeros", np.random.default_rng(0))
    pol = VE5CW(L.shape[0], BUDGET, 0.05, rng=policy_rng(7919, seed, "VE5b"), start=3.0, full=30.0, name="VE5b_CW", delay=24)
    res = run_episode(pol, model_predictions=preds, labels=labels, delay=delay, budget=BUDGET, label_price=PRICE, switch_cost=SWITCH, trace=True)
    dep = np.array([r["deployed_model"] for r in res.records]); prom = np.flatnonzero(dep == 1)
    rb = (np.flatnonzero((dep[1:] == 0) & (dep[:-1] == 1)) + 1).tolist()
    return dict(stream=stream, episode=ep, seed=seed, t_prom=int(prom[0]) if len(prom) else -1, rollbacks=rb)


if __name__ == "__main__":
    gt = P.ground_truth(); meta = P.load_meta(); tasks = []; acf = {}
    for name in ("usp_ForestCoverType", "usp_Electricity"):
        z = np.load(ROOT / f"docs/promising_directions/results/d2/{name}.npz"); per = []
        for ep in meta[name]["eligible_episodes"]:
            if gt[(name, ep)]["main"]: continue
            L = np.stack([z["l0"][ep], z["l1"][ep]], 1).astype(float)
            for s in range(10000, 10050): tasks.append((name, ep, L, meta[name]["delay"], s))
            a, b = z["l0"][ep][:1000].astype(int), z["l1"][ep][:1000].astype(int); d = (b - a)[a != b].astype(float)
            if len(d) > 60 and d.std() > 0:
                d = d - d.mean(); per.append([float((d[:-k] * d[k:]).mean() / d.var()) for k in range(1, 25)])
        acf[name] = np.mean(per, axis=0).tolist() if per else []
    with Pool(9) as p: rows = p.map(task, tasks, chunksize=5)
    vb = [json.loads(l) for l in gzip.open(D_ / "T30_B_RUNS.jsonl.gz", "rt")]
    L_ = ["# T38 diagnosis of rollbacks on window-stable ForestCoverType and Electricity episodes", ""]
    for name in ("usp_ForestCoverType", "usp_Electricity"):
        cw = [r for r in rows if r["stream"] == name and r["t_prom"] >= 0]; v5 = [r for r in vb if r["stream"] == name and r["t_prom"] >= 0]
        a_ = acf[name]
        L_.append(f"- {name}: VE5b rollback rate among promoted runs {np.mean([bool(r['rollbacks']) for r in v5]):.3f} (n {len(v5)}); VE5b_CW {np.mean([bool(r['rollbacks']) for r in cw]) if cw else float('nan'):.3f} (n {len(cw)}); "
                  f"mean autocorrelation of disagreement signs in events 0-999, lag 1: {a_[0]:.3f}, max over lags 1-24: {max(a_):.3f} at lag {int(np.argmax(a_)) + 1}, mean over lags: {np.mean(a_):.3f}")
    (D_ / "T38_RESULTS.md").write_text("\n".join(L_) + "\n"); print("\n".join(L_))
