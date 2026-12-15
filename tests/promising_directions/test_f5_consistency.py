from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts/promising_directions"))
import f5_consistency_check as f5  # noqa: E402


def test_paper_macros_rederive_from_raw_records():
    res = f5.main([])
    assert res["mismatches"] == {}
    assert len(res["paper_macros_compared"]) == 19
    assert res["extra"]["streams_with_interval"] == 18
