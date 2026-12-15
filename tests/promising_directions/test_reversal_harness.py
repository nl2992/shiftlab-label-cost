"""B3: reversal harness mechanics on small synthetic streams."""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts/promising_directions"))
import reversal_harness as h  # noqa: E402

T, N = 800, 6


def synthetic(win=0.85, rho=0.45, seed=3):
    rng = np.random.default_rng(seed)
    dis = rng.random(T) < rho
    chal_right = rng.random(T) < win
    l0 = (dis & chal_right).astype(float)  # incumbent wrong when the challenger is right
    l1 = (dis & ~chal_right).astype(float)
    return l0, l1


def small_arms():
    arms = h.make_arms()
    return {k: arms[k] for k in ("P3b", "stop", "full", "fixed_0.05")}


def test_swap_preserves_disagreement_and_is_nested_and_post_onset_only():
    l0, l1 = synthetic()
    b0 = np.repeat(l0[:, None], N, 1)
    b1 = np.repeat(l1[:, None], N, 1)
    tau = np.array([300, 400, 500, 600, T, 350])
    uswap = np.random.default_rng(0).random((T, N))
    prev = None
    for phi in (0.0, 0.65, 0.8, 1.0):
        m0, m1 = h.swap_losses(b0, b1, tau, phi, uswap)
        assert np.array_equal(m0 != m1, b0 != b1)
        changed = (m0 != b0)
        for j, t0 in enumerate(tau):
            assert not changed[:t0, j].any()
        if phi == 0.0:
            assert not changed.any()
        if prev is not None:
            assert (prev <= changed).all()  # swaps at lower phi are a subset of swaps at higher phi
        prev = changed
    dis0 = (b0 != b1)[:, 0]
    assert prev[tau[0] :, 0][dis0[tau[0] :]].all()  # phi = 1 swaps every post-onset disagreement
    assert not prev[:, 4].any()  # tau = T: ineligible seed is never modified


def test_eligibility_rules():
    l0, l1 = synthetic(win=0.85)
    t_prom = np.array([100.0, np.nan, 700.0, 100.0, 100.0, 100.0])
    tau, elig, p_post, ex = h.eligibility(l0, l1, t_prom, 0.5)
    assert elig[0] and not elig[1] and not elig[2]  # not promoted; too late (T - 699 < 200)
    assert ex["n_not_promoted"] == 1 and ex["n_too_late"] == 1
    assert tau[0] == 100 + int(np.ceil(0.5 * (T - 100))) and tau[1] == T
    bad0, bad1 = synthetic(win=0.30)  # challenger never ahead after onset: not a reversal candidate
    _, elig2, _, ex2 = h.eligibility(bad0, bad1, t_prom, 0.5)
    assert not elig2.any() and ex2["n_not_reversible"] >= 1


@pytest.fixture(scope="module")
def cells():
    l0, l1 = synthetic()
    u = np.random.default_rng(11).random((T, N))
    return h.run_episode(l0, l1, u, delay=10, rng_key=[1, 2, 3], arms=small_arms(), rhos=(0.5,), phis=(0.8, 1.0))


def test_cell_structure_and_exclusion_accounting(cells):
    c = cells["0.5"]
    ex = c["exclusions"]
    assert ex["n_seeds"] == N and ex["n_eligible"] > 0
    assert ex["n_eligible"] + ex["n_not_promoted"] + ex["n_too_late"] + ex["n_not_reversible"] == N
    assert set(c["phi"]) == {"0.8", "1.0"}
    assert set(c["phi"]["1.0"]["arms"]) == set(small_arms())
    assert c["phi"]["1.0"]["p_post_after_swap_challenger_win"] < c["p_post_native_challenger_win"]


def test_stop_arm_never_detects_and_labelled_arms_detect_at_least_as_often(cells):
    for phi in ("0.8", "1.0"):
        arms = cells["0.5"]["phi"][phi]["arms"]
        assert arms["stop"]["detected"] == 0.0
        assert arms["stop"]["labels_post_promotion"] == 0.0
        assert arms["P3b"]["detected"] >= arms["stop"]["detected"]
        assert arms["fixed_0.05"]["detected"] >= arms["stop"]["detected"]


def test_full_reversal_is_detected_by_the_paced_arm_and_reduces_harm(cells):
    a = cells["0.5"]["phi"]["1.0"]["arms"]
    assert a["P3b"]["detected"] > 0.5
    assert a["P3b"]["excess_harm"] < a["stop"]["excess_harm"]
    assert a["P3b"]["delay"] < a["stop"]["delay"]


def test_full_sampling_spends_the_budget_before_the_reversal(cells):
    # "full" asks with probability 1 while budget remains, so on a 200-label budget it is exhausted
    # before a late onset and then cannot detect. This is a property of the arm as defined, not a bug.
    a = cells["0.5"]["phi"]["1.0"]["arms"]
    assert a["full"]["exhausted"] > a["P3b"]["exhausted"] - 1e-12
    assert a["full"]["labels_post_promotion"] >= a["P3b"]["labels_post_promotion"] - 1e-9


def test_control_has_no_intervention_and_shared_cost_identity(cells):
    ctl = cells["0.5"]["control"]
    for k, m in ctl.items():
        assert m["J"] == pytest.approx(m["loss"] + m["C_labels"] + m["C_switches"])
    assert ctl["stop"]["labels_post_promotion"] == 0.0
    # same pre-promotion labels in every arm, so differences in total labels are post-promotion only
    pre = {k: m["labels"] - m["labels_post_promotion"] for k, m in ctl.items()}
    assert max(pre.values()) - min(pre.values()) < 1e-9
