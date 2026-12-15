"""C6/C3 analysis, as pre-registered in docs/promising_directions/sota/C6_PREREGISTRATION.md.

Usage: python scripts/promising_directions/sota/compare_net_cost.py RUNS.jsonl --out RESULTS.json
Statistic per comparator: per-dataset mean over episodes of cost(P7s) - cost(comparator) (negative = P7s cheaper),
aggregated with equal dataset weight; interval = family -> dataset -> episode bootstrap (4000, seed fixed).
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common_evaluator import family_of, holm  # noqa: E402

OURS = "P7s_settled"
PRIMARY = ("gated_deployment", "discern_literal")
N_BOOT = 4000


def load(path):
    return [json.loads(ln) for ln in Path(path).read_text().splitlines() if ln.strip()]


def per_dataset_diffs(rows, comp, split=None):
    d: dict[str, list[float]] = {}
    for r in rows:
        if split and r["split"] != split:
            continue
        d.setdefault(r["dataset"], []).append(r["cost"][OURS] - r["cost"][comp])
    return {k: np.array(v) for k, v in d.items()}


def boot(diffs, rng):
    fam: dict[str, list[str]] = {}
    for n in diffs:
        fam.setdefault(family_of(n), []).append(n)
    fams = list(fam)
    out = np.empty(N_BOOT)
    for i in range(N_BOOT):
        vals = []
        for f in rng.integers(0, len(fams), len(fams)):
            members = fam[fams[f]]
            for m in rng.integers(0, len(members), len(members)):
                e = diffs[members[m]]
                vals.append(e[rng.integers(0, len(e), len(e))].mean())
        out[i] = np.mean(vals)
    return out


def summarise(diffs, rng):
    point = float(np.mean([v.mean() for v in diffs.values()]))
    b = boot(diffs, rng)
    p = float(min(1.0, 2 * min((b >= 0).mean(), (b <= 0).mean())))
    ds = {}
    for n, v in diffs.items():
        if len(v) > 1:
            idx = rng.integers(0, len(v), (N_BOOT, len(v)))
            m = v[idx].mean(1)
            lo, hi = float(np.percentile(m, 2.5)), float(np.percentile(m, 97.5))
        else:
            lo = hi = float("nan")
        ds[n] = {"mean": float(v.mean()), "lo": lo, "hi": hi, "episodes": len(v), "cheaper": int((v < 0).sum()),
                 "family": family_of(n), "win": bool(hi < 0)}
    wins = [n for n, x in ds.items() if x["win"]]
    return {"aggregate": point, "lo": float(np.percentile(b, 2.5)), "hi": float(np.percentile(b, 97.5)), "p_boot": p,
            "datasets": len(diffs), "families": len({family_of(n) for n in diffs}), "per_dataset": ds,
            "n_win_datasets": len(wins), "n_win_families": len({family_of(n) for n in wins}),
            "n_loss_datasets": sum(1 for x in ds.values() if x["lo"] > 0)}


def analyse(rows):
    rng = np.random.default_rng(20261215)
    comps = sorted(k for k in rows[0]["cost"] if k not in (OURS,))
    out = {"meta": {"episodes": len(rows), "datasets": len({r["dataset"] for r in rows}), "comparators": comps,
                    "primary": list(PRIMARY), "n_seeds": rows[0]["n_seeds"]}, "all": {}, "dev": {}, "confirm": {}}
    for tag, split in (("all", None), ("dev", "dev"), ("confirm", "confirm")):
        for c in comps:
            out[tag][c] = summarise(per_dataset_diffs(rows, c, split), rng)
    sec = [c for c in comps if c not in PRIMARY and not c.startswith("CONTROL")]
    adj = holm({c: out["all"][c]["p_boot"] for c in sec})
    for c in sec:
        out["all"][c]["p_holm"] = adj[c]
    strongest = min(PRIMARY, key=lambda c: np.mean([r["cost"][c] for r in rows]))
    s = out["all"][strongest]
    out["gate"] = {"strongest_primary": strongest, "aggregate_ci_below_zero": bool(s["hi"] < 0),
                   "datasets_won": s["n_win_datasets"], "families_won": s["n_win_families"],
                   "met_pre_fresh_data": bool(s["hi"] < 0 and s["n_win_datasets"] >= 5 and s["n_win_families"] >= 3),
                   "note": "fresh-data confirmation (Workstream D) is additionally required"}
    out["mean_cost"] = {k: float(np.mean([r["cost"][k] for r in rows])) for k in rows[0]["cost"]}
    out["mean_labels"] = {k: float(np.mean([r["labels"][k] for r in rows])) for k in rows[0]["cost"]}
    out["mean_switches"] = {k: float(np.mean([r["switches"][k] for r in rows])) for k in rows[0]["cost"]}
    out["validation_problems"] = [m for r in rows for m in r["problems"]]
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("runs", type=Path)
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args(argv)
    res = analyse(load(a.runs))
    a.out.write_text(json.dumps(res, indent=1) + "\n")
    print("wrote", a.out)


if __name__ == "__main__":
    main()
