"""N7 V1/V2: hard budget, causality, frozen issue-time propensity, V2 multiplier uses only past labels, determinism."""
import sys
from pathlib import Path

import numpy as np

SOTA = Path(__file__).resolve().parents[2] / "scripts/promising_directions/sota"
sys.path.insert(0, str(SOTA)); sys.path.insert(0, str(SOTA / "competitors"))
import run_vs_sota as rv  # noqa: E402
from monitoring_baselines import ReversalAdaptiveStop  # noqa: E402
from n5_synth import World, generate  # noqa: E402
from simulator import policy_rng, run_episode  # noqa: E402


def episode(losses, variant="V1", seed=0, B=200, delay=24, **kw):
    preds, labels = rv.build_stream(losses, "zeros", np.random.default_rng(0))
    pol = ReversalAdaptiveStop(len(losses), B, 0.05, rng=policy_rng(5, seed, variant), variant=variant, **kw)
    res = run_episode(pol, model_predictions=preds, labels=labels, delay=delay, budget=B, label_price=0.1, switch_cost=5.0, trace=True)
    return pol, res


def test_budget_and_determinism():
    l = generate(World(adv=0.4), 3)
    for v in ("V1", "V2"):
        p1, r1 = episode(l, v); p2, r2 = episode(l, v)
        assert r1.requested_labels <= 200 and r1.net_cost == r2.net_cost
        assert [x["requested"] for x in r1.records] == [x["requested"] for x in r2.records]


def test_causality_future_losses_do_not_change_past():
    base = generate(World(adv=0.4), 4)
    alt = base.copy()
    t0 = 1200
    alt[t0:] = generate(World(adv=0.4, a_good=-0.4, rho=0.6), 99)[t0:]
    for v in ("V1", "V2"):
        _, a = episode(base, v); _, b = episode(alt, v)
        for ra, rb in zip(a.records[:t0], b.records[:t0]):
            assert (ra["requested"], ra["query_probability"], ra["deployed_model"], ra["budget_remaining"]) == \
                   (rb["requested"], rb["query_probability"], rb["deployed_model"], rb["budget_remaining"])


def test_frozen_issue_time_propensity_and_reserve_kept():
    l = generate(World(adv=0.4), 5)
    pol, res = episode(l, "V1")
    probs = [x["query_probability"] for x in res.records if x["requested"]]
    assert all(0 < p <= 1.0 for p in probs)
    # until promotion no more than B - reserve labels are used
    prom = pol.promote_event
    assert prom >= 0
    before = sum(1 for x in res.records[: prom + 1] if x["requested"])
    assert before <= 200 - 80 + 1


def test_v2_multiplier_depends_only_on_window_statistics():
    pol = ReversalAdaptiveStop(2000, 200, 0.05, rng=np.random.default_rng(0), variant="V2")
    assert pol.multiplier() == 1.0
    pol._win_n, pol._win_sum = 10, 0.5      # mean +0.05 < 0.10 -> deterioration signal
    assert pol.multiplier() == 2.0
    pol._win_n, pol._win_sum = 10, 5.0      # mean +0.5
    assert pol.multiplier() == 1.0
    v1 = ReversalAdaptiveStop(2000, 200, 0.05, rng=np.random.default_rng(0), variant="V1")
    v1._win_n, v1._win_sum = 10, 0.0
    assert v1.multiplier() == 1.0


def test_ablation_variants_run_and_respect_budget():
    l = generate(World(adv=0.4), 6)
    for kw in ({"weighted": True}, {"window": None}, {"const_q": 0.3}, {"reserve": 0}):
        _, res = episode(l, "V1", **kw)
        assert res.requested_labels <= 200
