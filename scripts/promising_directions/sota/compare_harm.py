"""C6b analysis (swapped roles), as pre-registered in docs/promising_directions/sota/C6B_PREREGISTRATION.md.

Harm(policy) = cost(policy) - cost(never switch), per episode. P7s-minus-comparator harm equals the net-cost
difference, so the primary comparisons reuse compare_net_cost. Adds per-policy harm, share of episodes worse than
never switching by more than 1 unit, and mean switches.
Usage: python scripts/promising_directions/sota/compare_harm.py RUNS.jsonl --out RESULTS.json
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import compare_net_cost as cn  # noqa: E402

CONTROL = "CONTROL_never_switch"


def harm_summary(rows, pol, rng):
    d: dict[str, list[float]] = {}
    for r in rows:
        d.setdefault(r["dataset"], []).append(r["cost"][pol] - r["cost"][CONTROL])
    diffs = {k: np.array(v) for k, v in d.items()}
    s = cn.summarise(diffs, rng)
    allv = np.concatenate(list(diffs.values()))
    return {"harm": s["aggregate"], "lo": s["lo"], "hi": s["hi"], "share_episodes_worse_by_gt1": float((allv > 1.0).mean()),
            "mean_switches": float(np.mean([r["switches"][pol] for r in rows])),
            "mean_labels": float(np.mean([r["labels"][pol] for r in rows])),
            "datasets_with_harm_ci_above_zero": s["n_loss_datasets"]}


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("runs", type=Path)
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args(argv)
    rows = cn.load(a.runs)
    assert all(r.get("swapped_roles") for r in rows), "not a swapped-role run"
    rng = np.random.default_rng(20261215)
    res = cn.analyse(rows)
    res["harm"] = {p: harm_summary(rows, p, rng) for p in rows[0]["cost"] if p != CONTROL}
    a.out.write_text(json.dumps(res, indent=1) + "\n")
    print("wrote", a.out)


if __name__ == "__main__":
    main()
