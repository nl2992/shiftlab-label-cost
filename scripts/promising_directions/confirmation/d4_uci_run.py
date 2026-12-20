"""D4 UCI: registered arms on eligible episodes of the valid files (confirmation/D4_UCI_PROTOCOL.md). python d4_uci_run.py --out docs/promising_directions/results/d2/uci_runs.jsonl"""
import argparse, json, sys
from multiprocessing import Pool
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[3]
SOTA = ROOT / "scripts/promising_directions/sota"
sys.path.insert(0, str(SOTA)); sys.path.insert(0, str(SOTA / "competitors")); sys.path.insert(0, str(ROOT / "scripts/promising_directions"))
import run_vs_sota as rv  # noqa: E402
from n5_harness import ARMS  # noqa: E402
from simulator import policy_rng, run_episode  # noqa: E402
from ve5 import VE5  # noqa: E402

ARM_LIST = ["VE5b", "VE3", "VE3b", "fr80_q05", "P7s_native", "P3b_ungated", "P7s_stop", "discern_literal", "VE6"]
BUDGET, PRICE, SWITCH, SEEDS = 200, 0.05, 5.0, range(11000, 11050)
ARMS = dict(ARMS); ARMS["VE5b"] = lambda T, B, cq, cs, d, r: VE5(T, B, 0.05, rng=r, start=3.0, full=30.0, name="VE5b")
from ve6 import VE6  # noqa: E402
ARMS["VE6"] = lambda T, B, cq, cs, d, r: VE6(T, B, 0.05, rng=r, name="VE6", c_q=0.05, c_s=5.0, delay=24)


def task(a):
    stream, ep, losses, delay, seed, arm = a
    preds, labels = rv.build_stream(losses, "zeros", np.random.default_rng(0))
    pol = ARMS[arm](losses.shape[0], BUDGET, PRICE, SWITCH, delay, policy_rng(7919, seed, arm))
    res = run_episode(pol, model_predictions=preds, labels=labels, delay=delay, budget=BUDGET, label_price=PRICE, switch_cost=SWITCH, trace=True)
    assert res.requested_labels <= BUDGET
    dep = np.array([r["deployed_model"] for r in res.records]); rb = np.flatnonzero((dep[1:] == 0) & (dep[:-1] == 1)) + 1
    return {"stream": stream, "episode": ep, "seed": seed, "arm": arm, "cost": float(res.net_cost), "labels": int(res.requested_labels), "promoted": bool((dep == 1).any()),
            "rb_early": int((rb < 1000).sum()), "rb_late": int((rb >= 1000).sum())}


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--out", required=True); a = ap.parse_args()
    meta = json.load(open(ROOT / "docs/promising_directions/confirmation/D4_UCI_STREAMS.json")); tasks = []
    for name, m in meta.items():
        if not m["valid"]: continue
        z = np.load(ROOT / f"docs/promising_directions/results/d2/{name}.npz")
        for ep in m["eligible_episodes"]:
            L = np.stack([z["l0"][ep], z["l1"][ep]], 1).astype(float)
            for s in SEEDS:
                for arm in ARM_LIST: tasks.append((name, ep, L, m["delay"], s, arm))
    print(len(tasks), "tasks", flush=True)
    with Pool(7) as p, open(a.out, "w") as f:
        for r in p.imap_unordered(task, tasks, chunksize=40): f.write(json.dumps(r) + "\n")
