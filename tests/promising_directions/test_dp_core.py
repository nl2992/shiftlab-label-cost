"""T06: the memoised expectimax equals unmemoised enumeration of worlds, and the belief-grid DP equals the exact value at D = 1."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts" / "promising_directions" / "ijcai27"))
import dp_core as d  # noqa: E402

CONFIGS = [dict(H=8, B=3, pi=0.5, q1=0.85, cq=0.02, cs=3.0), dict(H=8, B=4, pi=0.25, q1=0.9, cq=0.01, cs=4.0),
           dict(H=7, B=3, pi=0.8, q1=0.7, cq=0.05, cs=1.5), dict(H=9, B=2, pi=0.3, q1=0.8, cq=0.02, cs=2.5)]


def test_exact_matches_bruteforce_with_and_without_delay_and_penalty():
    for c in CONFIGS:
        for D in (1, 2, 3):
            for mu in (0.0, 1.5):
                m = d.Model(D=D, **c)
                assert abs(d.exact(m, mu)["value"] - d.brute(m, mu)) < 1e-9, (c, D, mu)


def test_monitoring_can_strictly_help_and_delay_hurts():
    m1 = d.Model(H=14, B=5, pi=0.4, q1=0.9, cq=0.01, cs=4.0, D=1)
    free = d.blind_best(m1)[0]
    v1 = d.exact(m1)["value"]
    assert v1 < free - 0.05
    v3 = d.exact(d.Model(H=14, B=5, pi=0.4, q1=0.9, cq=0.01, cs=4.0, D=3))["value"]
    assert v1 - 1e-12 <= v3 <= free + 1e-12


def test_grid_dp_matches_exact_at_unit_delay():
    for c in CONFIGS[:3]:
        m = d.Model(D=1, **c)
        for mu in (0.0, 1.0):
            assert abs(d.zdp(m, mu, grid=801) - d.exact(m, mu)["value"]) < 2e-3, (c, mu)


def test_value_ordering():
    m = d.Model(H=10, B=3, pi=0.3, q1=0.85, cq=0.02, cs=3.0, D=1)
    v = d.exact(m)["value"]
    assert v <= d.blind_best(m)[0] + 1e-12 <= d.stop_cost(m) + 1e-12
    assert d.exact(m, 2.0)["value"] >= v
