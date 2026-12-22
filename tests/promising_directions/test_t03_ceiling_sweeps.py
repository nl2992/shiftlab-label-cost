import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts" / "promising_directions" / "ijcai27"))
import t03_ceiling_sweeps as t3  # noqa: E402


def test_no_violation_on_boundary_cells():
    for upd in (dict(R=10), dict(R=25, pwin=0.45), dict(h=100), dict(D=100, h=100), dict(D=100, h=300), dict(W0=0.25, R=25), dict(m=3, R=10)):
        r = t3.run_cell(dict(t3.BASE, **upd), reps=1500)
        assert not r["violation"], r


def test_zero_region():
    assert t3.bound(**dict(t3.BASE, D=100, h=100)) == 0.0
    assert t3.simulate(**dict(t3.BASE, D=100, h=100), reps=500) == 0.0
    assert t3.bound(**dict(t3.BASE, R=7)) == 0.0          # R < k* = 8
