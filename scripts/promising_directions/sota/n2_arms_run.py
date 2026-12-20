"""N2: stop-at-verdict and fixed-floor P7s arms on the 20 streams, paired with the frozen C6 run.

Same seeds, stream construction and policy RNG as C6 (run_vs_sota.make_p7s). Pre-registered: sota/N2_PREREGISTRATION.md.
Usage: python scripts/promising_directions/sota/n2_arms_run.py --out docs/promising_directions/sota/runs/n2.jsonl [--swap-roles] [--max-episodes N] [--check]
"""
from __future__ import annotations

import argparse, json, sys
from multiprocessing import Pool
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common_evaluator as ce  # noqa: E402
import run_vs_sota as rv  # noqa: E402
import b3_plus_policy_adapter as ad  # noqa: E402
from b3_plus_policy import PlusParams  # noqa: E402
from real_datasets import DELAYS, LOSSES, STREAMS  # noqa: E402
from simulator import run_episode, policy_rng  # noqa: E402

_ORIG = ad.p7s_plus_params
ARMS = {"P7s_native": {}, "P7s_stop": {"post_mode": "stop"}, "P7s_fix01": {"post_mode": "fixed", "post_floor": 0.01},
        "P7s_fix05": {"post_mode": "fixed", "post_floor": 0.05}, "P7s_fix10": {"post_mode": "fixed", "post_floor": 0.10}}


def task(a):
    name, ep, losses, delay, n_seeds, swap, arms = a
    if swap:
        losses = losses[:, ::-1].copy()
    cfg = ce.PRIMARY_CFG
    T = losses.shape[0]
    out = {"cost": {}, "labels": {}, "switches": {}, "loss": {}}
    base = _ORIG()
    for key in arms:
        d = {f: getattr(base, f) for f in base.__dataclass_fields__}
        d.update(ARMS[key])
        ad.p7s_plus_params = lambda d=d: PlusParams(**d)
        cost, lab, sw, lo = [], [], [], []
        for si in range(n_seeds):
            preds, labels = rv.build_stream(losses, "zeros", np.random.default_rng([rv.SEED_BASE, ep, si, 7]))
            pol = rv.make_p7s(T, cfg["budget"], cfg["cs"], cfg["cq"], cfg["alpha"], delay, policy_rng(rv.SEED_BASE, ep * 10_000 + si, "P7s"))
            res = run_episode(pol, model_predictions=preds, labels=labels, delay=delay, budget=cfg["budget"],
                              label_price=cfg["cq"], switch_cost=cfg["cs"], trace=False)
            assert res.requested_labels <= cfg["budget"]
            cost.append(res.net_cost); lab.append(res.requested_labels); sw.append(res.deployment_switches); lo.append(res.prediction_loss)
        out["cost"][key] = float(np.mean(cost)); out["labels"][key] = float(np.mean(lab))
        out["switches"][key] = float(np.mean(sw)); out["loss"][key] = float(np.mean(lo))
    ad.p7s_plus_params = _ORIG
    return {"dataset": name, "episode": ep, "split": "dev" if ep % 2 == 0 else "confirm", "delay": delay, "n_seeds": n_seeds,
            "swapped_roles": bool(swap), **out}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n-seeds", type=int, default=100)
    ap.add_argument("--swap-roles", action="store_true")
    ap.add_argument("--workers", type=int, default=7)
    ap.add_argument("--max-episodes", type=int, default=None)
    ap.add_argument("--arms", default=",".join(ARMS))
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()
    arms = a.arms.split(",")
    done = set()
    if a.out.exists() and a.out.read_text().strip():
        done = {(r["dataset"], r["episode"]) for r in map(json.loads, a.out.read_text().splitlines())}
    tasks = []
    for n in STREAMS:
        L, d = ce.load_losses(n, [LOSSES])
        delay = d if d is not None else DELAYS.get(n, 100)
        for ep in range(L.shape[0]):
            if (n, ep) not in done:
                tasks.append((n, ep, L[ep], delay, a.n_seeds, a.swap_roles, arms))
    tasks = tasks[: a.max_episodes]
    a.out.parent.mkdir(parents=True, exist_ok=True)
    print(len(tasks), "episodes", flush=True)
    with Pool(a.workers) as pool, open(a.out, "a") as f:
        for row in pool.imap_unordered(task, tasks):
            f.write(json.dumps(row) + "\n"); f.flush(); print("done", row["dataset"], row["episode"], flush=True)


if __name__ == "__main__":
    main()
