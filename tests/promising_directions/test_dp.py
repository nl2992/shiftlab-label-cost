import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts/promising_directions/sota"))
import n53_dp as D  # noqa: E402


def test_dp_dominates_threshold_policies_and_is_monotone_in_budget():
    D.H_ = 120
    opt = D.solve(R0=30)
    for q in (0.0, 0.05, 0.25, 1.0):
        assert opt >= D.solve(R0=30, policy=("thr", q), theta=0.9) - 1e-6
    assert D.solve(R0=30) >= D.solve(R0=10) - 1e-6
