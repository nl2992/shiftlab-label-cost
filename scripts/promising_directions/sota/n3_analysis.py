"""N3 analysis per sota/N3_PREREGISTRATION.md. Usage: n3_analysis.py runs/n3.jsonl runs/c6.jsonl runs/n2.jsonl --out RESULTS.json
Arm minus reference, negative = arm cheaper; dataset-equal-weight, family-clustered bootstrap (seed 12345)."""
from __future__ import annotations

import argparse, json, sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common_evaluator import cluster_bootstrap  # noqa: E402

ARMS = ["gp_q05", "gp_q10", "fr40_q05", "fr40_q10", "fr80_q05", "fr80_q10"]
REFS = {"native_P7s": ("c6", "P7s_settled"), "P7s_stop": ("n2", "P7s_stop"), "discern_literal": ("c6", "discern_literal"), "gated_deployment": ("c6", "gated_deployment")}


def load(p):
    return {(r["dataset"], r["episode"]): r for r in map(json.loads, Path(p).read_text().splitlines()) if r}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("n3"); ap.add_argument("c6"); ap.add_argument("n2"); ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()
    refs = dict(REFS)
    if a.n2 == "none":  # swap control: N2 swap may be incomplete, so drop the stop reference
        refs.pop("P7s_stop")
        src = {"c6": load(a.c6)}
        n3 = load(a.n3)
        keys = sorted(set(n3) & set(src["c6"]))
    else:
        n3, src = load(a.n3), {"c6": load(a.c6), "n2": load(a.n2)}
        keys = sorted(set(n3) & set(src["c6"]) & set(src["n2"]))
    res = {"n_episodes": len(keys), "means": {}, "results": {}}
    for split in ("all", "dev", "confirm"):
        ks = [k for k in keys if split == "all" or n3[k]["split"] == split]
        res["means"][split] = {arm: {m: float(np.mean([n3[k][m][arm] for k in ks])) for m in ("cost", "labels", "switches", "loss", "promoted", "rolled_back")} for arm in ARMS}
        res["results"][split] = {}
        for arm in ARMS:
            for ref, (s, rk) in refs.items():
                d: dict[str, list[float]] = {}
                for k in ks:
                    d.setdefault(k[0], []).append(n3[k]["cost"][arm] - src[s][k]["cost"][rk])
                diffs = {n: np.array(v) for n, v in d.items()}
                m, lo, hi, nd, nf = cluster_bootstrap(diffs, np.random.default_rng(12345))
                res["results"][split][f"{arm}-{ref}"] = {"mean": m, "lo": lo, "hi": hi, "arm_cheaper_datasets": int(sum(np.mean(v) < 0 for v in diffs.values())), "n_datasets": nd}
    a.out.write_text(json.dumps(res, indent=1))
    for arm in ARMS:
        mm = res["means"]["all"][arm]
        print(arm, {k: round(v, 2) for k, v in mm.items()})
        for ref in refs:
            r = res["results"]["all"][f"{arm}-{ref}"]
            print("   vs", ref, round(r["mean"], 2), [round(r["lo"], 2), round(r["hi"], 2)], r["arm_cheaper_datasets"], "/", r["n_datasets"])


if __name__ == "__main__":
    main()
