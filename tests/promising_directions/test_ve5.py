import math
import sys
from pathlib import Path

import numpy as np

SOTA = Path(__file__).resolve().parents[2] / "scripts/promising_directions/sota"
sys.path.insert(0, str(SOTA)); sys.path.insert(0, str(SOTA / "competitors"))
import n38_harness as h  # noqa: E402
import run_vs_sota as rv  # noqa: E402
from n5_synth import World, generate  # noqa: E402
from simulator import policy_rng, run_episode  # noqa: E402
from ve5 import VE5  # noqa: E402


def _run(losses, seed=1):
    preds, labels = rv.build_stream(losses, "zeros", np.random.default_rng(0))
    pol = VE5(2000, 200, 0.05, rng=policy_rng(7919, seed, "VE5"))
    res = run_episode(pol, model_predictions=preds, labels=labels, delay=24, budget=200, label_price=0.1, switch_cost=5.0, trace=True)
    return pol, res


def test_budget_and_determinism():
    w = World(adv=0.4)
    a = h.run_world("VE5", w, 21); b = h.run_world("VE5", w, 21)
    assert a["labels"] <= 200 and a["cost"] == b["cost"] and a["labels"] == b["labels"]


def test_causality_future_losses_do_not_change_past_decisions():
    base = generate(World(adv=0.4), 8); alt = base.copy(); alt[1200:] = generate(World(adv=0.4, a_good=-0.4, rho=0.6), 97)[1200:]
    outs = [_run(L)[1].records[:1200] for L in (base, alt)]
    for ra, rb in zip(*outs):
        assert (ra["requested"], ra["query_probability"], ra["deployed_model"], ra["budget_remaining"]) == (rb["requested"], rb["query_probability"], rb["deployed_model"], rb["budget_remaining"])


def test_statistic_ramps_on_losses_and_decays_on_wins_and_gate_applies():
    pol = VE5(2000, 200, 0.05, rng=np.random.default_rng(0)); pol._lr_win, pol._lr_loss = 0.3 / 0.7, 0.7 / 0.3
    pol.phase = "post"
    for _ in range(3):
        pol._ingest(0.0, -1, 0)
    assert pol.change_ramp() > 0.9           # three losses in a row push R >= 10
    for _ in range(6):
        pol._ingest(0.0, +1, 0)
    assert pol.change_ramp() < 0.5           # wins decay it
    from ve5 import _VE5Acq
    acq = _VE5Acq(pol, 2000, 0, 0.05, 150)
    assert acq.propensity(1900, 50, True) == 0.05 and acq.propensity(100, 0, True) == 0.0


def test_stable_world_has_no_false_rollback_and_respects_budget():  # the <=125 label target of the prereg is judged in the dev run, not here
    labs, fr = [], 0
    for s in range(10):
        r = h.run_world("VE5", World(kind="stable"), 200 + s)
        labs.append(r["labels"]); fr += r["unnecessary_rollbacks"]
    assert fr == 0 and max(labs) <= 200
