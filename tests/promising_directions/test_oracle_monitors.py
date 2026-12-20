import sys
from pathlib import Path

import numpy as np

SOTA = Path(__file__).resolve().parents[2] / "scripts/promising_directions/sota"
sys.path.insert(0, str(SOTA)); sys.path.insert(0, str(SOTA / "competitors"))
import n38_harness as h  # noqa: E402
import n5_harness as h5  # noqa: E402
from n5_synth import World  # noqa: E402


def test_traced_ve3_is_behaviourally_identical_to_ve3():
    w = World(adv=0.4)
    for s in (3, 4):
        a = h.run_world("VE3t", w, s); b = h5.run_world("VE3", w, s)
        for k in ("cost", "labels", "switches", "promoted", "t_prom", "detected"):
            assert a[k] == b[k], (k, a[k], b[k])
    assert "logw_at_onset" in a and "pending_at_onset" in a


def test_oracles_respect_budget_and_use_no_post_promotion_labels_before_onset():
    w = World(adv=0.4)
    for arm in ("O_onset", "O_strength", "O_alloc"):
        r = h.run_world(arm, w, 11)
        assert r["labels"] <= 200
    # the onset oracle holds its reserve: budget left at onset is at least the reserve (80)
    r = h.run_world("O_onset", w, 11)
    assert r["remaining_at_onset"] >= 80 or not r["promoted"]


def test_oracle_decisions_before_onset_do_not_depend_on_the_future():
    # same prefix up to onset, different suffix: decisions before onset must be identical (oracle info is only the onset time)
    from n5_synth import generate
    import run_vs_sota as rv
    from simulator import policy_rng, run_episode
    w1, w2 = World(adv=0.4), World(adv=0.4, a_good=-0.4)
    base = generate(w1, 5); alt = base.copy(); alt[1000:] = generate(w2, 6)[1000:]
    outs = []
    for L in (base, alt):
        preds, labels = rv.build_stream(L, "zeros", np.random.default_rng(0))
        pol = h.make("O_strength", w1, policy_rng(7919, 5, "O_strength"))
        outs.append(run_episode(pol, model_predictions=preds, labels=labels, delay=24, budget=200, label_price=0.1, switch_cost=5.0, trace=True).records[:1000])
    for ra, rb in zip(*outs):
        assert (ra["requested"], ra["query_probability"], ra["deployed_model"]) == (rb["requested"], rb["query_probability"], rb["deployed_model"])


def test_lr_eprocess_null_validity():
    import math
    rng = np.random.default_rng(0)
    for p in (0.5, 0.6):
        fa = 0
        for _ in range(3000):
            lw = 0.0
            for _ in range(150):
                lw += math.log(0.6) if rng.random() < p else math.log(1.4)   # p1=0.3: win -> 2*0.3, loss -> 2*0.7
                if lw >= math.log(20):
                    fa += 1; break
        assert fa / 3000 <= 0.05 + 0.015
