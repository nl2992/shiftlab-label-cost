"""G4: run the selected candidate (P7s with pace_horizon=H) on the CONFIRM split only, paired with the frozen C6 run.

Uses the same seeds, stream construction and policy RNG name as C6 (`run_vs_sota.run_dataset`), so differences against the
C6 comparator columns in runs/c6.jsonl are paired. Writes rows with cost key ``P7s_E2`` (labels, switches, loss alike).
Pre-registered: docs/promising_directions/sota/G_PREREGISTRATION.md. Run once.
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
KEY = "P7s_E2"


def task(a):
    name, ep, losses, delay, n_seeds, H, swap = a
    if swap:
        losses = losses[:, ::-1].copy()
    base = _ORIG()
    d = {f: getattr(base, f) for f in base.__dataclass_fields__}
    d["pace_horizon"] = H
    ad.p7s_plus_params = lambda: PlusParams(**d)
    cfg = ce.PRIMARY_CFG
    T = losses.shape[0]
    cost, lab, sw, lo = [], [], [], []
    for si in range(n_seeds):
        preds, labels = rv.build_stream(losses, "zeros", np.random.default_rng([rv.SEED_BASE, ep, si, 7]))
        pol = rv.make_p7s(T, cfg["budget"], cfg["cs"], cfg["cq"], cfg["alpha"], delay, policy_rng(rv.SEED_BASE, ep * 10_000 + si, "P7s"))
        res = run_episode(pol, model_predictions=preds, labels=labels, delay=delay, budget=cfg["budget"],
                          label_price=cfg["cq"], switch_cost=cfg["cs"], trace=False)
        assert res.requested_labels <= cfg["budget"]
        cost.append(res.net_cost); lab.append(res.requested_labels); sw.append(res.deployment_switches); lo.append(res.prediction_loss)
    return {"dataset": name, "episode": ep, "split": "dev" if ep % 2 == 0 else "confirm", "delay": delay, "n_seeds": n_seeds,
            "swapped_roles": bool(swap), "pace_horizon": H, "cost": {KEY: float(np.mean(cost))}, "labels": {KEY: float(np.mean(lab))},
            "switches": {KEY: float(np.mean(sw))}, "loss": {KEY: float(np.mean(lo))}}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--split", choices=["dev", "confirm"], required=True)
    ap.add_argument("--H", type=float, default=200.0)
    ap.add_argument("--n-seeds", type=int, default=100)
    ap.add_argument("--swap-roles", action="store_true")
    ap.add_argument("--workers", type=int, default=7)
    ap.add_argument("--max-episodes", type=int, default=None)
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()
    tasks = []
    for n in STREAMS:
        L, d = ce.load_losses(n, [LOSSES])
        delay = d if d is not None else DELAYS.get(n, 100)
        for ep in range(L.shape[0]):
            if (ep % 2 == 0) == (a.split == "dev"):
                tasks.append((n, ep, L[ep], delay, a.n_seeds, a.H, a.swap_roles))
    tasks = tasks[: a.max_episodes]
    a.out.parent.mkdir(parents=True, exist_ok=True)
    with Pool(a.workers) as pool, open(a.out, "w") as f:
        for row in pool.imap_unordered(task, tasks):
            f.write(json.dumps(row) + "\n"); f.flush(); print("done", row["dataset"], row["episode"], flush=True)


if __name__ == "__main__":
    main()
