import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts" / "promising_directions" / "ijcai27"))
import t05_blockwise as t5  # noqa: E402


def test_blockwise_valid_under_shared_sign_null_and_power_falls_with_b():
    for b in (1, 4, 24):
        rate, _ = t5.run(b, 24, 0.5, 1.0, 480, 3000, 0.9, shared_block=True)
        assert rate <= 0.05 + 4 * (0.05 * 0.95 / 3000) ** 0.5, (b, rate)
    p1 = t5.run(1, 24, 1.0, 0.25, 500, 2000, 0.9)[0]
    p8 = t5.run(8, 24, 1.0, 0.25, 500, 2000, 0.9)[0]
    assert p1 > p8
    assert t5.run(1, 24, 0.5, 1.0, 1, 10, 0.9)[1] == 24 and t5.run(24, 24, 0.5, 1.0, 48, 10, 0.9)[1] == 2
