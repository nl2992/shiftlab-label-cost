"""N3: gated+periodic and front-loaded+reserve baselines on the 20 streams, paired with frozen C6 seeds.
Pre-registered: sota/N3_PREREGISTRATION.md (6 configurations, fixed). Usage:
  python scripts/promising_directions/sota/n3_arms_run.py --out docs/promising_directions/sota/runs/n3.jsonl [--swap-roles]
"""
from __future__ import annotations

import argparse, json, sys
from multiprocessing import Pool
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE / "competitors"))
import common_evaluator as ce  # noqa: E402
import run_vs_sota as rv  # noqa: E402
from monitoring_baselines import FrontReserveStop, GatedPeriodicStop  # noqa: E402
from real_datasets import DELAYS, LOSSES, STREAMS  # noqa: E402
from simulator import policy_rng, run_episode  # noqa: E402

ARMS = {"gp_q05": ("gp", dict(q_mon=0.05)), "gp_q10": ("gp", dict(q_mon=0.10)),
        "fr40_q05": ("fr", dict(reserve=40, q_mon=0.05)), "fr40_q10": ("fr", dict(reserve=40, q_mon=0.10)),
        "fr80_q05": ("fr", dict(reserve=80, q_mon=0.05)), "fr80_q10": ("fr", dict(reserve=80, q_mon=0.10))}


def make(key, T, B, alpha, p_min, rng):
    kind, kw = ARMS[key]
    if kind == "gp":
        return GatedPeriodicStop(T, B, alpha, rng=rng, p_min=p_min, **kw)
    return FrontReserveStop(T, B, alpha, 0.0, rng=rng, **kw)


def task(a):
    name, ep, losses, delay, n_seeds, swap = a
    if swap:
        losses = losses[:, ::-1].copy()
    cfg = ce.PRIMARY_CFG
    T = losses.shape[0]
    out = {m: {} for m in ("cost", "labels", "switches", "loss", "promoted", "rolled_back")}
    for key in ARMS:
        acc = {m: [] for m in out}
        for si in range(n_seeds):
            preds, labels = rv.build_stream(losses, "zeros", np.random.default_rng([rv.SEED_BASE, ep, si, 7]))
            pol = make(key, T, cfg["budget"], cfg["alpha"], cfg["p_min"], policy_rng(rv.SEED_BASE, ep * 10_000 + si, key))
            res = run_episode(pol, model_predictions=preds, labels=labels, delay=delay, budget=cfg["budget"],
                              label_price=cfg["cq"], switch_cost=cfg["cs"], trace=False)
            assert res.requested_labels <= cfg["budget"]
            for m, v in (("cost", res.net_cost), ("labels", res.requested_labels), ("switches", res.deployment_switches),
                         ("loss", res.prediction_loss), ("promoted", pol.promote_event >= 0), ("rolled_back", pol.rolled_back)):
                acc[m].append(float(v))
        for m in out:
            out[m][key] = float(np.mean(acc[m]))
    return {"dataset": name, "episode": ep, "split": "dev" if ep % 2 == 0 else "confirm", "delay": delay, "n_seeds": n_seeds,
            "swapped_roles": bool(swap), **out}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n-seeds", type=int, default=100); ap.add_argument("--swap-roles", action="store_true")
    ap.add_argument("--workers", type=int, default=7); ap.add_argument("--max-episodes", type=int, default=None)
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()
    done = set()
    if a.out.exists() and a.out.read_text().strip():
        done = {(r["dataset"], r["episode"]) for r in map(json.loads, a.out.read_text().splitlines())}
    tasks = []
    for n in STREAMS:
        L, d = ce.load_losses(n, [LOSSES])
        delay = d if d is not None else DELAYS.get(n, 100)
        for ep in range(L.shape[0]):
            if (n, ep) not in done:
                tasks.append((n, ep, L[ep], delay, a.n_seeds, a.swap_roles))
    tasks = tasks[: a.max_episodes]
    a.out.parent.mkdir(parents=True, exist_ok=True)
    print(len(tasks), "episodes", flush=True)
    with Pool(a.workers) as pool, open(a.out, "a") as f:
        for row in pool.imap_unordered(task, tasks):
            f.write(json.dumps(row) + "\n"); f.flush(); print("done", row["dataset"], row["episode"], flush=True)


if __name__ == "__main__":
    main()
