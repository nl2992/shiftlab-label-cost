"""Workstream A3: Monte Carlo for episode-level false-switch control (docs/.../GLOBAL_ALPHA_SPENDING.md).

Stochastic-loss streams (not replays): per event a disagreement occurs with probability RHO; given a
disagreement, model 1 is the correct one with probability (1 + c_t) / 2 where c_t is the regime
contrast. The truth is a deterministic function of time, so "segment j ended in a false switch" can be
computed exactly: the deployed model was never worse, in conditional mean, over events
[sigma_j, t_j - d] (the events the crossing used).

World: K blocks. Block k = NULL stretch (c = 0, no model better) then ALT stretch (|c| = strength,
the model not deployed at the start of the block's alternative is better; the better model alternates
1, 0, 1, ...). A well-behaved policy makes one legitimate switch per block (K switches in all). A
switch fired during a NULL stretch, or before the alternative started, is a false switch.

Policies: P3b (pinned b1, per-segment), P7s per-segment, P7s basel, P7s harmonic.

Usage: python scripts/promising_directions/a3_global_alpha_mc.py --paths 2000 --K 1 2 5 10 --alpha 0.05
"""

from __future__ import annotations

import argparse
import dataclasses
import json
import sys
import time
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import b3_plus_policy as b3p  # noqa: E402
from b3_plus_experiments import _plus_params  # noqa: E402

b1 = b3p.b1
ROOT = Path(__file__).resolve().parents[2]
RHO = 0.4  # disagreement rate
NULL_LEN, ALT_LEN = 300, 300
CS, CQ = 5.0, 0.05


def contrast(K: int, strength: float):
    """c_t for model 1 over model 0 (E[l0 - l1] = RHO * c_t), and the block layout."""
    T = K * (NULL_LEN + ALT_LEN)
    c = np.zeros(T)
    for k in range(K):
        a = k * (NULL_LEN + ALT_LEN) + NULL_LEN
        c[a : a + ALT_LEN] = strength if k % 2 == 0 else -strength
    return c


def draw(c: np.ndarray, n: int, rng):
    T = len(c)
    dis = rng.random((T, n)) < RHO
    m1_right = rng.random((T, n)) < (1 + c[:, None]) / 2
    l0 = (dis & m1_right).astype(float)  # model 0 wrong when model 1 is right
    l1 = (dis & ~m1_right).astype(float)
    return l0, l1, rng.random((T, n))


def false_switch_stats(dep_series: np.ndarray, c: np.ndarray, d: int):
    """dep_series: (T+1, n) deployed model at the start of each event (last row: final)."""
    T = len(c)
    chg = dep_series[1:] != dep_series[:-1]
    cum = np.cumsum(chg, axis=0)
    nsw = cum[-1]
    adv1 = RHO * c  # E[l0 - l1]: advantage of model 1 over model 0
    pos = {0: np.concatenate([[0], np.cumsum(adv1 > 0)]), 1: np.concatenate([[0], np.cumsum(adv1 < 0)])}
    n = dep_series.shape[1]
    n_false = np.zeros(n, dtype=int)
    prev_t = np.full(n, -1)
    for j in range(1, int(nsw.max()) + 1):
        has = nsw >= j
        t_j = np.argmax(cum >= j, axis=0)  # decision time of the j-th switch
        a = (j - 1) % 2  # deployed model in segment j (starts on model 0)
        lo, hi = prev_t + 1, t_j - d  # events whose labels the crossing used
        cnt = pos[a][np.clip(hi + 1, 0, T)] - pos[a][np.clip(lo, 0, T)]
        n_false += has & (hi >= lo) & (cnt == 0)
        prev_t = np.where(has, t_j, prev_t)
    return nsw, n_false


def run(K, strength, alpha, delay, budget, paths, seed):
    c = contrast(K, strength)
    T = len(c)
    rng = np.random.default_rng(seed)
    l0, l1, u = draw(c, paths, rng)
    p = b1.Params(T=T, delay=delay, cq=CQ, alpha=alpha)
    base = _plus_params("P7s")
    objs = {
        "P3b": b1.Cert(paths, budget, 0, "P3b", p),
        "P7s_per_segment": b3p.CertPlus(paths, budget, CS, CQ, p, base),
        "P7s_basel": b3p.CertPlus(paths, budget, CS, CQ, p, dataclasses.replace(base, alpha_schedule="basel")),
        "P7s_harmonic": b3p.CertPlus(paths, budget, CS, CQ, p, dataclasses.replace(base, alpha_schedule="harmonic")),
    }
    dis = l0 != l1
    series = {k: np.zeros((T + 1, paths), dtype=np.int8) for k in objs}
    ndis = np.zeros(paths)
    for t in range(T):
        for k, o in objs.items():
            series[k][t] = o.dep
            if k == "P3b":
                o.step(t, l0[t], l1[t], dis[t], u[t], ndis)
            else:
                o.step(t, l0[t], l1[t], dis[t], u[t], ndis)
        ndis = ndis + dis[t]
    out = {}
    for k, o in objs.items():
        series[k][T] = o.dep
        nsw, nf = false_switch_stats(series[k], c, delay)
        out[k] = {
            "n_false": nf,
            "n_switch": nsw,
            "labels": np.asarray(o.queries, dtype=float),
            "cost": o.loss + CQ * o.queries + CS * o.switches,
            "exhausted": (o.rem == 0).astype(float),
        }
    return out


def summarise(parts, K):
    out = {}
    for k in parts[0]:
        cat = {f: np.concatenate([p[k][f] for p in parts]) for f in parts[0][k]}
        n = len(cat["n_false"])
        pf = float(np.mean(cat["n_false"] > 0))
        legit = cat["n_switch"] - cat["n_false"]
        out[k] = {
            "p_any_false": pf,
            "p_any_false_ci95": float(1.96 * np.sqrt(pf * (1 - pf) / n)),
            "n_any_false": int((cat["n_false"] > 0).sum()),
            "mean_false": float(cat["n_false"].mean()),
            "mean_switches": float(cat["n_switch"].mean()),
            "mean_legit_switches": float(legit.mean()),
            "p_all_K_legit": float(np.mean(legit >= K)),
            "mean_labels": float(cat["labels"].mean()),
            "mean_cost": float(cat["cost"].mean()),
            "p_budget_exhausted": float(cat["exhausted"].mean()),
        }
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--paths", type=int, default=2000)
    ap.add_argument("--K", type=int, nargs="+", default=[1, 2, 5, 10])
    ap.add_argument("--alpha", type=float, nargs="+", default=[0.05])
    ap.add_argument("--delay", type=int, nargs="+", default=[50])
    ap.add_argument("--strength", type=float, nargs="+", default=[0.8])
    ap.add_argument("--budget-per-block", type=int, default=150)
    ap.add_argument("--chunk", type=int, default=4000)
    ap.add_argument("--seed", type=int, default=20261214)
    ap.add_argument("--out", type=Path, default=None)
    a = ap.parse_args()
    rows = []
    for K in a.K:
        for al in a.alpha:
            for d in a.delay:
                for s in a.strength:
                    t0 = time.time()
                    parts = []
                    for ci, lo in enumerate(range(0, a.paths, a.chunk)):
                        m = min(a.chunk, a.paths - lo)
                        parts.append(run(K, s, al, d, a.budget_per_block * K, m, a.seed + 1000 * K + ci))
                    r = summarise(parts, K)
                    rows.append({"K": K, "alpha": al, "delay": d, "strength": s, "paths": a.paths,
                                 "budget": a.budget_per_block * K, "policies": r})
                    print(f"K={K} alpha={al} d={d} strength={s} ({time.time()-t0:.0f}s)")
                    for k, v in r.items():
                        print(f"  {k:16s} P(any false)={v['p_any_false']:.4f}+-{v['p_any_false_ci95']:.4f} "
                              f"switches={v['mean_switches']:.2f} legit={v['mean_legit_switches']:.2f} "
                              f"allK={v['p_all_K_legit']:.3f} nFalse={v['n_any_false']} labels={v['mean_labels']:.0f} cost={v['mean_cost']:.1f}")
    if a.out:
        a.out.parent.mkdir(parents=True, exist_ok=True)
        a.out.write_text(json.dumps({"rho": RHO, "null_len": NULL_LEN, "alt_len": ALT_LEN, "rows": rows}, indent=1) + "\n")


if __name__ == "__main__":
    main()
