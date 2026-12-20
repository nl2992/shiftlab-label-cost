"""Analysis of the end-to-end secondary run (reversal_e2e.py). Same inclusion rule as reversal_analysis (>= 20 eligible seeds).

Usage: python scripts/promising_directions/reversal_e2e_analysis.py runs/e2e_confirm.jsonl --out REVERSAL_E2E_confirm.json
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np

MIN_ELIGIBLE = 20
N_BOOT = 1000
KEYS = ("J", "detected", "promoted", "promoted_before_onset", "labels", "switches", "loss", "excess_harm", "exhausted")


def analyse(rows):
    rng = np.random.default_rng(20261214)
    streams = sorted({r["stream"] for r in rows})
    rhos = sorted({k for r in rows for k in r["cells"]}, key=float)
    phis = sorted(rows[0]["cells"][rhos[0]]["phi"], key=float)
    arms = sorted(rows[0]["cells"][rhos[0]]["control"])
    out = {"meta": {"streams": streams, "rhos": rhos, "phis": phis, "arms": arms, "min_eligible": MIN_ELIGIBLE}, "cells": {}, "vs_P3b": {}}
    for s in streams:
        out["cells"][s], out["vs_P3b"][s] = {}, {}
        for rho in rhos:
            use = [r for r in rows if r["stream"] == s and r["cells"][rho]["exclusions"]["n_eligible"] >= MIN_ELIGIBLE]
            out["cells"][s][rho], out["vs_P3b"][s][rho] = {"n_episodes": len(use)}, {}
            if not use:
                continue
            for phi in ["control"] + phis:
                get = (lambda r, a, k: r["cells"][rho]["control"][a][k]) if phi == "control" else (lambda r, a, k, phi=phi: r["cells"][rho]["phi"][phi]["arms"][a][k])
                out["cells"][s][rho][phi] = {a: {k: float(np.mean([get(r, a, k) for r in use if get(r, a, k) is not None])) for k in KEYS if (k in use[0]["cells"][rho]["control"][a] or phi != "control") and get(use[0], a, k) is not None} for a in arms}
                diff = {}
                for a in arms:
                    if a == "P3b":
                        continue
                    d = np.array([get(r, a, "J") - get(r, "P3b", "J") for r in use])
                    idx = rng.integers(0, len(d), size=(N_BOOT, len(d))) if len(d) > 1 else None
                    ci = [float(np.percentile(d[idx].mean(1), 2.5)), float(np.percentile(d[idx].mean(1), 97.5))] if idx is not None else [None, None]
                    diff[a] = {"dJ_vs_P3b": float(d.mean()), "ci": ci}
                out["vs_P3b"][s][rho][phi] = diff
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("runs", type=Path)
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args(argv)
    rows = [json.loads(ln) for ln in a.runs.read_text().splitlines() if ln.strip()]
    a.out.write_text(json.dumps(analyse(rows), indent=1) + "\n")
    print("wrote", a.out)


if __name__ == "__main__":
    main()
