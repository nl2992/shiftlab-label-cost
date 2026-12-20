"""Common evaluator for the published-baseline comparison (C1).

Everything shared by the comparison runs lives here so that C3 (gated deployment), C4 (Sawade), C5 and C6 use
one definition of: stream replay, pairing, the net-cost objective, source-family clustering and the interval.

Net cost = prediction_loss + label_price * requested_labels + switch_cost * deployment_switches
(the simulator computes it; this module never recomputes it differently).

Pairing: every policy sees the same stream for an (episode, seed) and a policy-private RNG from `policy_rng`.
Clustering: datasets belong to source families (`FAMILY`); the interval for the aggregate resamples families,
then datasets within a family, then episodes, so a family with 10 near-duplicate streams counts as one cluster.
"""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np

SOTA = Path(__file__).resolve().parent
sys.path.insert(0, str(SOTA))
sys.path.insert(0, str(SOTA.parent))
sys.path.insert(0, str(SOTA / "competitors"))

import run_vs_sota as rv  # noqa: E402  (the existing replay runner; reused, not forked)

build_stream = rv.build_stream
build_suite = rv.build_suite
load_losses = rv.load_losses
run_dataset = rv.run_dataset
SEED_BASE = rv.SEED_BASE

PRIMARY_CFG = {"T": 2000, "budget": 200, "cq": 0.05, "cs": 5.0, "alpha": 0.05, "p_min": 0.05, "n_seeds": 100, "eps": 0.0}


def family_of(name: str) -> str:
    """Source family of a retained dataset (assumption recorded for F4 to confirm against the sibling repos)."""
    if name.startswith("elec_"):
        return "electricity"
    if name.startswith("air_"):
        return "air_quality"
    return name  # rialto, metro, spam, bike_hour, openml_ldpa are each their own source


def paired_difference(cost_a: dict, cost_b: dict, key_a: str, key_b: str) -> np.ndarray:
    """Per-episode mean over seeds of cost[key_a] - cost[key_b] (negative = a cheaper). Shapes must match."""
    a, b = cost_a[key_a], cost_b[key_b]
    if a.shape != b.shape:
        raise ValueError(f"unpaired shapes {a.shape} vs {b.shape}")
    return (a - b).mean(axis=1)


def cluster_bootstrap(diffs_by_dataset: dict, rng, n_boot: int = 4000):
    """Aggregate mean difference with a three-level resampling interval (family -> dataset -> episode).

    `diffs_by_dataset` maps dataset name to a per-episode difference array. The point estimate weights every
    dataset equally. Returns (mean, lo, hi, n_datasets, n_families). With fewer than 2 families the interval is NaN
    because a single cluster cannot support one.
    """
    fam: dict[str, list[str]] = {}
    for n in diffs_by_dataset:
        fam.setdefault(family_of(n), []).append(n)
    mean = float(np.mean([np.mean(v) for v in diffs_by_dataset.values()]))
    if len(fam) < 2:
        return mean, float("nan"), float("nan"), len(diffs_by_dataset), len(fam)
    fams = list(fam)
    out = np.empty(n_boot)
    for i in range(n_boot):
        vals = []
        for f in rng.choice(len(fams), len(fams)):
            members = fam[fams[f]]
            for d in rng.choice(len(members), len(members)):
                e = diffs_by_dataset[members[d]]
                vals.append(rng.choice(e, len(e)).mean())
        out[i] = np.mean(vals)
    return mean, float(np.percentile(out, 2.5)), float(np.percentile(out, 97.5)), len(diffs_by_dataset), len(fam)


def holm(pvalues: dict) -> dict:
    """Holm-Bonferroni adjusted p-values for the secondary comparisons."""
    items = sorted(pvalues.items(), key=lambda kv: kv[1])
    m, adj, run = len(items), {}, 0.0
    for i, (k, p) in enumerate(items):
        run = max(run, min(1.0, (m - i) * p))
        adj[k] = run
    return adj
