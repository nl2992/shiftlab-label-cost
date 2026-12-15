"""C6 runner: replay the comparison suite on the retained datasets, parallel over episodes, resumable.

Writes one JSON line per (dataset, episode) with seed-averaged cost, labels, switches and loss per policy.
Usage: python scripts/promising_directions/sota/run_p7s_comparisons.py --out docs/promising_directions/sota/runs/c6.jsonl --workers 7
"""

from __future__ import annotations

import argparse
import json
import sys
from multiprocessing import Pool
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common_evaluator as ce  # noqa: E402
from real_datasets import DELAYS, LOSSES, STREAMS  # noqa: E402


def run_task(a):
    name, ep, ep_losses, delay, n_seeds, controls = a[:6]
    swap = bool(a[6]) if len(a) > 6 else False
    if swap:  # C6b harm control: incumbent and challenger exchange roles, so switching is the wrong move
        ep_losses = ep_losses[:, ::-1].copy()
    cfg = ce.PRIMARY_CFG
    cost, diag, problems = ce.run_dataset(
        name, ep_losses[None], budget=cfg["budget"], cq=cfg["cq"], cs=cfg["cs"], alpha=cfg["alpha"], eps=cfg["eps"],
        p_min=cfg["p_min"], n_seeds=n_seeds, delay=delay, with_controls=controls, ep_offset=ep)
    # ep_offset keys the seeds on the global episode index, matching run_vs_sota's full-array behaviour.
    return {"dataset": name, "episode": ep, "split": "dev" if ep % 2 == 0 else "confirm", "delay": delay, "n_seeds": n_seeds, "swapped_roles": swap,
            "cost": {k: float(v.mean()) for k, v in cost.items()},
            "labels": {k: float(d["labels"].mean()) for k, d in diag.items()},
            "switches": {k: float(d["switches"].mean()) for k, d in diag.items()},
            "loss": {k: float(d["loss"].mean()) for k, d in diag.items()}, "problems": problems}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--datasets", default=",".join(STREAMS))
    ap.add_argument("--n-seeds", type=int, default=ce.PRIMARY_CFG["n_seeds"])
    ap.add_argument("--workers", type=int, default=7)
    ap.add_argument("--max-episodes", type=int, default=None)
    ap.add_argument("--swap-roles", action="store_true", help="C6b harm control")
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args(argv)
    done = set()
    if a.out.exists() and a.out.read_text().strip():
        done = {(r["dataset"], r["episode"]) for r in map(json.loads, a.out.read_text().splitlines())}
    tasks = []
    for n in a.datasets.split(","):
        L, d = ce.load_losses(n, [LOSSES])
        delay = d if d is not None else DELAYS.get(n, 100)
        for ep in range(L.shape[0] if a.max_episodes is None else min(L.shape[0], a.max_episodes)):
            if (n, ep) not in done:
                tasks.append((n, ep, L[ep], delay, a.n_seeds, True, a.swap_roles))
    a.out.parent.mkdir(parents=True, exist_ok=True)
    print(f"{len(tasks)} episodes to run", flush=True)
    with Pool(a.workers) as pool, open(a.out, "a") as f:
        for row in pool.imap_unordered(run_task, tasks):
            f.write(json.dumps(row) + "\n")
            f.flush()
            print("done", row["dataset"], row["episode"], flush=True)


if __name__ == "__main__":
    main()
