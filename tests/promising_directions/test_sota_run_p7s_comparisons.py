from __future__ import annotations

import sys
from pathlib import Path

import numpy as np

SOTA = Path(__file__).resolve().parents[2] / "scripts/promising_directions/sota"
sys.path.insert(0, str(SOTA))
import run_p7s_comparisons as rc  # noqa: E402


def test_run_task_schema_and_split_label():
    rng = np.random.default_rng(0)
    ep = (rng.random((200, 2)) < [0.3, 0.2]).astype(int)
    row = rc.run_task(("toy", 3, ep, 10, 1, True))
    assert row["split"] == "confirm" and row["problems"] == []
    assert {"P7s_settled", "gated_deployment", "discern_literal", "CONTROL_never_switch"} <= set(row["cost"])
    assert set(row["cost"]) == set(row["labels"]) == set(row["switches"]) == set(row["loss"])
