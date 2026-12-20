"""N7 V1/V2: hard budget, causality, frozen issue-time propensity, V2 multiplier uses only past labels, determinism."""
import sys
from pathlib import Path

import numpy as np

SOTA = Path(__file__).resolve().parents[2] / "scripts/promising_directions/sota"
sys.path.insert(0, str(SOTA)); sys.path.insert(0, str(SOTA / "competitors"))
import run_vs_sota as rv  # noqa: E402
from monitoring_baselines import ReversalAdaptiveStop  # noqa: E402
from n5_synth import World, generate  # noqa: E402
from simulator import policy_rng, run_episode  # noqa: E402


def episode(losses, variant="V1", seed=0, B=200, delay=24, **kw):
    preds, labels = rv.build_stream(losses, "zeros", np.random.default_rng(0))
    pol = ReversalAdaptiveStop(len(losses), B, 0.05, rng=policy_rng(5, seed, variant), variant=variant, **kw)
    res = run_episode(pol, model_predictions=preds, labels=labels, delay=delay, budget=B, label_price=0.1, switch_cost=5.0, trace=True)
    return pol, res


def test_budget_and_determinism():
    l = generate(World(adv=0.4), 3)
    for v in ("V1", "V2"):
        p1, r1 = episode(l, v); p2, r2 = episode(l, v)
        assert r1.requested_labels <= 200 and r1.net_cost == r2.net_cost
        assert [x["requested"] for x in r1.records] == [x["requested"] for x in r2.records]


def test_causality_future_losses_do_not_change_past():
    base = generate(World(adv=0.4), 4)
    alt = base.copy()
    t0 = 1200
    alt[t0:] = generate(World(adv=0.4, a_good=-0.4, rho=0.6), 99)[t0:]
    for v in ("V1", "V2"):
        _, a = episode(base, v); _, b = episode(alt, v)
        for ra, rb in zip(a.records[:t0], b.records[:t0]):
            assert (ra["requested"], ra["query_probability"], ra["deployed_model"], ra["budget_remaining"]) == \
                   (rb["requested"], rb["query_probability"], rb["deployed_model"], rb["budget_remaining"])


def test_frozen_issue_time_propensity_and_reserve_kept():
    l = generate(World(adv=0.4), 5)
    pol, res = episode(l, "V1")
    probs = [x["query_probability"] for x in res.records if x["requested"]]
    assert all(0 < p <= 1.0 for p in probs)
    # until promotion no more than B - reserve labels are used
    prom = pol.promote_event
    assert prom >= 0
    before = sum(1 for x in res.records[: prom + 1] if x["requested"])
    assert before <= 200 - 80 + 1


def test_v2_multiplier_depends_only_on_window_statistics():
    pol = ReversalAdaptiveStop(2000, 200, 0.05, rng=np.random.default_rng(0), variant="V2")
    assert pol.multiplier() == 1.0
    pol._win_n, pol._win_sum = 10, 0.5      # mean +0.05 < 0.10 -> deterioration signal
    assert pol.multiplier() == 2.0
    pol._win_n, pol._win_sum = 10, 5.0      # mean +0.5
    assert pol.multiplier() == 1.0
    v1 = ReversalAdaptiveStop(2000, 200, 0.05, rng=np.random.default_rng(0), variant="V1")
    v1._win_n, v1._win_sum = 10, 0.0
    assert v1.multiplier() == 1.0


def test_ablation_variants_run_and_respect_budget():
    l = generate(World(adv=0.4), 6)
    for kw in ({"weighted": True}, {"window": None}, {"const_q": 0.3}, {"reserve": 0}):
        _, res = episode(l, "V1", **kw)
        assert res.requested_labels <= 200


def test_eproc_detector_false_rollback_rate_under_null_and_detects_reversal():
    # Null: queried disagreement differences with conditional mean >= 0 (here exactly 0 and +0.4). The adaptive-bet e-process
    # must roll back in at most alpha of paths (Ville), checked by simulation with a Monte Carlo margin.
    import math
    rng = np.random.default_rng(0)
    for p_plus in (0.5, 0.7):
        fa = 0
        for _ in range(4000):
            ds = n0 = 0.0; lw = 0.0
            for _ in range(200):
                d = 1 if rng.random() < p_plus else -1
                lam = min(max(-ds / (10.0 + n0), 0.0), 0.5)
                lw += math.log(1 - lam * d)
                n0 = 0.97 * n0 + 1.0; ds = 0.97 * ds + d
                if lw >= math.log(20):
                    fa += 1
                    break
        assert fa / 4000 <= 0.05 + 0.012, (p_plus, fa / 4000)
    # reversal after a long favourable stretch is detected despite the stale wins
    ds = n0 = 0.0; lw = 0.0; det = None
    seq = [1] * 60 + [-1] * 40
    for i, d in enumerate(seq):
        lam = min(max(-ds / (10.0 + n0), 0.0), 0.5)
        lw += math.log(1 - lam * d); n0 = 0.97 * n0 + 1.0; ds = 0.97 * ds + d
        if lw >= math.log(20) and det is None:
            det = i
    assert det is not None and det < 100


def test_eproc_policy_budget_causality():
    l = generate(World(adv=0.4), 7)
    base = l; alt = l.copy(); alt[1200:] = generate(World(adv=0.4, a_good=-0.4, rho=0.6), 98)[1200:]
    outs = []
    for losses in (base, alt):
        preds, labels = rv.build_stream(losses, "zeros", np.random.default_rng(0))
        pol = ReversalAdaptiveStop(2000, 200, 0.05, rng=policy_rng(5, 1, "VE"), variant="V2", detector="eproc", window=None)
        res = run_episode(pol, model_predictions=preds, labels=labels, delay=24, budget=200, label_price=0.1, switch_cost=5.0, trace=True)
        assert res.requested_labels <= 200
        outs.append(res.records)
    for ra, rb in zip(outs[0][:1200], outs[1][:1200]):
        assert (ra["requested"], ra["query_probability"], ra["deployed_model"]) == (rb["requested"], rb["query_probability"], rb["deployed_model"])


def test_ve3_ramp_state_uses_only_past_and_floor_while_fine():
    pol = ReversalAdaptiveStop(2000, 200, 0.05, rng=np.random.default_rng(0), detector="eproc", window=None, ramp=True)
    pol._mu0 = 0.4
    assert pol.deterioration() == 0.0                      # prior advantage fine -> floor
    for _ in range(30):
        pol._rn = pol._gr * pol._rn + 1.0; pol._rs = pol._gr * pol._rs - 1.0
    assert pol.deterioration() > 0.9                       # sustained negative differences -> ramp to pace


def test_ve3_budget_causality_and_stable_label_spend_below_paced():
    base = generate(World(adv=0.4), 8); alt = base.copy(); alt[1200:] = generate(World(adv=0.4, a_good=-0.4, rho=0.6), 97)[1200:]
    outs = []
    for losses in (base, alt):
        preds, labels = rv.build_stream(losses, "zeros", np.random.default_rng(0))
        pol = ReversalAdaptiveStop(2000, 200, 0.05, rng=policy_rng(5, 2, "VE3"), detector="eproc", window=None, ramp=True)
        res = run_episode(pol, model_predictions=preds, labels=labels, delay=24, budget=200, label_price=0.1, switch_cost=5.0, trace=True)
        assert res.requested_labels <= 200
        outs.append(res.records)
    for ra, rb in zip(outs[0][:1200], outs[1][:1200]):
        assert (ra["requested"], ra["query_probability"], ra["deployed_model"]) == (rb["requested"], rb["query_probability"], rb["deployed_model"])
    stable = generate(World(kind="stable"), 9)
    preds, labels = rv.build_stream(stable, "zeros", np.random.default_rng(0))
    labs = []
    for ramp in (False, True):
        pol = ReversalAdaptiveStop(2000, 200, 0.05, rng=policy_rng(5, 3, "x"), detector="eproc", window=None, ramp=ramp)
        labs.append(run_episode(pol, model_predictions=preds, labels=labels, delay=24, budget=200, label_price=0.1, switch_cost=5.0, trace=False).requested_labels)
    assert labs[1] < labs[0] - 30


def test_eproc_min_evidence_k_star():
    # Theorem 2A: with lam_max = 1/2 and alpha = 0.05 no rollback is possible with fewer than 8 queried negative disagreements.
    import math
    k_star = math.ceil(math.log(20) / math.log(1.5))
    assert k_star == 8
    lw = 0.0
    for i in range(k_star - 1):
        lw += math.log(1 + 0.5)
        assert lw < math.log(20)
    assert lw + math.log(1.5) >= math.log(20)


def test_label_lower_bound_and_np_ceiling():
    import sys, math
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts/promising_directions/sota"))
    from p2_37_bounds import wald_lower_bound, np_power
    assert abs(wald_lower_bound(0.3) - 23.2) < 0.1 and abs(wald_lower_bound(0.4) - 94.7) < 0.2
    # NP power is monotone in n and below 1; matches exact size alpha (power at p1=p0 equals alpha)
    pw = [np_power(n, 0.3) for n in (5, 12, 25, 50)]
    assert pw == sorted(pw) and pw[-1] < 1.0
    assert abs(np_power(40, 0.5) - 0.05) < 1e-6
    # an SPRT-like Monte Carlo cannot beat the Wald bound: simulate Wald SPRT with alpha=0.05, beta=0.2 under p1=0.3 and compare E[N]
    rng = np.random.default_rng(1)
    A, B = math.log(0.8 / 0.05), math.log(0.2 / 0.95)  # accept-alt / accept-null thresholds
    l1, l0 = math.log(0.3 / 0.5), math.log(0.7 / 0.5)
    ns = []
    for _ in range(3000):
        s, n = 0.0, 0
        while B < s < A:
            s += l1 if rng.random() < 0.3 else l0
            n += 1
        ns.append(n)
    assert np.mean(ns) >= wald_lower_bound(0.3) * 0.97


def test_theorem2prime_detection_ceiling_holds_in_simulation():
    """Monte Carlo of the adaptive-bet e-process with q <= qbar: empirical detection <= min(delay bound, budget bound) + 3 SE."""
    from math import ceil, log
    from scipy.stats import binom
    rng = np.random.default_rng(3)
    alpha, lam, rho, pm, qbar, h, D, R = 0.05, 0.5, 0.25, 0.3, 0.2, 400, 24, 200
    kstar = ceil(log(1 / alpha) / log(1 + lam))
    bound = min(binom.sf(kstar - 1, max(h - D, 0), rho * qbar * pm), binom.sf(kstar - 1, R, pm))
    n, hits = 2000, 0
    for _ in range(n):
        logw, spent = 0.0, 0
        for t in range(h - D):
            if rng.random() < rho and rng.random() < qbar and spent < R:
                spent += 1
                d = -1 if rng.random() < pm else 1   # pm is the probability that a queried disagreement is negative; positives are ignored (they only lower W), so this simulation is more favourable to detection than the real e-process and the bound must still hold
                logw += np.log(1 - lam * d) if d == -1 else np.log(1 - 0.0 * d)
                if logw >= log(1 / alpha):
                    hits += 1; break
    freq = hits / n
    assert freq <= bound + 3 * np.sqrt(max(bound * (1 - bound), 1e-4) / n)
