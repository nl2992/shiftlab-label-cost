"""N3 baselines: hard budget, promotion, rollback on a controlled reversal, and the stale-evidence limitation."""
import sys
from pathlib import Path

import numpy as np

SOTA = Path(__file__).resolve().parents[2] / "scripts/promising_directions/sota"
sys.path.insert(0, str(SOTA)); sys.path.insert(0, str(SOTA / "competitors"))
from monitoring_baselines import FrontReserveStop, GatedPeriodicStop  # noqa: E402
from simulator import policy_rng, run_episode  # noqa: E402


def stream(T=2000, rev_at=1000, seed=0):
    r = np.random.default_rng(seed)
    dis = r.random(T) < 0.5
    l0 = np.zeros(T, int); l1 = np.zeros(T, int)
    for t in range(T):
        if dis[t]:
            chall_wins = r.random() < (0.9 if t < rev_at else 0.1)
            l0[t], l1[t] = (1, 0) if chall_wins else (0, 1)
    labels = np.zeros(T, int)
    return (labels[:, None].astype(int) ^ np.stack([l0, l1], 1)), labels


def run(pol, preds, labels, B):
    return run_episode(pol, model_predictions=preds, labels=labels, delay=5, budget=B, label_price=0.05, switch_cost=5.0, trace=False)


def test_front_reserve_budget_and_rollback_after_early_reversal():
    preds, labels = stream(rev_at=150)
    rolled = 0
    for s in range(10):
        pol = FrontReserveStop(2000, 200, 0.05, 0.0, rng=policy_rng(11, s, "fr"), reserve=60, q_mon=0.1)
        res = run(pol, preds, labels, 200)
        assert res.requested_labels <= 200 and pol.promote_event >= 0
        rolled += pol.rolled_back
    assert rolled >= 8


def test_gated_periodic_budget_promotes_and_keeps_challenger_without_reversal():
    preds, labels = stream(rev_at=10**9)
    for s in range(5):
        pol = GatedPeriodicStop(2000, 600, 0.05, rng=policy_rng(11, s, "gp"), q_mon=0.5)
        res = run(pol, preds, labels, 600)
        assert res.requested_labels <= 600 and pol.promote_event >= 0
        assert not pol.rolled_back and pol.deployed == 1


def test_gated_periodic_stale_evidence_is_slow_to_roll_back():
    # Documented limitation: a CS restarted at promotion still accumulates pre-reversal wins, so a reversal ~800
    # events after promotion is not rolled back in these seeds. If this ever changes, the N3 analysis text must change.
    preds, labels = stream(rev_at=1000)
    rolled = 0
    for s in range(5):
        pol = GatedPeriodicStop(2000, 600, 0.05, rng=policy_rng(11, s, "gp"), q_mon=0.5)
        run(pol, preds, labels, 600)
        rolled += pol.rolled_back
    assert rolled <= 2
