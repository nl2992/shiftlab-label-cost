"""G1 diagnostic: where does P7s spend the labels that DISCERN-literal does not?

Dev-split episodes only (even episode index); the confirm split is never read. Runs P7s as is and with
post_mode in {stop, fixed 0.02}, next to DISCERN literal, on the same paired streams.
Usage: .venv/bin/python scripts/promising_directions/sota/g1_label_diagnostic.py --n-seeds 20 --out <json>
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common_evaluator as ce  # noqa: E402
import b3_plus_policy_adapter as ad  # noqa: E402
from real_datasets import DELAYS, LOSSES, STREAMS  # noqa: E402
from b3_plus_policy import PlusParams  # noqa: E402

_ORIG = ad.p7s_plus_params
VARIANTS = {
    "native": {},
    "post_stop": {"post_mode": "stop"},
    "post_fixed02": {"post_mode": "fixed", "post_floor": 0.02},
}


def params_for(kw):
    base = _ORIG()
    d = {f: getattr(base, f) for f in base.__dataclass_fields__}
    d.update(kw)
    return PlusParams(**d)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n-seeds", type=int, default=20)
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()
    cfg = ce.PRIMARY_CFG
    out = {}
    for name in STREAMS:
        L, d = ce.load_losses(name, [LOSSES])
        delay = d if d is not None else DELAYS.get(name, 100)
        rows = {k: {"cost": [], "labels": [], "switches": []} for k in [*VARIANTS, "discern_literal"]}
        for ep in range(0, L.shape[0], 2):  # dev split only
            for vk, kw in VARIANTS.items():
                orig = ad.p7s_plus_params
                ad.p7s_plus_params = lambda kw=kw: params_for(kw)
                try:
                    cost, diag, _ = ce.run_dataset(name, L[ep][None], budget=cfg["budget"], cq=cfg["cq"], cs=cfg["cs"],
                        alpha=cfg["alpha"], eps=cfg["eps"], p_min=cfg["p_min"], n_seeds=a.n_seeds, delay=delay,
                        with_controls=False, ep_offset=ep)
                finally:
                    ad.p7s_plus_params = orig
                for pk, tag in (("P7s_settled", vk), ("discern_literal", "discern_literal")):
                    if tag == "discern_literal" and vk != "native":
                        continue
                    rows[tag]["cost"].append(float(cost[pk].mean()))
                    rows[tag]["labels"].append(float(diag[pk]["labels"].mean()))
                    rows[tag]["switches"].append(float(diag[pk]["switches"].mean()))
        out[name] = {k: {m: float(np.mean(v)) for m, v in r.items() if v} for k, r in rows.items()}
        print(name, {k: (round(v["cost"], 1), round(v["labels"], 1)) for k, v in out[name].items()}, flush=True)
    args_out = a.out
    args_out.parent.mkdir(parents=True, exist_ok=True)
    args_out.write_text(json.dumps({"n_seeds": a.n_seeds, "split": "dev", "per_dataset": out}, indent=1))
    mean = {k: {m: float(np.mean([out[n][k][m] for n in out])) for m in ("cost", "labels", "switches")} for k in out[next(iter(out))]}
    print("DATASET-WEIGHTED MEAN", json.dumps(mean, indent=1))


if __name__ == "__main__":
    main()
