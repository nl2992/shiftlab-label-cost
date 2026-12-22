import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts" / "promising_directions" / "ijcai27"))
import t04_delay_nulls as t4  # noqa: E402


def test_no_pre_promotion_label_enters_post_certificate():
    for s in range(20):
        p = t4.episode("iid", 5000 + s)
        if p.promote_event >= 0 and p.post_refs:
            assert min(p.post_refs) - p.promote_event >= t4.D


def test_strong_null_calibrated_weak_null_is_not():
    iid = t4.run("iid", 150); blocks = t4.run("blocks", 150)
    assert iid["rate_per_promoted"] <= 0.05 + 0.04
    assert blocks["rate_per_promoted"] > 0.07
