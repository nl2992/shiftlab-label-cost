import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts/promising_directions/ijcai27"))
import bench_core as bc  # noqa: E402


def test_world_deterministic_and_onset_consistent():
    for proc in bc.PROCESSES:
        sp = bc.Spec(process=proc, pi=1.0 if proc != "stable" else 0.0, T=800)
        a, b = bc.make_world(sp, 5), bc.make_world(sp, 5)
        assert (a.l == b.l).all() and a.onset_step == b.onset_step
        assert (a.onset_step is None) == (proc == "stable") or proc == "markov"
        if a.onset_step is not None:
            assert a.reversed_steps[a.onset_step]
            assert not a.reversed_steps[:a.onset_step].any()
            assert a.onset_event is not None and a.l[a.onset_event].sum() == 1


def test_stable_world_has_no_reversal_and_prevalence_matches_pi():
    sp = bc.Spec(process="uniform", pi=0.3, T=400)
    rev = np.mean([bc.make_world(sp, s).onset_step is not None for s in range(600)])
    assert abs(rev - 0.3) < 0.06


def test_dependence_preserves_marginal_loss_rate():
    base = bc.Spec(process="stable", T=4000, persist=None)
    dep = bc.Spec(process="stable", T=4000, persist=0.95)
    m0 = np.mean([bc.make_world(base, s).l[:, 1].sum() / bc.make_world(base, s).l.sum() for s in range(30)])
    m1 = np.mean([bc.make_world(dep, s).l[:, 1].sum() / bc.make_world(dep, s).l.sum() for s in range(30)])
    assert abs(m0 - m1) < 0.03


def test_analytic_ordering_and_arm_smoke():
    sp = bc.Spec(process="immediate", pi=1.0, p1=0.15, T=800, delay=6, budget=120)
    rows = bc.run_world_arms((sp, 3, ("VE5b", "NativeDECuSum", "FixedRate"), 100, 3.0))
    by = {r["arm"]: r for r in rows}
    assert by["OracleOnset"]["cost"] <= by["Stop"]["cost"]
    for a in ("VE5b", "NativeDECuSum", "FixedRate"):
        assert by[a]["labels"] <= sp.budget and by[a]["cost"] >= 0


def test_ablation_arms_build_and_run():
    sp = bc.Spec(process="immediate", pi=1.0, T=500, delay=6, budget=120)
    for ab in bc.VE5B_ABLATIONS:
        r = bc.run_arm("VE5b-" + ab, sp, 1)
        assert r["labels"] <= sp.budget


def test_wilson_and_bootstrap_cover_point_estimate():
    lo, hi = bc.wilson(5, 100); assert lo < 0.05 < hi
    x = np.random.default_rng(0).normal(2, 1, 400); lo, hi = bc.boot_ci(x); assert lo < x.mean() < hi
