import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts/promising_directions/sota"))
from n5_harness import ARMS, run_world  # noqa: E402
from n5_synth import World  # noqa: E402


def test_every_arm_respects_budget_and_is_deterministic():
    w = World(T=600, onset=300)
    for arm in ARMS:
        a = run_world(arm, w, 3, budget=200, delay=5)
        b = run_world(arm, w, 3, budget=200, delay=5)
        assert a == b and a["labels"] <= 200, arm


def test_stable_world_has_no_reversal_metrics():
    m = run_world("P7s_native", World(T=600, kind="stable"), 1, budget=100, delay=5)
    assert not m["has_reversal"] and not m["detected"] and m["excess_loss_after_onset"] == 0.0


def test_monitoring_rate_governs_detection():
    # Strong early reversal. At q_mon=0.05 the reserve's labels carry weight 20 each and the CS cannot cross in 1000 events
    # (an observability limit, relevant to Theorem 2); at q_mon=0.3 it does. If this changes, update N5 text.
    from monitoring_baselines import FrontReserveStop
    from n5_harness import ARMS as A
    w = World(T=1200, onset=200, adv=0.8, a_good=0.8, rho=0.5)
    A["fr_hi"] = lambda T, B, cq, cs, d, r: FrontReserveStop(T, B, 0.05, 0.0, rng=r, reserve=80, q_mon=0.3)
    try:
        hi = sum(run_world("fr_hi", w, s, budget=200, delay=5)["detected"] for s in range(6))
        lo = sum(run_world("fr80_q05", w, s, budget=200, delay=5)["detected"] for s in range(6))
    finally:
        A.pop("fr_hi")
    assert hi >= 3 and lo <= 1
