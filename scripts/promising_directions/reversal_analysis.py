"""B5/B6 analysis of reversal-harness output (protocol: docs/promising_directions/reversal/REVERSAL_PROTOCOL.md).

Usage: python scripts/promising_directions/reversal_analysis.py runs/dev.jsonl --out REVERSAL_RESULTS_dev.json
"""

from __future__ import annotations

import argparse
import json
from collections import defaultdict
from pathlib import Path

import numpy as np

MIN_ELIGIBLE = 20  # Amendment 2
N_BOOT = 1000
BOOT_SEED = 20261214
METRICS = ("detected", "delay", "excess_harm", "labels", "labels_post_promotion", "switches", "rollbacks",
           "loss", "C_labels", "C_switches", "J", "exhausted", "pre_onset_rollback",
           "det_within_25", "det_within_50", "det_within_100", "det_within_200", "det_within_400", "det_within_800")
CS = 5.0


def load(path):
    return [json.loads(ln) for ln in Path(path).read_text().splitlines() if ln.strip()]


def usable(row, rho):
    return row["cells"][rho]["exclusions"]["n_eligible"] >= MIN_ELIGIBLE


def pi_star(v_rev, v_norev):
    if v_norev >= 0:
        return 0.0
    if v_rev <= 0 or v_rev <= v_norev:
        return None  # never pays
    return float(-v_norev / (v_rev - v_norev))


def ep_values(rows, rho, phi, arm, cq=0.05):
    """Per-episode paired value of ``arm`` against stop, in reversal and control, plus raw cells."""
    out = []
    for r in rows:
        if not usable(r, rho):
            continue
        c = r["cells"][rho]
        a, s = c["phi"][phi]["arms"][arm], c["phi"][phi]["arms"]["stop"]
        ac, sc = c["control"][arm], c["control"]["stop"]
        j = lambda m: m["loss"] + cq * m["labels"] + CS * m["switches"]  # noqa: E731  (re-price labels)
        out.append({"V_rev": j(s) - j(a), "V_norev": j(sc) - j(ac), "ep": r["episode"]})
    return out


def boot_ci(vals, rng, fn=np.mean):
    vals = np.asarray(vals, dtype=float)
    if len(vals) < 2:
        return [None, None]
    idx = rng.integers(0, len(vals), size=(N_BOOT, len(vals)))
    b = np.array([fn(vals[i]) for i in idx])
    return [float(np.percentile(b, 2.5)), float(np.percentile(b, 97.5))]


def value_block(vals, rng, cq):
    if not vals:
        return None
    vr = np.array([v["V_rev"] for v in vals])
    vn = np.array([v["V_norev"] for v in vals])
    ps = pi_star(vr.mean(), vn.mean())
    idx = rng.integers(0, len(vals), size=(N_BOOT, len(vals)))
    bs = [pi_star(vr[i].mean(), vn[i].mean()) for i in idx]
    return {
        "cq": cq, "n_episodes": len(vals),
        "V_rev": float(vr.mean()), "V_rev_ci": boot_ci(vr, rng),
        "V_norev": float(vn.mean()), "V_norev_ci": boot_ci(vn, rng),
        "pi_star": ps,
        "pi_star_boot_share_zero": float(np.mean([b == 0.0 for b in bs])),
        "pi_star_boot_share_never": float(np.mean([b is None for b in bs])),
        "pi_star_boot_median_finite": (float(np.median([b for b in bs if b not in (None, 0.0)])) if any(b not in (None, 0.0) for b in bs) else None),
    }


def analyse(rows, cq_axis=(0.0125, 0.025, 0.05, 0.1, 0.2)):
    rng = np.random.default_rng(BOOT_SEED)
    streams = sorted({r["stream"] for r in rows})
    by = {s: [r for r in rows if r["stream"] == s] for s in streams}
    rhos = sorted({k for r in rows for k in r["cells"]}, key=float)
    phis = sorted({k for r in rows for k in r["cells"][next(iter(r["cells"]))]["phi"]}, key=float)
    arms = sorted(rows[0]["cells"][rhos[0]]["phi"][phis[0]]["arms"])
    res = {"meta": {"min_eligible": MIN_ELIGIBLE, "n_boot": N_BOOT, "streams": streams, "rhos": rhos, "phis": phis,
                    "arms": arms, "episodes": {s: len(by[s]) for s in streams},
                    "note": "semi-synthetic controlled reversals built from real paired losses"},
           "cells": {}, "value": {}, "contrasts": {}, "coverage": {}}
    for s in streams:
        res["cells"][s], res["value"][s], res["coverage"][s] = {}, {}, {}
        for rho in rhos:
            use = [r for r in by[s] if usable(r, rho)]
            res["coverage"][s][rho] = {"episodes_used": len(use), "episodes_total": len(by[s]),
                                       "eligible_seeds_mean": float(np.mean([r["cells"][rho]["exclusions"]["n_eligible"] for r in by[s]]))}
            res["cells"][s][rho], res["value"][s][rho] = {}, {}
            for phi in phis:
                res["cells"][s][rho][phi], res["value"][s][rho][phi] = {}, {}
                for arm in arms:
                    if not use:
                        continue
                    m = {k: float(np.mean([r["cells"][rho]["phi"][phi]["arms"][arm][k] for r in use])) for k in METRICS}
                    m["control_J"] = float(np.mean([r["cells"][rho]["control"][arm]["J"] for r in use]))
                    m["control_labels"] = float(np.mean([r["cells"][rho]["control"][arm]["labels"] for r in use]))
                    m["control_pre_rollback"] = float(np.mean([r["cells"][rho]["control"][arm]["rollbacks"] for r in use]))
                    res["cells"][s][rho][phi][arm] = m
                    if arm != "stop":
                        res["value"][s][rho][phi][arm] = {
                            str(cq): value_block(ep_values(by[s], rho, phi, arm, cq), rng, cq) for cq in cq_axis}
    # primary contrasts (pre-specified): moderate phi 0.8, rho 0.5
    rho, phi = "0.5", "0.8"
    pairs = [("P7s", "P3b"), ("P7s", "fixed_0.05"), ("P3b", "fixed_0.05")]
    for a, b in pairs:
        res["contrasts"][f"detected: {a} - {b}"] = {}
        for s in streams:
            use = [r for r in by[s] if rho in r["cells"] and usable(r, rho)]
            d = [r["cells"][rho]["phi"][phi]["arms"][a]["detected"] - r["cells"][rho]["phi"][phi]["arms"][b]["detected"] for r in use]
            res["contrasts"][f"detected: {a} - {b}"][s] = ({"mean": float(np.mean(d)), "ci": boot_ci(d, rng), "n_episodes": len(d)} if d else None)
        vals = [v["mean"] for v in res["contrasts"][f"detected: {a} - {b}"].values() if v]
        res["contrasts"][f"detected: {a} - {b}"]["_pooled_equal_stream_weight"] = (
            {"mean": float(np.mean(vals)), "min_stream": float(min(vals)), "max_stream": float(max(vals)), "n_streams": len(vals)} if vals else None)
    return res


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("runs", type=Path)
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args(argv)
    res = analyse(load(a.runs))
    a.out.write_text(json.dumps(res, indent=1) + "\n")
    print(json.dumps(res["contrasts"], indent=1)[:3000])


if __name__ == "__main__":
    main()
