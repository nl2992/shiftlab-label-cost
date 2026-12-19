"""N5 analysis: per cell and arm means, paired differences vs a reference arm (normal-approx 95% CI over paired worlds),
detection probability, detection delay, excess loss, remaining budget at onset, and break-even reversal probability pi*
between a monitoring arm and stop-at-verdict (pi* = d0 / (d0 - d1) with d0 = cost difference in the stable world and
d1 = cost difference in the reversal world; defined only when d0 > 0 > d1). Usage:
  n5_analysis.py RUNS.jsonl --ref P7s_stop --out RESULTS.json
"""
from __future__ import annotations

import argparse, json
from collections import defaultdict
from pathlib import Path

import numpy as np


def ci(x):
    x = np.asarray(x, float)
    m = float(x.mean()); se = float(x.std(ddof=1) / np.sqrt(len(x))) if len(x) > 1 else float("nan")
    return m, m - 1.96 * se, m + 1.96 * se


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("runs", type=Path); ap.add_argument("--ref", default="P7s_stop"); ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()
    rows = [json.loads(l) for l in a.runs.read_text().splitlines() if l.strip()]
    by = defaultdict(dict)
    for r in rows:
        by[(r["cell"], r["arm"])][r["seed"]] = r
    out = {"ref": a.ref, "cells": {}}
    for cell in sorted({k[0] for k in by}):
        arms = sorted(arm for (c, arm) in by if c == cell)
        ref = by.get((cell, a.ref), {})
        res = {}
        for arm in arms:
            d = by[(cell, arm)]
            seeds = sorted(set(d) & set(ref)) if ref else sorted(d)
            g = lambda k, f=lambda x: x: [f(d[s][k]) for s in sorted(d) if d[s][k] is not None]
            e = {"n": len(d), "cost": float(np.mean(g("cost"))), "labels": float(np.mean(g("labels"))),
                 "promoted": float(np.mean(g("promoted", float))), "switches": float(np.mean(g("switches"))),
                 "unnecessary_rollbacks": float(np.mean(g("unnecessary_rollbacks")))}
            if any(d[s]["has_reversal"] for s in d):
                e.update({"detected": float(np.mean(g("detected", float))), "detect_delay": float(np.mean(g("detect_delay"))),
                          "excess_loss": float(np.mean(g("excess_loss_after_onset"))), "remaining_at_onset": float(np.mean(g("remaining_at_onset"))),
                          "exhausted_before_onset": float(np.mean(g("exhausted_before_onset", float)))})
            if ref and arm != a.ref and seeds:
                diff = [d[s]["cost"] - ref[s]["cost"] for s in seeds]
                e["cost_minus_ref"] = dict(zip(("mean", "lo", "hi"), ci(diff)))
            res[arm] = e
        out["cells"][cell] = res
    if all(c in out["cells"] for c in ("center", "regime=stable")):
        out["pi_star"] = {}
        for arm in out["cells"]["center"]:
            if arm == a.ref:
                continue
            d1 = out["cells"]["center"][arm]["cost"] - out["cells"]["center"][a.ref]["cost"]
            d0 = out["cells"]["regime=stable"][arm]["cost"] - out["cells"]["regime=stable"][a.ref]["cost"]
            out["pi_star"][arm] = d0 / (d0 - d1) if d0 > 0 > d1 else None
    a.out.write_text(json.dumps(out, indent=1))
    for cell, res in out["cells"].items():
        print(cell)
        for arm, e in res.items():
            print(f"  {arm:16s} cost {e['cost']:7.2f} labels {e['labels']:6.1f} prom {e['promoted']:.2f}" + (f" det {e['detected']:.2f} delay {e['detect_delay']:.0f}" if "detected" in e else ""))
    if "pi_star" in out:
        print("pi*", out["pi_star"])


if __name__ == "__main__":
    main()
