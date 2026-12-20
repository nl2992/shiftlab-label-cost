from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pytest

SOTA = Path(__file__).resolve().parents[2] / "scripts/promising_directions/sota"
sys.path.insert(0, str(SOTA))
import baseline_registry as br  # noqa: E402
import common_evaluator as ce  # noqa: E402


def test_registry_is_consistent_and_covers_the_suite():
    assert br.validate() == []
    suite = {p.name for p in ce.build_suite(200, 20, 5.0, 0.05, 0.05, 0.0, 0.05, 10, 0, 0, with_controls=True)}
    suite -= {"CONTROL_never_switch"}  # a control, deliberately outside the registry
    assert suite == set(br.BY_SUITE_NAME), suite ^ set(br.BY_SUITE_NAME)
    assert br.BY_SUITE_NAME["P7s_settled"].key == "p7s"
    assert "P7s_settled" not in br.primary_comparators()
    assert set(br.primary_comparators()) == {"gated_deployment", "discern_literal"}
    assert br.BY_KEY["xu_acquisition"].author_code == "unverified"


def test_family_mapping_and_cluster_interval():
    assert ce.family_of("elec_MT_002") == "electricity" and ce.family_of("air_Dingling") == "air_quality"
    assert ce.family_of("rialto") == "rialto"
    rng = np.random.default_rng(0)
    d = {"rialto": -np.ones(6), "metro": -np.ones(6), "elec_MT_002": -np.ones(6), "elec_MT_010": -np.ones(6)}
    m, lo, hi, nd, nf = ce.cluster_bootstrap(d, rng, n_boot=200)
    assert (m, lo, hi, nd, nf) == (-1.0, -1.0, -1.0, 4, 3)
    one_family = {"elec_MT_002": np.arange(5.0), "elec_MT_010": np.arange(5.0)}
    assert np.isnan(ce.cluster_bootstrap(one_family, rng, n_boot=50)[1])


def test_holm_and_pairing_guard():
    adj = ce.holm({"a": 0.01, "b": 0.04, "c": 0.03})
    assert adj == pytest.approx({"a": 0.03, "c": 0.06, "b": 0.06})
    with pytest.raises(ValueError):
        ce.paired_difference({"x": np.zeros((2, 3))}, {"y": np.zeros((3, 3))}, "x", "y")


def test_run_dataset_matches_existing_runner_and_is_deterministic():
    rng = np.random.default_rng(1)
    losses = np.stack([(rng.random((200, 2)) < [0.3, 0.2]).astype(int) for _ in range(2)])
    kw = dict(budget=20, cq=0.05, cs=5.0, alpha=0.05, eps=0.0, p_min=0.05, n_seeds=2, delay=10, with_controls=False)
    c1, _, p1 = ce.run_dataset("toy", losses, **kw)
    c2, _, _ = ce.run_dataset("toy", losses, **kw)
    assert p1 == [] and set(c1) == set(br.BY_SUITE_NAME)
    for k in c1:
        assert np.array_equal(c1[k], c2[k])
