"""P2-40 real-stream check: copy of n9_dev_run with VE5b added (n9_dev_run.py unchanged). Original docstring: N9 dev runner (copy of n6b_run with parity/seed/arm options; n6b_run.py is unchanged). N6b: spliced reversal on the real streams (sota/N6B_PREREGISTRATION.md). Usage: python n6b_run.py --out runs/n6b.jsonl"""
import argparse, json, sys
from multiprocessing import Pool
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE / "competitors")); sys.path.insert(0, str(HERE.parent))
import run_vs_sota as rv  # noqa: E402
from n5_harness import ARMS  # noqa: E402
from real_datasets import DELAYS, LOSSES, STREAMS  # noqa: E402
from simulator import policy_rng, run_episode  # noqa: E402
from ve5 import VE5  # noqa: E402
ARMS = dict(ARMS)
ARMS['VE5b'] = lambda T, Bg, cq, cs, d, r: VE5(T, Bg, 0.05, rng=r, start=3.0, full=30.0, name='VE5b')

ARM_LIST = ["VE5b", "VE3", "VE3b", "fr80_q05", "P7s_native", "P3b_ungated"]
T0, B, PRICE, SWITCH = 1000, 200, 0.05, 5.0
SEEDS = range(0, 50)
PARITY = 0   # even-indexed episodes (dev); set to 1 for the registered confirmation


def task(a):
    name, ep, kind, losses, delay, seed, arm = a
    preds, labels = rv.build_stream(losses, "zeros", np.random.default_rng(0))
    pol = ARMS[arm](losses.shape[0], B, PRICE, SWITCH, delay, policy_rng(7919, seed, arm))
    res = run_episode(pol, model_predictions=preds, labels=labels, delay=delay, budget=B, label_price=PRICE, switch_cost=SWITCH, trace=True)
    assert res.requested_labels <= B
    dep = np.array([r["deployed_model"] for r in res.records])
    rb = np.flatnonzero((dep[1:] == 0) & (dep[:-1] == 1)) + 1
    return {"stream": name, "episode": ep, "kind": kind, "seed": seed, "arm": arm, "cost": float(res.net_cost), "labels": int(res.requested_labels),
            "promoted": bool((dep == 1).any()), "detected": bool((rb >= T0).any()) if kind == "spliced" else False,
            "false_rb": int((rb < T0).sum()) if kind == "spliced" else int(len(rb))}


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--out", required=True); ap.add_argument("--parity", type=int, default=0); ap.add_argument("--seeds", default="0:50"); ap.add_argument("--arms", default=",".join(ARM_LIST)); a = ap.parse_args()
    s0, s1 = map(int, a.seeds.split(":")); seeds = range(s0, s1); arms = a.arms.split(",")
    tasks = []
    for name in STREAMS:
        z = np.load(LOSSES / f"{name}.npz")
        for ep, (l0, l1) in enumerate(zip(z["l0"], z["l1"])):
            if ep % 2 != a.parity or l1[:T0].sum() >= l0[:T0].sum():
                continue
            ctl = np.stack([l0, l1], 1).astype(float)
            spl = ctl.copy(); spl[T0:] = ctl[T0:, ::-1]
            for kind, L in (("spliced", spl), ("control", ctl)):
                for s in seeds:
                    for arm in arms:
                        tasks.append((name, ep, kind, L, DELAYS[name], s, arm))
    print(len(tasks), "tasks", flush=True)
    with Pool(7) as p, open(a.out, "w") as f:
        for r in p.imap_unordered(task, tasks, chunksize=50):
            f.write(json.dumps(r) + "\n")
