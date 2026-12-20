"""G3: run the pre-registered pace_horizon candidates on the DEV split (even episodes) only.

Net cost (normal roles) or harm control (--swap-roles). Parallel over datasets.
Usage: .venv/bin/python scripts/promising_directions/sota/g3_candidates.py --n-seeds 20 [--swap-roles] --out F.json
"""
from __future__ import annotations

import argparse
import json
import sys
from multiprocessing import Pool
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common_evaluator as ce  # noqa: E402
import b3_plus_policy_adapter as ad  # noqa: E402
from real_datasets import DELAYS, LOSSES, STREAMS  # noqa: E402
from b3_plus_policy import PlusParams  # noqa: E402

_ORIG = ad.p7s_plus_params
CANDS = {"native": None, "E1_H500": 500.0, "E2_H200": 200.0, "E3_H1": 1.0}


def params_for(h):
    base = _ORIG()
    d = {f: getattr(base, f) for f in base.__dataclass_fields__}
    d["pace_horizon"] = h
    return PlusParams(**d)


def run(args):
    name, n_seeds, swap = args
    cfg = ce.PRIMARY_CFG
    L, d = ce.load_losses(name, [LOSSES])
    delay = d if d is not None else DELAYS.get(name, 100)
    res = {k: {"cost": [], "labels": [], "switches": []} for k in [*CANDS, "discern_literal", "never"]}
    for ep in range(0, L.shape[0], 2):
        ep_l = L[ep][:, ::-1].copy() if swap else L[ep]
        for ck, h in CANDS.items():
            ad.p7s_plus_params = lambda h=h: params_for(h)
            cost, diag, _ = ce.run_dataset(name, ep_l[None], budget=cfg["budget"], cq=cfg["cq"], cs=cfg["cs"], alpha=cfg["alpha"],
                eps=cfg["eps"], p_min=cfg["p_min"], n_seeds=n_seeds, delay=delay, with_controls=True, ep_offset=ep)
            for tag, pk in ((ck, "P7s_settled"),) + ((("discern_literal", "discern_literal"), ("never", "CONTROL_never_switch")) if ck == "native" else ()):
                res[tag]["cost"].append(float(cost[pk].mean()))
                res[tag]["labels"].append(float(diag[pk]["labels"].mean()))
                res[tag]["switches"].append(float(diag[pk]["switches"].mean()))
    return name, {k: {m: float(np.mean(v)) for m, v in r.items()} for k, r in res.items()}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n-seeds", type=int, default=20)
    ap.add_argument("--swap-roles", action="store_true")
    ap.add_argument("--workers", type=int, default=7)
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()
    out = {}
    with Pool(a.workers) as pool:
        for name, r in pool.imap_unordered(run, [(n, a.n_seeds, a.swap_roles) for n in STREAMS]):
            out[name] = r
            print(name, {k: (round(v["cost"], 1), round(v["labels"], 1)) for k, v in r.items()}, flush=True)
    a.out.parent.mkdir(parents=True, exist_ok=True)
    a.out.write_text(json.dumps({"n_seeds": a.n_seeds, "split": "dev", "swap_roles": a.swap_roles, "per_dataset": out}, indent=1))
    ks = next(iter(out.values())).keys()
    print("MEAN", json.dumps({k: {m: round(float(np.mean([out[n][k][m] for n in out])), 2) for m in ("cost", "labels", "switches")} for k in ks}, indent=1))


if __name__ == "__main__":
    main()
