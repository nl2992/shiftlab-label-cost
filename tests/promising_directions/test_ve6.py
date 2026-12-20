import sys
from pathlib import Path
import numpy as np
R = Path(__file__).resolve().parents[2] / "scripts/promising_directions/sota"
sys.path.insert(0, str(R)); sys.path.insert(0, str(R / "competitors"))
from n38_harness import run_world  # noqa: E402
from n5_synth import World  # noqa: E402
from ve6 import VE6, _VE6Acq  # noqa: E402


def test_budget_and_stable_no_rollback():
    for s in range(140200, 140230):
        m = run_world("VE6", World(kind="stable", adv=0.4), s)
        assert m["labels"] <= 200 and m["unnecessary_rollbacks"] == 0


def test_propensity_zero_late_and_floor_reserved():
    p = VE6(2000, 200, 0.05, rng=np.random.default_rng(0))
    p.sr, p._ss, p._sn = 1e3, -30.0, 40
    a = _VE6Acq(p, 2000, 100, 0.05)
    assert a.propensity(1990, 50, True) == 0.05                      # H <= D: value 0, only the floor
    assert a.propensity(100, 1, True) == 0.05                        # reserve for floor not exceeded
    assert a.propensity(100, 150, True) <= p.q_max
    assert a.propensity(100, 150, False) == 0.0
