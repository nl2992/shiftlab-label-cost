import sys
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts/promising_directions/sota")); sys.path.insert(0, str(ROOT / "scripts/promising_directions/sota/competitors")); sys.path.insert(0, str(ROOT / "scripts/promising_directions"))
from n38_harness import run_world  # noqa: E402
from n5_synth import World  # noqa: E402
import n38_harness  # noqa: E402


def test_class_wise_budget_and_no_false_rollback_in_stable_worlds():
    for s in range(150000, 150020):
        m = run_world("VE5b_CW", World(kind="stable", adv=0.4), s)
        assert m["labels"] <= 200 and m["unnecessary_rollbacks"] == 0
