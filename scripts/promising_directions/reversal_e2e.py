"""B7 secondary: end-to-end policies under the same controlled reversals (protocol Section 5, last paragraph).

Unlike the fork analysis, the arms here differ BEFORE promotion (headline P7s has the hopeless gate, global P7s spends alpha
from segment 1), so they promote at different times. The stream modification is therefore fixed by the reference arm (P3b):
onset, eligibility and swaps are computed from P3b's promotion time and applied identically to every arm. An arm that promotes
after the onset, or never, is scored as it behaves; promotion rates are reported.

Reuses reversal_harness unchanged. Usage:
  python scripts/promising_directions/reversal_e2e.py --split confirm --out docs/promising_directions/reversal/runs/e2e_confirm.jsonl
"""

from __future__ import annotations

import argparse
import dataclasses
import json
import sys
from multiprocessing import Pool
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import reversal_harness as h  # noqa: E402
from b3_plus_experiments import SEED_BASE, _plus_params, episode_u  # noqa: E402

b1, b3p = h.b1, h.b3p


def e2e_arms():
    head = _plus_params("P7s")  # headline: hopeless gate on, settled floor 0
    return {
        "P3b": h.COMMON,
        "P7s_headline": head,
        "P7s_global": dataclasses.replace(head, alpha_schedule="basel"),
        "P7s_stop_at_verdict": dataclasses.replace(head, post_mode="stop"),
        "P7s_global_p3b_pacing": dataclasses.replace(h.COMMON, alpha_schedule="basel"),
    }


def run_episode_e2e(l0, l1, u, delay, rng_key, rhos=h.RHOS, phis=h.PHIS):
    arms = e2e_arms()
    T, n = u.shape
    l0 = np.asarray(l0, dtype=float)
    l1 = np.asarray(l1, dtype=float)
    p = b1.Params(T=T, delay=delay, cq=h.CQ, alpha=0.05)
    b0 = np.repeat(l0[:, None], n, axis=1)
    b1_ = np.repeat(l1[:, None], n, axis=1)
    control = h.run_arms(b0, b1_, u, arms, p)
    t_prom_ref = control["P3b"]["t_prom"]
    uswap = np.random.default_rng(np.random.SeedSequence(rng_key)).random((T, n))
    cells = {}
    for rho in rhos:
        tau_on, elig, _, ex = h.eligibility(l0, l1, t_prom_ref, rho)
        cell = {"exclusions": ex, "control": {}, "phi": {}}
        for k in arms:
            m = h.seed_metrics(control[k], b0, b1_, tau_on)
            cell["control"][k] = h.aggregate(m, elig)
            cell["control"][k]["promoted"] = float((~np.isnan(control[k]["t_prom"]))[elig].mean()) if elig.any() else None
        for phi in phis:
            m0, m1 = h.swap_losses(b0, b1_, np.where(elig, tau_on, T), phi, uswap)
            res = h.run_arms(m0, m1, u, arms, p)
            out = {}
            for k in arms:
                m = h.seed_metrics(res[k], m0, m1, tau_on)
                out[k] = h.aggregate(m, elig)
                out[k]["promoted"] = float((~np.isnan(res[k]["t_prom"]))[elig].mean()) if elig.any() else None
                out[k]["promoted_before_onset"] = float((res[k]["t_prom"] <= tau_on)[elig].mean()) if elig.any() else None
            cell["phi"][str(phi)] = {"arms": out}
        cells[str(rho)] = cell
    return cells


def _task(args):
    name, ep, l0, l1, delay, seeds, stream_id = args
    u = episode_u(ep, seeds, len(l0))
    return {"stream": name, "episode": ep, "split": "dev" if ep % 2 == 0 else "confirm", "delay": delay,
            "seeds": seeds, "cells": run_episode_e2e(l0, l1, u, delay, [SEED_BASE, stream_id, ep, 7919])}


def main(argv=None):
    from real_datasets import DATASETS, LOSSES

    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--split", choices=["dev", "confirm", "all"], default="confirm")
    ap.add_argument("--seeds", type=int, default=200)
    ap.add_argument("--workers", type=int, default=7)
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args(argv)
    tasks = []
    for sid, name in enumerate(h.STREAMS):
        z = np.load(LOSSES / f"{name}.npz")
        for ep in range(len(z["l0"])):
            if a.split == "all" or (ep % 2 == 0) == (a.split == "dev"):
                tasks.append((name, ep, z["l0"][ep], z["l1"][ep], DATASETS[name]["delay"], a.seeds, sid))
    a.out.parent.mkdir(parents=True, exist_ok=True)
    done = set()
    if a.out.exists() and a.out.read_text():
        done = {(r["stream"], r["episode"]) for r in map(json.loads, a.out.read_text().splitlines())}
    tasks = [t for t in tasks if (t[0], t[1]) not in done]
    print(f"{len(tasks)} episodes to run")
    with Pool(a.workers) as pool, open(a.out, "a") as f:
        for row in pool.imap_unordered(_task, tasks):
            f.write(json.dumps(row) + "\n")
            f.flush()
            print("done", row["stream"], row["episode"], flush=True)


if __name__ == "__main__":
    main()
