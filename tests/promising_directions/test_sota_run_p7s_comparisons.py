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


def test_swap_roles_exchanges_incumbent_and_challenger():
    rng = np.random.default_rng(1)
    ep = np.stack([(rng.random(300) < 0.4), (rng.random(300) < 0.05)], axis=1).astype(int)  # challenger much better
    a = rc.run_task(("toy", 0, ep, 10, 1, True))
    b = rc.run_task(("toy", 0, ep, 10, 1, True, True))
    assert b["swapped_roles"] and not a["swapped_roles"]
    # never switching is cheap once the incumbent is the better model, expensive before
    assert b["cost"]["CONTROL_never_switch"] < a["cost"]["CONTROL_never_switch"]
