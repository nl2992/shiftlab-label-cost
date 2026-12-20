"""Workstream B3: reversal-economics harness (protocol: docs/promising_directions/reversal/REVERSAL_PROTOCOL.md).

Semi-synthetic controlled reversals built from real paired-loss streams. Per episode: pass 1 finds each seed's
promotion time on the unmodified stream; the reversal swaps a fraction ``phi`` of post-onset disagreement events
(identically for every arm); all arms share the pre-promotion history by construction and the harness asserts it.

Usage: python scripts/promising_directions/reversal_harness.py --streams air_Dingling --split dev --seeds 200 \\
           --out docs/promising_directions/reversal/runs/dev.jsonl
"""

from __future__ import annotations

import argparse
import dataclasses
import json
import os
import sys
from multiprocessing import Pool
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import b3_plus_policy as b3p  # noqa: E402
from b3_plus_experiments import SEED_BASE, episode_u  # noqa: E402

b1 = b3p.b1
BUDGET, CS, CQ, ALPHA_T = 200, 5.0, 0.05, 2000
STREAMS = ("elec_MT_002", "air_Dingling", "bike_hour", "rialto", "openml_ldpa")
RHOS = (0.20, 0.50, 0.75)
PHIS = (0.65, 0.80, 1.00)
MIN_REMAIN = 200  # T - promotion decision time
MIN_POST_DIS = 10
HORIZONS = (25, 50, 100, 200, 400, 800)
FLOORS = (0.01, 0.025, 0.05, 0.10, 0.20)

# Workstream G: pacing horizon applied to EVERY arm (incl. the P3b reference), so all arms still share one
# pre-promotion history and the harness assertion holds. Env var so spawned workers see it.
_PH = os.environ.get("G_PACE_H")
PACE_H = float(_PH) if _PH else None

# Pre-promotion r = 1 (no hopeless gate) for every arm: identical pre-promotion history by construction.
COMMON = b3p.PlusParams(
    variant="P7s", acq_shape="settled", r_max=1.0, settled_floor=1.0, use_hopeless=False, pace_horizon=PACE_H
)





def make_arms() -> dict[str, b3p.PlusParams]:
    arms = {
        "P3b": COMMON,  # bit-identical to pinned b1 P3b (tests/promising_directions/test_reversal_arms.py)
        "P7s": dataclasses.replace(COMMON, settled_floor=0.0),  # settled-only P7s (hopeless gate off)
        "stop": dataclasses.replace(COMMON, post_mode="stop"),
        "full": dataclasses.replace(COMMON, post_mode="full"),
        "P7s_global_fork": dataclasses.replace(
            COMMON, settled_floor=0.0, alpha_schedule="fork_basel"
        ),
    }
    for f in FLOORS:
        arms[f"fixed_{f}"] = dataclasses.replace(COMMON, post_mode="fixed", post_floor=f)
    return arms


# ----------------------------------------------------------------------------------------- running
def run_arms(l0, l1, u, arms, p, budget=BUDGET):
    """Step all arms together on (T, n) streams; returns per-arm per-seed outputs and series."""
    T, n = l0.shape
    objs = {k: b3p.CertPlus(n, budget, CS, CQ, p, pl) for k, pl in arms.items()}
    dep = {k: np.zeros((T + 1, n), dtype=np.int8) for k in objs}
    cq_ = {k: np.zeros((T + 1, n), dtype=np.int32) for k in objs}
    dis = l0 != l1
    ndis = np.zeros(n)
    for t in range(T):
        for k, o in objs.items():
            dep[k][t] = o.dep
            o.step(t, l0[t], l1[t], dis[t], u[t], ndis)
            cq_[k][t + 1] = o.queries
        ndis = ndis + dis[t]
    out = {}
    for k, o in objs.items():
        dep[k][T] = o.dep
        out[k] = {
            "dep": dep[k],
            "cumq": cq_[k],
            "loss": o.loss.copy(),
            "queries": np.asarray(o.queries).copy(),
            "switches": np.asarray(o.switches).copy(),
            "rollbacks": np.asarray(o.rollbacks).copy(),
            "t_prom": o.t_prom.copy(),
            "exhausted": (o.rem == 0),
        }
    return out


def swap_losses(l0, l1, tau_on, phi, uswap):
    """Swap (l0, l1) on post-onset disagreement events with probability phi; disagreement indicator unchanged."""
    T, n = l0.shape
    dis = l0 != l1
    post = np.arange(T)[:, None] >= tau_on[None, :]
    sw = dis & post & (uswap < phi)
    return np.where(sw, l1, l0), np.where(sw, l0, l1)


def eligibility(base0, base1, t_prom, rho):
    """Onset, eligibility mask and exclusion counts for one rho, from the UNMODIFIED stream."""
    T = len(base0)
    n = len(t_prom)
    promoted = ~np.isnan(t_prom)
    tp = np.where(promoted, t_prom, T).astype(int)  # effective index = decision time + 1
    tau_on = tp + np.ceil(rho * (T - tp)).astype(int)
    tau_on = np.where(promoted, np.minimum(tau_on, T), T)
    dis = base0 != base1
    win = (base0 == 1) & (base1 == 0)  # incumbent wrong, challenger right
    cd = np.concatenate([[0], np.cumsum(dis)])
    cw = np.concatenate([[0], np.cumsum(win)])
    nd, nw = cd[T] - cd[tau_on], cw[T] - cw[tau_on]
    p_post = np.where(nd > 0, nw / np.maximum(nd, 1), np.nan)
    long_enough = promoted & ((T - (tp - 1)) >= MIN_REMAIN)
    reversible = long_enough & (nd >= MIN_POST_DIS) & (p_post > 0.5)
    ex = {
        "n_seeds": int(n),
        "n_not_promoted": int((~promoted).sum()),
        "n_too_late": int((promoted & ~long_enough).sum()),
        "n_not_reversible": int((long_enough & ~reversible).sum()),
        "n_eligible": int(reversible.sum()),
    }
    return np.where(reversible, tau_on, T), reversible, p_post, ex


def seed_metrics(res, l0m, l1m, tau_on):
    """Per-seed metrics for one arm on the (possibly modified) stream."""
    dep = res["dep"]
    T, n = l0m.shape
    idx = np.arange(n)
    t = np.arange(T)[:, None]
    post = t >= tau_on[None, :]
    rb = (dep[:-1] == 1) & (dep[1:] == 0)  # rollback decided at t
    rb_post = rb & post
    detected = rb_post.any(0)
    delay = np.where(detected, np.argmax(rb_post, 0) + 1 - tau_on, T - tau_on)  # restricted at horizon
    tp = np.where(np.isnan(res["t_prom"]), 0, res["t_prom"]).astype(int)
    labels_pre = res["cumq"][tp, idx]
    harm = ((dep[:-1] == 1) * (l1m - l0m) * post).sum(0)
    cost = res["loss"] + CQ * res["queries"] + CS * res["switches"]
    return {
        "detected": detected.astype(float),
        "delay": delay.astype(float),
        "pre_onset_rollback": (rb & ~post).any(0).astype(float),
        "challenger_at_onset": (dep[np.minimum(tau_on, T), idx] == 1).astype(float),
        "excess_harm": harm.astype(float),
        "labels": res["queries"].astype(float),
        "labels_post_promotion": (res["queries"] - labels_pre).astype(float),
        "switches": res["switches"].astype(float),
        "rollbacks": res["rollbacks"].astype(float),
        "loss": res["loss"].astype(float),
        "C_labels": CQ * res["queries"].astype(float),
        "C_switches": CS * res["switches"].astype(float),
        "J": cost.astype(float),
        "exhausted": res["exhausted"].astype(float),
        "_delay_raw": delay,
        "_detected": detected,
    }


def aggregate(m, mask):
    out = {k: float(v[mask].mean()) for k, v in m.items() if not k.startswith("_")}
    d, det = m["_delay_raw"][mask], m["_detected"][mask]
    for h in HORIZONS:
        out[f"det_within_{h}"] = float((det & (d <= h)).mean())
    k = int(mask.sum())
    out["n"] = k
    # detection among seeds actually deployed on the challenger at onset (secondary)
    on = mask & (m["challenger_at_onset"] > 0)
    out["detected_given_on_challenger"] = float(m["detected"][on].mean()) if on.any() else None
    out["n_on_challenger"] = int(on.sum())
    return out


# ----------------------------------------------------------------------------------------- episode
def run_episode(l0, l1, u, delay, rng_key, arms=None, rhos=RHOS, phis=PHIS):
    arms = arms or make_arms()
    T, n = u.shape
    l0 = np.asarray(l0, dtype=float)
    l1 = np.asarray(l1, dtype=float)
    p = b1.Params(T=T, delay=delay, cq=CQ, alpha=0.05)
    b0 = np.repeat(l0[:, None], n, axis=1)
    b1_ = np.repeat(l1[:, None], n, axis=1)
    control = run_arms(b0, b1_, u, arms, p)
    t_prom = control["P3b"]["t_prom"]
    uswap = np.random.default_rng(np.random.SeedSequence(rng_key)).random((T, n))
    cells = {}
    for rho in rhos:
        tau_on, elig, p_post, ex = eligibility(l0, l1, t_prom, rho)
        cell = {"exclusions": ex, "control": {}, "phi": {}}
        for k in arms:
            assert np.array_equal(control[k]["t_prom"], t_prom, equal_nan=True), ("control", k)
            cell["control"][k] = aggregate(seed_metrics(control[k], b0, b1_, tau_on), elig)
        if elig.any():
            cell["p_post_native_challenger_win"] = float(np.nanmean(p_post[elig]))
        for phi in phis:
            m0, m1 = swap_losses(b0, b1_, np.where(elig, tau_on, T), phi, uswap)
            res = run_arms(m0, m1, u, arms, p)
            win = (m0 == 1) & (m1 == 0)
            dis = m0 != m1
            postm = np.arange(T)[:, None] >= tau_on[None, :]
            nd = (dis & postm).sum(0)
            pa = np.where(nd > 0, (win & postm).sum(0) / np.maximum(nd, 1), np.nan)
            cell["phi"][str(phi)] = {
                "p_post_after_swap_challenger_win": float(np.nanmean(pa[elig])) if elig.any() else None,
                "arms": {},
            }
            for k in arms:
                # modifications start at tau_on > promotion, so the pre-promotion history must not change
                assert np.array_equal(res[k]["t_prom"], t_prom, equal_nan=True), (phi, k)
                cell["phi"][str(phi)]["arms"][k] = aggregate(seed_metrics(res[k], m0, m1, tau_on), elig)
        cells[str(rho)] = cell
    return cells


# ----------------------------------------------------------------------------------------- driver
def _task(args):
    name, ep, l0, l1, delay, seeds, stream_id = args
    u = episode_u(ep, seeds, len(l0))
    cells = run_episode(l0, l1, u, delay, [SEED_BASE, stream_id, ep, 7919])
    return {"stream": name, "episode": ep, "split": "dev" if ep % 2 == 0 else "confirm",
            "delay": delay, "seeds": seeds, "cells": cells}


def main(argv=None):
    from real_datasets import DATASETS, LOSSES

    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--streams", nargs="+", default=list(STREAMS))
    ap.add_argument("--split", choices=["dev", "confirm", "all"], default="dev")
    ap.add_argument("--seeds", type=int, default=200)
    ap.add_argument("--max-episodes", type=int, default=None)
    ap.add_argument("--workers", type=int, default=7)
    ap.add_argument("--pace-horizon", type=float, default=None, help="workstream G candidate H, applied to all arms")
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args(argv)
    if a.pace_horizon is not None and a.pace_horizon != PACE_H:
        raise SystemExit("set G_PACE_H=<H> in the environment (spawned workers read it at import)")
    tasks = []
    for sid, name in enumerate(STREAMS):
        if name not in a.streams:
            continue
        z = np.load(LOSSES / f"{name}.npz")
        eps = [e for e in range(len(z["l0"])) if a.split == "all" or (e % 2 == 0) == (a.split == "dev")]
        for ep in eps[: a.max_episodes]:
            tasks.append((name, ep, z["l0"][ep], z["l1"][ep], DATASETS[name]["delay"], a.seeds, sid))
    a.out.parent.mkdir(parents=True, exist_ok=True)
    done = set()
    if a.out.exists():
        done = {(r["stream"], r["episode"]) for r in map(json.loads, a.out.read_text().splitlines() if a.out.read_text() else [])}
    tasks = [t for t in tasks if (t[0], t[1]) not in done]
    print(f"{len(tasks)} episodes to run ({len(done)} already in {a.out})")
    with Pool(a.workers) as pool, open(a.out, "a") as f:
        for row in pool.imap_unordered(_task, tasks):
            f.write(json.dumps(row) + "\n")
            f.flush()
            print("done", row["stream"], row["episode"], flush=True)


if __name__ == "__main__":
    main()
