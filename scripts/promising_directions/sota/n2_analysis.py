"""N2 analysis per sota/N2_PREREGISTRATION.md. Joins runs/n2.jsonl (or n2_swap.jsonl) to the frozen C6 (or C6b) rows.

Usage: python scripts/promising_directions/sota/n2_analysis.py runs/n2.jsonl runs/c6.jsonl --out N2_RESULTS.json
Statistic: per-dataset mean over episodes of cost(arm) - cost(reference), equal dataset weight, family-clustered bootstrap
(common_evaluator.cluster_bootstrap, seed fixed). Negative = arm cheaper. Splits reported separately; confirm is descriptive.
"""
from __future__ import annotations

import argparse, json, sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common_evaluator import cluster_bootstrap  # noqa: E402

ARMS = ["P7s_stop", "P7s_fix01", "P7s_fix05", "P7s_fix10"]
REFS = {"native_P7s": ("n2", "P7s_native"), "discern_literal": ("c6", "discern_literal"), "gated_deployment": ("c6", "gated_deployment"), "ungated_P3b_like_native": ("n2", "P7s_native")}
REFS.pop("ungated_P3b_like_native")


def load(p):
    return [json.loads(l) for l in Path(p).read_text().splitlines() if l.strip()]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("n2"); ap.add_argument("c6"); ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()
    n2 = {(r["dataset"], r["episode"]): r for r in load(a.n2)}
    c6 = {(r["dataset"], r["episode"]): r for r in load(a.c6)}
    keys = sorted(set(n2) & set(c6))
    # reproduction check of the native arm against frozen C6
    repro = max(abs(n2[k]["cost"]["P7s_native"] - c6[k]["cost"]["P7s_settled"]) for k in keys)
    res = {"n_episodes": len(keys), "native_vs_c6_max_abs_diff": repro, "results": {}, "means": {}}
    for split in (None, "dev", "confirm"):
        ks = [k for k in keys if split is None or n2[k]["split"] == split]
        sk = split or "all"
        res["means"][sk] = {arm: {m: float(np.mean([n2[k][m][arm] for k in ks])) for m in ("cost", "labels", "switches", "loss")} for arm in ["P7s_native"] + ARMS}
        res["means"][sk]["discern_literal"] = {m: float(np.mean([c6[k][m]["discern_literal"] for k in ks])) for m in ("cost", "labels", "switches", "loss")}
        res["results"][sk] = {}
        for arm in ARMS:
            for ref, (src, rk) in REFS.items():
                d: dict[str, list[float]] = {}
                for k in ks:
                    other = n2[k]["cost"][rk] if src == "n2" else c6[k]["cost"][rk]
                    d.setdefault(k[0], []).append(n2[k]["cost"][arm] - other)
                diffs = {n: np.array(v) for n, v in d.items()}
                m, lo, hi, nd, nf = cluster_bootstrap(diffs, np.random.default_rng(12345))
                wins = int(sum(np.mean(v) < 0 for v in diffs.values()))
                res["results"][sk][f"{arm}-{ref}"] = {"mean": m, "lo": lo, "hi": hi, "n_datasets": nd, "n_families": nf, "datasets_arm_cheaper": wins}
    a.out.write_text(json.dumps(res, indent=1))
    print(json.dumps({"n": res["n_episodes"], "repro": repro}))
    for k, v in res["results"]["all"].items():
        print(k, round(v["mean"], 2), [round(v["lo"], 2), round(v["hi"], 2)], "wins", v["datasets_arm_cheaper"], "/", v["n_datasets"])


if __name__ == "__main__":
    main()
