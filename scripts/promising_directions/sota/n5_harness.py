"""N5 harness: run policies on exogenous synthetic worlds (n5_synth) and compute the pre-registered metrics.

End-to-end evaluation only (prereg evaluation 1). Controlled post-promotion (evaluation 2) needs policies that can start from
a given promotion time and is added in N6. Metrics follow protocols/N5_SYNTHETIC_REVERSAL_PREREG.md.
"""
from __future__ import annotations

import dataclasses, sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE / "competitors")); sys.path.insert(0, str(HERE.parent))
import b3_plus_policy_adapter as ad  # noqa: E402
import reversal_harness as rh  # noqa: E402
import run_vs_sota as rv  # noqa: E402
from b3_plus_policy import PlusParams  # noqa: E402
from certificate_stops import DiscernLiteralStop  # noqa: E402
from monitoring_baselines import FrontReserveStop, GatedPeriodicStop, ReversalAdaptiveStop  # noqa: E402
from n5_synth import World, generate, reversal_mask, win_prob  # noqa: E402
from simulator import policy_rng, run_episode  # noqa: E402

_ORIG = ad.p7s_plus_params
ALPHA = 0.05


def _p7s(overrides, base=None):
    def f(T, B, cq, cs, delay, rng):
        b = base if base is not None else _ORIG()
        d = {x: getattr(b, x) for x in b.__dataclass_fields__}
        d.update(overrides)
        ad.p7s_plus_params = lambda: PlusParams(**d)
        try:
            return rv.make_p7s(T, B, cs, cq, ALPHA, delay, rng)
        finally:
            ad.p7s_plus_params = _ORIG
    return f


def _p3b(T, B, cq, cs, delay, rng):  # Ungated reference: the common P3b parameters used by the reversal harness
    ad.p7s_plus_params = lambda: rh.COMMON
    try:
        return rv.make_p7s(T, B, cs, cq, ALPHA, delay, rng)
    finally:
        ad.p7s_plus_params = _ORIG


ARMS = {
    "P3b_ungated": _p3b,
    "P7s_native": _p7s({}),
    "P7s_stop": _p7s({"post_mode": "stop"}),
    "P7s_fix05": _p7s({"post_mode": "fixed", "post_floor": 0.05}),
    "fr40_q05": lambda T, B, cq, cs, d, r: FrontReserveStop(T, B, ALPHA, 0.0, rng=r, reserve=40, q_mon=0.05),
    "fr80_q05": lambda T, B, cq, cs, d, r: FrontReserveStop(T, B, ALPHA, 0.0, rng=r, reserve=80, q_mon=0.05),
    **{f"fr80_q{int(q*100):02d}": (lambda q: lambda T, B, cq, cs, d, r: FrontReserveStop(T, B, ALPHA, 0.0, rng=r, reserve=80, q_mon=q))(q) for q in (0.10, 0.20, 0.50, 1.00)},
    **{f"fr{R}_q20": (lambda R: lambda T, B, cq, cs, d, r: FrontReserveStop(T, B, ALPHA, 0.0, rng=r, reserve=R, q_mon=0.20))(R) for R in (40, 120, 160)},
    **{f"fr80_q{int(q*100):02d}_r{K}": (lambda q, K: lambda T, B, cq, cs, d, r: FrontReserveStop(T, B, ALPHA, 0.0, rng=r, reserve=80, q_mon=q, restart_every=K))(q, K)
       for q in (0.20, 0.50) for K in (20, 50)},
    **{f"fr80_q{int(q*100):02d}_c": (lambda q: lambda T, B, cq, cs, d, r: FrontReserveStop(T, B, ALPHA, 0.0, rng=r, reserve=80, q_mon=q, unweighted_post=True))(q) for q in (0.05, 0.10, 0.20)},
    "fr80_q20_c_r20": lambda T, B, cq, cs, d, r: FrontReserveStop(T, B, ALPHA, 0.0, rng=r, reserve=80, q_mon=0.20, unweighted_post=True, restart_every=20),
    **{f"fr80_q{int(q*100):02d}_c_r{K}": (lambda q, K: lambda T, B, cq, cs, d, r: FrontReserveStop(T, B, ALPHA, 0.0, rng=r, reserve=80, q_mon=q, unweighted_post=True, restart_every=K))(q, K)
       for q, K in ((0.20, 50), (0.30, 50), (0.30, 100))},
    "V1": lambda T, B, cq, cs, d, r: ReversalAdaptiveStop(T, B, ALPHA, rng=r, variant="V1"),
    "V2": lambda T, B, cq, cs, d, r: ReversalAdaptiveStop(T, B, ALPHA, rng=r, variant="V2"),
    "V1_weighted": lambda T, B, cq, cs, d, r: ReversalAdaptiveStop(T, B, ALPHA, rng=r, variant="V1", weighted=True),
    "V1_norestart": lambda T, B, cq, cs, d, r: ReversalAdaptiveStop(T, B, ALPHA, rng=r, variant="V1", window=None),
    "V1_constq": lambda T, B, cq, cs, d, r: ReversalAdaptiveStop(T, B, ALPHA, rng=r, variant="V1", const_q=0.3),
    "V1_noreserve": lambda T, B, cq, cs, d, r: ReversalAdaptiveStop(T, B, ALPHA, rng=r, variant="V1", reserve=0),
    "VE1": lambda T, B, cq, cs, d, r: ReversalAdaptiveStop(T, B, ALPHA, rng=r, variant="V1", detector="eproc", window=None, name="VE1"),
    "VE2": lambda T, B, cq, cs, d, r: ReversalAdaptiveStop(T, B, ALPHA, rng=r, variant="V2", detector="eproc", window=None, name="VE2"),
    "VE3": lambda T, B, cq, cs, d, r: ReversalAdaptiveStop(T, B, ALPHA, rng=r, variant="V1", detector="eproc", window=None, ramp=True, name="VE3"),
    **{f"VE3{k}": (lambda kw, nm: lambda T, B, cq, cs, d, r: ReversalAdaptiveStop(T, B, ALPHA, rng=r, variant="V1", detector="eproc", window=None, ramp=True, name=nm, **kw))(kw, f"VE3{k}")
       for k, kw in {"a": dict(n0_r=4.0), "b": dict(n0_r=4.0, theta_hi=0.30), "c": dict(n0_r=4.0, q_floor=0.08), "d": dict(n0_r=2.0, theta_hi=0.30, q_floor=0.08)}.items()},
    "gp_q05": lambda T, B, cq, cs, d, r: GatedPeriodicStop(T, B, ALPHA, rng=r, q_mon=0.05),
    "discern_literal": lambda T, B, cq, cs, d, r: DiscernLiteralStop(T, B, ALPHA, 0.0, rng=r),
}


def run_world(arm: str, w: World, world_seed: int, *, budget=200, delay=24, price=0.10, switch=5.0):
    l = generate(w, world_seed)
    preds, labels = rv.build_stream(l, "zeros", np.random.default_rng(0))
    pol = ARMS[arm](w.T, budget, price, switch, delay, policy_rng(7919, world_seed, arm))
    res = run_episode(pol, model_predictions=preds, labels=labels, delay=delay, budget=budget, label_price=price, switch_cost=switch, trace=True)
    assert res.requested_labels <= budget
    return metrics(res, w, price, switch, budget)


def metrics(res, w: World, price, switch, budget):
    rec = res.records
    dep = np.array([r["deployed_model"] for r in rec], dtype=int)
    rem = np.array([r["budget_remaining"] for r in rec], dtype=float)
    T = w.T
    mask = reversal_mask(w)
    p = win_prob(w)
    prom = np.flatnonzero(dep == 1)
    t_prom = int(prom[0]) if len(prom) else -1
    trans = np.flatnonzero((dep[1:] == 0) & (dep[:-1] == 1)) + 1  # rollbacks (1 -> 0)
    has_rev = bool(mask.any())
    onset = int(np.flatnonzero(mask)[0]) if has_rev else -1
    detect = has_rev and t_prom >= 0 and bool(((trans >= onset)).any())
    t_rb = int(trans[trans >= onset][0]) if detect else None
    rho = w.rho
    loss_exp = rho * np.where(dep == 0, p, 1.0 - p)          # expected loss of the realised deployment series
    oracle = rho * np.minimum(p, 1.0 - p)
    after = np.arange(T) >= max(onset, 0) if has_rev else np.zeros(T, bool)
    return {
        "cost": float(res.net_cost), "labels": int(res.requested_labels), "switches": int(res.deployment_switches),
        "promoted": t_prom >= 0, "t_prom": t_prom, "has_reversal": has_rev, "detected": bool(detect),
        "detect_delay": (t_rb - onset) if detect else (T - onset if has_rev else None),
        "unnecessary_rollbacks": int((~mask[trans]).sum()) if len(trans) else 0,
        "excess_loss_after_onset": float((loss_exp - oracle)[after].sum()) if has_rev else 0.0,
        "remaining_at_onset": float(rem[onset]) if has_rev else None,
        "exhausted_before_onset": bool(rem[onset] <= 0) if has_rev else None,
        "budget": budget,
    }
