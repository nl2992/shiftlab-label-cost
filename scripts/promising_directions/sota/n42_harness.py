"""P2-42 regime-map harness: variable T, B, delay, price; new file, n5_harness untouched."""
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE / "competitors"))
import n5_harness as h5  # noqa: E402
import run_vs_sota as rv  # noqa: E402
from monitoring_baselines import FrontReserveStop, ReversalAdaptiveStop  # noqa: E402
from n5_synth import World, generate  # noqa: E402
from simulator import policy_rng, run_episode  # noqa: E402

ALPHA = 0.05
POLICIES = ["VE3", "VE4", "fr_q05", "P7s_native", "P3b_ungated", "P7s_stop", "discern_literal"]


def make(arm, T, B, cq, cs, delay, rng):
    R = int(round(0.4 * B))
    if arm == "VE3":
        return ReversalAdaptiveStop(T, B, ALPHA, rng=rng, variant="V1", detector="eproc", window=None, ramp=True, reserve=R, name="VE3")
    if arm == "VE4":
        return ReversalAdaptiveStop(T, B, ALPHA, rng=rng, variant="V1", detector="eproc", window=None, ramp=True, reserve=R, theta_hi=0.30, n0_r=4.0, name="VE4")
    if arm == "fr_q05":
        return FrontReserveStop(T, B, ALPHA, 0.0, rng=rng, reserve=R, q_mon=0.05)
    return h5.ARMS[arm](T, B, cq, cs, delay, rng)


def run(arm, w, seed, delay, price, switch, budget):
    l = generate(w, seed)
    preds, labels = rv.build_stream(l, "zeros", np.random.default_rng(0))
    pol = make(arm, w.T, budget, price, switch, delay, policy_rng(7919, seed, "VE3b" if arm == "VE4" else ("fr80_q05" if arm == "fr_q05" else arm)))
    res = run_episode(pol, model_predictions=preds, labels=labels, delay=delay, budget=budget, label_price=price, switch_cost=switch, trace=True)
    assert res.requested_labels <= budget
    return h5.metrics(res, w, price, switch, budget)
