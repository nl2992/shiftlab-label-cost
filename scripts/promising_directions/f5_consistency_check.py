"""F5: independent re-derivation of the paper's aggregate numbers from the raw per-episode records.

Does not import make_all_streams.py. Reads results/b3_plus/all_streams/results.json and compares with
paper/b3_plus/tables/numbers_all.tex. Also reports quantities the paper's macros do not show: how many per-stream
intervals exclude zero, and the pooled-episode versions of the stream-weighted means.
Usage: python scripts/promising_directions/f5_consistency_check.py [--out OUT.json]
"""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
RESULTS = ROOT / "docs/promising_directions/results/b3_plus/all_streams/results.json"
NUMBERS = ROOT / "paper/b3_plus/tables/numbers_all.tex"
TOL = 1e-9


def derive(results):
    rows = []
    for name, r in results.items():
        eps = r["episodes"]
        m = lambda v, f="mean_cost": float(np.mean([e[v][f] for e in eps]))
        d = np.array([e["P7s"]["mean_cost"] - e["P3b"]["mean_cost"] for e in eps])
        row = {"name": name, "K": len(eps), "P0": m("P0"), "P3b": m("P3b"), "P6": m("P6"), "P7s": m("P7s"),
               "P3b_lab": m("P3b", "mean_labels"), "P7s_lab": m("P7s", "mean_labels"), "d_ep": d,
               "same": sum(bool(e["same_deployment"]) for e in eps), "prom": float(np.mean([e["P3b"]["promotion_rate"] for e in eps]))}
        row["diff"] = row["P7s"] - row["P3b"]
        row["saving"] = 1 - row["P7s_lab"] / row["P3b_lab"]
        row["cost_saving"] = -100 * row["diff"] / row["P3b"]
        if row["K"] >= 5:
            rng = np.random.default_rng(0)
            b = d[rng.integers(0, len(d), (20000, len(d)))].mean(1)
            row["ci"] = [float(np.percentile(b, 2.5)), float(np.percentile(b, 97.5))]
        else:
            row["ci"] = None
        rows.append(row)
    return rows


def macros(rows):
    d = np.array([r["diff"] for r in rows])
    K = np.array([r["K"] for r in rows])
    prom = [r for r in rows if r["prom"] > 0.5]
    out = {
        "NStreams": len(rows), "NEpisodes": int(K.sum()),
        "NCheaper": int((d < -TOL).sum()), "NEqual": int((abs(d) <= TOL).sum()), "NDearer": int((d > TOL).sum()),
        "MaxDearer": round(float(d.max()), 2),
        "MeanSaving": round(100 * float(np.mean([r["saving"] for r in rows]))),
        "MedSaving": round(100 * float(np.median([r["saving"] for r in rows]))),
        "MaxSaving": round(100 * max(r["saving"] for r in rows)),
        "NPromoted": len(prom), "NOther": len(rows) - len(prom),
        "NSameEpisodes": sum(r["same"] for r in rows), "NSameStreams": sum(r["same"] == r["K"] for r in rows),
        "MedCostChange": round(float(np.median([r["cost_saving"] for r in rows])), 2),
        "MeanCostChange": round(float(np.mean([r["cost_saving"] for r in rows])), 2),
        "NSixCheaper": sum(r["P6"] < r["P7s"] - TOL for r in rows),
        "NBeatNever": sum(r["P7s"] < r["P0"] - TOL for r in rows),
        "NIncBeatNever": sum(r["P3b"] < r["P0"] - TOL for r in rows),
        "NLowPower": int((K < 5).sum()),
    }
    return out


def paper_macros():
    return {m.group(1): m.group(2) for m in re.finditer(r"\\newcommand\{\\(\w+)\}\{([^}]*)\}", NUMBERS.read_text())}


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path)
    a = ap.parse_args(argv)
    rows = derive(json.load(open(RESULTS)))
    mine, paper = macros(rows), paper_macros()
    mism = {k: (mine[k], paper.get(k)) for k in mine if k in paper and float(paper[k]) != float(mine[k])}
    with_ci = [r for r in rows if r["ci"]]
    extra = {
        "streams_with_interval": len(with_ci),
        "intervals_excluding_zero_cheaper": sum(r["ci"][1] < 0 for r in with_ci),
        "intervals_excluding_zero_dearer": sum(r["ci"][0] > 0 for r in with_ci),
        "intervals_including_zero": sum(r["ci"][0] <= 0 <= r["ci"][1] for r in with_ci),
        "episode_pooled_label_saving_pct": round(100 * (1 - sum(r["K"] * r["P7s_lab"] for r in rows) / sum(r["K"] * r["P3b_lab"] for r in rows)), 1),
        "episode_pooled_cost_saving_pct": round(100 * (1 - sum(r["K"] * r["P7s"] for r in rows) / sum(r["K"] * r["P3b"] for r in rows)), 2),
        "stream_mean_cost_saving_pct": mine["MeanCostChange"],
        "NBeatNever_among_powered_K_ge_5": sum(r["P7s"] < r["P0"] - TOL for r in rows if r["K"] >= 5),
    }
    res = {"rederived": mine, "paper_macros_compared": sorted(k for k in mine if k in paper), "mismatches": mism, "extra": extra}
    print(json.dumps(res, indent=1))
    if a.out:
        a.out.write_text(json.dumps(res, indent=1) + "\n")
    return res


if __name__ == "__main__":
    main()
