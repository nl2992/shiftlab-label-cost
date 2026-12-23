"""T30 per T30_PREREGISTRATION.md. Part B: rerun VE5b on window-stable ForestCoverType and Electricity episodes, logging rollback timing."""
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
from ve5 import VE5  # noqa: E402
Pool = mp.get_context("fork").Pool
BUDGET, PRICE, SWITCH = 200, 0.05, 5.0


def task(a):
    stream, ep, L, delay, seed = a
    preds, labels = rv.build_stream(L, "zeros", np.random.default_rng(0))
    pol = VE5(L.shape[0], BUDGET, 0.05, rng=policy_rng(7919, seed, "VE5b"), start=3.0, full=30.0, name="VE5b")
    res = run_episode(pol, model_predictions=preds, labels=labels, delay=delay, budget=BUDGET, label_price=PRICE, switch_cost=SWITCH, trace=True)
    dep = np.array([r["deployed_model"] for r in res.records]); prom = np.flatnonzero(dep == 1)
    rb = (np.flatnonzero((dep[1:] == 0) & (dep[:-1] == 1)) + 1).tolist()
    a0, b0 = L[:, 0].astype(int), L[:, 1].astype(int)
    shares = []
    for t in rb:
        x, y = a0[t:t + 300], b0[t:t + 300]; dis = x != y
        shares.append(float((y > x).sum() / dis.sum()) if dis.sum() else None)
    return dict(stream=stream, episode=ep, seed=seed, t_prom=int(prom[0]) if len(prom) else -1, rollbacks=rb, post_share=shares, cost=float(res.net_cost))


if __name__ == "__main__":
    gt = P.ground_truth(); meta = P.load_meta(); tasks = []
    for name in ("usp_ForestCoverType", "usp_Electricity"):
        z = np.load(ROOT / f"docs/promising_directions/results/d2/{name}.npz")
        for ep in meta[name]["eligible_episodes"]:
            if gt[(name, ep)]["main"]: continue
            L = np.stack([z["l0"][ep], z["l1"][ep]], 1).astype(float)
            for s in range(10000, 10050): tasks.append((name, ep, L, meta[name]["delay"], s))
    print(len(tasks), "tasks", flush=True)
    with Pool(9) as p, gzip.open(ROOT / "docs/promising_directions/ijcai27/T30_B_RUNS.jsonl.gz", "wt") as f:
        for r in p.imap_unordered(task, tasks, chunksize=5): f.write(json.dumps(r) + "\n")
