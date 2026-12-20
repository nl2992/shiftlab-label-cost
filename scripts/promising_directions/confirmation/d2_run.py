"""D2: run the frozen arms on fresh real loss streams (results/d2/*.npz), paired seeds. Registered in confirmation/D2_GAS_PROTOCOL.md.
Usage: python scripts/promising_directions/confirmation/d2_run.py --stream gas_sensor --out docs/promising_directions/results/d2/gas_sensor_runs.jsonl"""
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

ARM_LIST = ["VE3", "fr80_q05", "P3b_ungated", "P7s_native", "P7s_stop", "discern_literal"]
BUDGET, PRICE, SWITCH, SEEDS = 200, 0.05, 5.0, range(5000, 5100)


def task(a):
    stream, ep, losses, delay, seed, arm = a
    preds, labels = rv.build_stream(losses, "zeros", np.random.default_rng(0))
    pol = ARMS[arm](losses.shape[0], BUDGET, PRICE, SWITCH, delay, policy_rng(7919, seed, arm))
    res = run_episode(pol, model_predictions=preds, labels=labels, delay=delay, budget=BUDGET, label_price=PRICE, switch_cost=SWITCH, trace=True)
    assert res.requested_labels <= BUDGET
    dep = np.array([r["deployed_model"] for r in res.records])
    return {"stream": stream, "episode": ep, "seed": seed, "arm": arm, "cost": float(res.net_cost), "labels": int(res.requested_labels),
            "switches": int(res.deployment_switches), "rollbacks": int(((dep[1:] == 0) & (dep[:-1] == 1)).sum()), "promoted": bool((dep == 1).any())}


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--stream", required=True); ap.add_argument("--out", required=True)
    a = ap.parse_args()
    z = np.load(ROOT / f"docs/promising_directions/results/d2/{a.stream}.npz")
    delay = json.load(open(ROOT / "docs/promising_directions/confirmation/D2_STREAMS.json"))[a.stream]["delay"]
    tasks = [(a.stream, ep, np.stack([z["l0"][ep], z["l1"][ep]], 1).astype(float), delay, s, arm)
             for ep in range(len(z["l0"])) for s in SEEDS for arm in ARM_LIST]
    print(len(tasks), "tasks", flush=True)
    with Pool(7) as p, open(a.out, "w") as f:
        for r in p.imap_unordered(task, tasks, chunksize=20):
            f.write(json.dumps(r) + "\n")
