"""Round-5 diagnostics on the 20 configured real streams, primary configuration unless noted.

Variants, all on the same episodes and query seeds as ``b3_plus_all_streams.py``:

  P3b, P7s          reference runs (must reproduce all_streams/results.json)
  P7s_settled       SETTLED state only (HOPELESS gate off)
  P7s_hopeless      HOPELESS state only (SETTLED multiplier 1)
  P7s_stop          SETTLED with no floor: stop buying labels after promotion while ahead
  P3b_matchB        P3b with each episode's budget set to P7s's mean label count there
  pmin=0.02, 0.10   P3b and P7s with a different query floor
  P4ref_full        cost-aware promotion with the full remaining horizon (spam, rialto)

    python scripts/promising_directions/b3_plus_round5.py --workers 7
"""

from __future__ import annotations

import argparse
import dataclasses
import json
import sys
from multiprocessing import Pool
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

import b3_plus_baselines as base
from b3_plus_experiments import ROOT, _plus_params, b1, episode_u, summarise_variant
from b3_plus_policy import run_plus_policies
from real_datasets import DATASETS, require_scope, validate_losses

SRC = ROOT / "docs/promising_directions/results/b3_plus/all_streams"
OUT = ROOT / "docs/promising_directions/results/b3_plus/round5"
N_SEEDS, BUDGET, CS, CQ = 100, 200, 5.0, 0.05


def plus(label="P7s", **kw):
    """P7s parameters with overrides; ``label`` names the result, the policy variant stays P7s."""
    return label, dataclasses.replace(_plus_params("P7s"), **kw)


def summ(d):
    s = summarise_variant(d, CQ, CS)
    s.pop("cost_seeds")
    for k in ("ev_settled", "ev_hopeless"):
        if k in d:
            s["mean_" + k] = float(np.mean(d[k]))
    return s


def run_plus(a0, a1, u, p, plist, budget=BUDGET, cs=CS):
    """plist: [(label, PlusParams)]. run_plus_policies keys duplicates as P7s, P7s#1, ..."""
    res = run_plus_policies(a0, a1, u, budget, cs, CQ, p, [pl for _, pl in plist])
    return {label: d for (label, _), d in zip(plist, res.values(), strict=True)}


def run_stream(item):
    name, meta = item
    z = np.load(SRC / "losses" / f"{name}.npz")
    episodes = []
    for ep, (l0, l1) in enumerate(zip(z["l0"], z["l1"])):
        u = episode_u(ep, N_SEEDS, len(l0))
        a0 = np.repeat(np.asarray(l0, dtype=np.int8)[:, None], N_SEEDS, axis=1)
        a1 = np.repeat(np.asarray(l1, dtype=np.int8)[:, None], N_SEEDS, axis=1)
        p = b1.Params(T=2000, delay=meta["delay"], cq=CQ)
        row = {}
        row.update(base.run_baselines(l0, l1, u, BUDGET, CS, CQ, p, ["P3b"]))
        row.update(
            run_plus(
                a0,
                a1,
                u,
                p,
                [
                    plus("P7s"),
                    plus("P7s_settled", use_hopeless=False),
                    plus("P7s_hopeless", settled_floor=1.0),
                    plus("P7s_stop", settled_stop=True),
                ],
            )
        )
        b_match = int(round(float(np.mean(row["P7s"]["queries"]))))
        row["P3b_matchB"] = base.run_baselines(l0, l1, u, b_match, CS, CQ, p, ["P3b"])["P3b"]
        for pm in (0.02, 0.10):
            pp = b1.Params(T=2000, delay=meta["delay"], cq=CQ, pmin=pm)
            row[f"P3b_pmin{pm}"] = base.run_baselines(l0, l1, u, BUDGET, CS, CQ, pp, ["P3b"])["P3b"]
            row[f"P7s_pmin{pm}"] = run_plus(a0, a1, u, pp, [plus()])["P7s"]
        if name in ("spam", "rialto"):
            pf = b1.Params(T=2000, delay=meta["delay"], cq=CQ, hazard_mean=2000.0)
            row["P4ref_full"] = run_plus(a0, a1, u, pf, [("P4ref", _plus_params("P4ref"))])["P4ref"]
        out = {k: summ(v) for k, v in row.items()}
        out["B_match"] = b_match
        episodes.append(out)
    return name, {"delay": meta["delay"], "K": len(episodes), "episodes": episodes}


def main(argv=None) -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--workers", type=int, default=7)
    ap.add_argument("--only", nargs="*")
    a = ap.parse_args(argv)
    manifest = json.loads((SRC / "manifest.json").read_text())
    require_scope(manifest)
    if manifest != DATASETS:
        raise ValueError("manifest differs from authoritative dataset configuration")
    validate_losses()
    items = sorted(manifest.items())
    if a.only:
        items = [it for it in items if it[0] in a.only]
    with Pool(a.workers) as pool:
        results = dict(pool.map(run_stream, items, chunksize=1))
    OUT.mkdir(parents=True, exist_ok=True)
    tag = "results" if not a.only else "results_" + "_".join(a.only)
    (OUT / f"{tag}.json").write_text(json.dumps(results) + "\n")
    print(f"ran {len(results)} streams, {sum(r['K'] for r in results.values())} episodes")


if __name__ == "__main__":
    main()
