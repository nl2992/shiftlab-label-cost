"""B2: arm mapping for the reversal protocol (docs/promising_directions/reversal/REVERSAL_PROTOCOL.md)."""

from __future__ import annotations

import dataclasses
import importlib.util
import sys
from pathlib import Path

import numpy as np
import pytest

SCRIPT = Path(__file__).resolve().parents[2] / "scripts/promising_directions/b3_plus_policy.py"
spec = importlib.util.spec_from_file_location("b3_plus_policy", SCRIPT)
b3p = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = b3p
spec.loader.exec_module(b3p)
b1 = b3p.b1

CS, CQ = 5.0, 0.05
P = b1.Params(T=1500, tau=0, delay=24)
# Common pre-promotion history by construction: no pre-promotion gate, r = 1 everywhere.
COMMON = b3p.PlusParams(
    variant="P7s", acq_shape="settled", r_max=1.0, settled_floor=1.0, use_hopeless=False
)


def world(name="W3", n=60, seed=7):
    return b1.make_stream(name, P, n, seed, 0)


def run(plus, s, budget=200, trace=True):
    out, objs = b3p.run_plus_policies(
        s["l0"], s["l1"], s["u"], budget, CS, CQ, P, [plus], trace=trace, return_objs=True
    )
    return out["P7s"], objs["P7s"]


def test_common_arm_is_bit_identical_to_pinned_p3b():
    s = world()
    ref = b1.run_policies(s["l0"], s["l1"], s["u"], 200, (), P, trace=False, b2=True)["P3b"]
    got, _ = run(COMMON, s, trace=False)
    for k in ("loss", "queries", "switches", "rollbacks", "t_prom"):
        assert np.array_equal(got[k], ref[k], equal_nan=True), k
    assert (ref["rollbacks"] > 0).any(), "stream must exercise rollback for this check to bite"


ARMS = {
    "stop": dict(post_mode="stop"),
    "fixed_0.01": dict(post_mode="fixed", post_floor=0.01),
    "fixed_0.05": dict(post_mode="fixed", post_floor=0.05),
    "fixed_0.20": dict(post_mode="fixed", post_floor=0.20),
    "full": dict(post_mode="full"),
}


@pytest.mark.parametrize("arm", ARMS)
def test_arms_share_the_pre_promotion_history(arm):
    s = world()
    base, bo = run(COMMON, s)
    got, go = run(dataclasses.replace(COMMON, **ARMS[arm]), s)
    assert np.array_equal(base["t_prom"], got["t_prom"], equal_nan=True)
    tb, tg = bo.tr, go.tr
    first = np.where(np.isnan(base["t_prom"]), P.T, base["t_prom"]).astype(int)  # effective t+1
    pre = np.arange(P.T)[:, None] < first[None, :]
    for key in ("dep", "ask", "q", "lam", "x"):
        assert np.array_equal(np.where(pre, tb[key], 0), np.where(pre, tg[key], 0)), key
    assert (np.isfinite(first)).all() and (~np.isnan(base["t_prom"])).sum() > 10


def test_stop_arm_buys_no_labels_after_promotion():
    s = world()
    _, o = run(dataclasses.replace(COMMON, **ARMS["stop"]), s)
    post = o.tr["dep"] == 1
    assert post.any()
    assert not o.tr["ask"][post].any()
    assert (o.tr["q"][post] == 0).all()


def test_fixed_arm_asks_with_the_set_propensity_and_respects_budget():
    s = world()
    f = 0.025
    _, o = run(dataclasses.replace(COMMON, post_mode="fixed", post_floor=f), s)
    post = (o.tr["dep"] == 1) & (o.tr["q"] > 0)
    assert post.any()
    assert np.allclose(o.tr["q"][post], f)
    assert (o.queries <= 200).all()


@pytest.mark.parametrize("floor", [0.0, 0.01, 0.025, 0.05, 0.10, 0.20])
def test_bet_cap_and_wealth_floor_hold_below_p_min(floor):
    s = world()
    _, o = run(dataclasses.replace(COMMON, post_mode="fixed", post_floor=floor), s)
    assert (o.tr["lam"] <= o.tr["q"] / 2 + 1e-12).all()
    assert (o.tr["lam"] >= 0).all()
    assert np.isfinite(o.min_factor).any() and o.min_factor[np.isfinite(o.min_factor)].min() >= 0.5 - 1e-9


def test_native_p7s_floor_is_p_min_when_settled_not_zero():
    # Maps the plan's "monitoring floor" onto the code: native P7s settled state is clipped at p_min.
    s = world()
    native = dataclasses.replace(
        b3p.PlusParams(variant="P7s", acq_shape="settled", r_max=1.0, r_floor=0.25, settled_floor=0.0)
    )
    _, o = run(native, s)
    settled = o.tr["dep"] == 1
    q = o.tr["q"][settled & (o.tr["q"] > 0)]
    assert q.min() >= P.pmin - 1e-12


def test_fork_basel_schedule():
    a = 0.05
    assert b3p.segment_alpha("fork_basel", a, 1) == a
    assert b3p.segment_alpha("fork_basel", a, 2) == pytest.approx(6 * a / (np.pi**2 * 4))
    pl = dataclasses.replace(COMMON, alpha_schedule="fork_basel")
    cert = b3p.CertPlus(2, 100, CS, CQ, P, pl)
    cert.switches = np.array([0, 1])
    thr = cert.switch_threshold()
    assert thr[0] == pytest.approx(np.log(1 / a)) and thr[1] > thr[0]


def test_bad_post_mode_and_floor_rejected():
    with pytest.raises(ValueError):
        b3p.CertPlus(2, 10, CS, CQ, P, b3p.PlusParams(variant="P7s", post_mode="nope"))
    with pytest.raises(ValueError):
        b3p.CertPlus(2, 10, CS, CQ, P, b3p.PlusParams(variant="P7s", post_mode="fixed", post_floor=1.5))
