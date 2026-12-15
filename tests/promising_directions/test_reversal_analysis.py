from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts/promising_directions"))
import reversal_analysis as ra  # noqa: E402


def test_pi_star_cases():
    assert ra.pi_star(5.0, 1.0) == 0.0  # monitoring never loses without reversal
    assert ra.pi_star(-1.0, -2.0) is None  # never pays
    assert ra.pi_star(3.0, -1.0) == pytest.approx(0.25)  # -(-1) / (3 - (-1))
    assert ra.pi_star(-0.5, -0.2) is None
    v = lambda pi: pi * 3.0 + (1 - pi) * (-1.0)  # noqa: E731
    assert v(ra.pi_star(3.0, -1.0)) == pytest.approx(0.0)


def cell(det, j, labels=50.0):
    m = {k: 0.0 for k in ra.METRICS}
    m.update({"detected": det, "J": j, "labels": labels, "loss": j - 0.05 * labels - 5.0, "switches": 1.0})
    return m


def row(ep, n_elig=30, dj=2.0):
    arms = {"stop": cell(0.0, 100.0, 0.0), "P3b": cell(0.9, 100.0 - dj, 80.0), "P7s": cell(0.4, 99.0, 40.0), "fixed_0.05": cell(0.5, 99.5, 45.0)}
    ctl = {"stop": cell(0.0, 100.0, 0.0), "P3b": cell(0.0, 103.0, 80.0), "P7s": cell(0.0, 101.0, 40.0), "fixed_0.05": cell(0.0, 101.0, 45.0)}
    return {"stream": "x", "episode": ep, "cells": {"0.5": {"exclusions": {"n_eligible": n_elig}, "control": ctl,
            "phi": {"0.8": {"arms": arms}}}}}


def test_analysis_runs_and_applies_min_eligible_rule():
    rows = [row(i) for i in range(0, 8, 2)] + [row(9, n_elig=3)]
    res = ra.analyse(rows, cq_axis=(0.05,))
    assert res["coverage"]["x"]["0.5"]["episodes_used"] == 4 and res["coverage"]["x"]["0.5"]["episodes_total"] == 5
    c = res["contrasts"]["detected: P7s - P3b"]["x"]
    assert c["mean"] == pytest.approx(-0.5) and c["n_episodes"] == 4
    v = res["value"]["x"]["0.5"]["0.8"]["P3b"]["0.05"]
    # J re-priced from loss + cq*labels + cs*switches: stop 100 - arm ... (value reproduces J_stop - J_arm)
    assert v["V_rev"] == pytest.approx(2.0, abs=1e-9) and v["V_norev"] == pytest.approx(-3.0, abs=1e-9)
    assert v["pi_star"] == pytest.approx(3.0 / 5.0)
