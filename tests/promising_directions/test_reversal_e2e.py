from __future__ import annotations

import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts/promising_directions"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import reversal_e2e as e2e  # noqa: E402
from test_reversal_harness import N, T, synthetic  # noqa: E402


def test_e2e_arms_and_stream_fixed_by_reference_arm():
    arms = e2e.e2e_arms()
    assert arms["P7s_headline"].use_hopeless is True and arms["P7s_global"].alpha_schedule == "basel"
    assert arms["P7s_stop_at_verdict"].post_mode == "stop"
    l0, l1 = synthetic()
    u = np.random.default_rng(5).random((T, N))
    cells = e2e.run_episode_e2e(l0, l1, u, 10, [1, 2, 3], rhos=(0.5,), phis=(1.0,))
    c = cells["0.5"]
    assert c["exclusions"]["n_eligible"] > 0
    a = c["phi"]["1.0"]["arms"]
    assert set(a) == set(arms)
    assert a["P7s_stop_at_verdict"]["detected"] == 0.0
    assert a["P3b"]["promoted"] > 0.9
    # global spending cannot promote earlier than the per-segment arm with the same pacing
    assert a["P7s_global_p3b_pacing"]["promoted_before_onset"] <= a["P3b"]["promoted_before_onset"] + 1e-12
