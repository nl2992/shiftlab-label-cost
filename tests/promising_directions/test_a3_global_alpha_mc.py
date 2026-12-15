from __future__ import annotations

import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts/promising_directions"))
import a3_global_alpha_mc as a3  # noqa: E402


def series(T, switch_times):
    s = np.zeros(T + 1, dtype=np.int8)
    for t in switch_times:  # decision at t takes effect from t + 1
        s[t + 1 :] = 1 - s[t + 1 :]
    return s[:, None]


def test_switch_in_null_stretch_is_false():
    c = np.zeros(200)
    nsw, nf = a3.false_switch_stats(series(200, [100]), c, d=10)
    assert nsw[0] == 1 and nf[0] == 1


def test_switch_after_real_advantage_is_legit():
    c = np.zeros(200)
    c[50:] = 0.8  # model 1 better from event 50, deployed model is 0
    _, nf = a3.false_switch_stats(series(200, [100]), c, d=10)
    assert nf[0] == 0


def test_switch_whose_evidence_predates_the_advantage_is_false():
    c = np.zeros(200)
    c[95:] = 0.8  # the crossing at t=100 with d=10 only used events <= 90
    _, nf = a3.false_switch_stats(series(200, [100]), c, d=10)
    assert nf[0] == 1


def test_second_segment_uses_the_other_models_sign():
    c = np.zeros(300)
    c[50:150] = 0.8  # model 1 better: legit promotion at 100
    c[160:] = 0.8  # model 1 STILL better: rollback at 250 is false (deployed model 1 not worse)
    nsw, nf = a3.false_switch_stats(series(300, [100, 250]), c, d=10)
    assert nsw[0] == 2 and nf[0] == 1
    c2 = c.copy()
    c2[160:] = -0.8  # model 0 better in the second segment: rollback is legit
    _, nf2 = a3.false_switch_stats(series(300, [100, 250]), c2, d=10)
    assert nf2[0] == 0
