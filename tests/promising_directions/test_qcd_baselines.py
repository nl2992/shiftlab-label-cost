import sys
from pathlib import Path
R = Path(__file__).resolve().parents[2] / "scripts/promising_directions/sota"
sys.path.insert(0, str(R)); sys.path.insert(0, str(R / "competitors"))
from n38_harness import run_world  # noqa: E402
from n5_synth import World  # noqa: E402


def test_budget_and_no_false_rollback_in_stable_worlds():
    for arm in ("Periodic", "DISCERNmon", "DECuSum"):
        for s in range(140300, 140315):
            m = run_world(arm, World(kind="stable", adv=0.4), s)
            assert m["labels"] <= 200 and m["unnecessary_rollbacks"] == 0, (arm, s)
