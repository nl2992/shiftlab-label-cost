"""P2-38/39 harness: run oracle/diagnostic arms on the n5 synthetic worlds; adds pending labels and wealth at onset (n5_harness untouched)."""
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE / "competitors"))
import run_vs_sota as rv  # noqa: E402
from n5_harness import ALPHA, metrics  # noqa: E402
from n5_synth import World, generate, reversal_mask  # noqa: E402
from oracle_monitors import OracleMonitor, TracedVE3  # noqa: E402
from ve5 import VE5  # noqa: E402
from simulator import policy_rng, run_episode  # noqa: E402


def make(arm, w, rng):
    has = bool(reversal_mask(w).any()); onset = w.onset if has else None; p1 = 0.5 - w.adv / 2
    T, B = w.T, 200
    if arm == "VE3t":
        return TracedVE3(T, B, ALPHA, rng=rng, variant="V1", detector="eproc", window=None, ramp=True, name="VE3t")
    if arm in ("VE3_R120", "VE3_R160"):
        return TracedVE3(T, B, ALPHA, rng=rng, variant="V1", detector="eproc", window=None, ramp=True, reserve=int(arm[-3:]), name=arm)
    if arm == "VE4":
        from monitoring_baselines import ReversalAdaptiveStop
        return ReversalAdaptiveStop(T, B, ALPHA, rng=rng, variant="V1", detector="eproc", window=None, ramp=True, reserve=80, theta_hi=0.30, n0_r=4.0, name="VE3b")
    if arm == "VE5":
        return VE5(T, B, ALPHA, rng=rng)
    if arm == "VE5b":
        return VE5(T, B, ALPHA, rng=rng, start=3.0, full=30.0, name="VE5b")
    if arm == "VE5b_CW":
        from ve5_cw import VE5CW
        return VE5CW(T, B, ALPHA, rng=rng, start=3.0, full=30.0, name="VE5b_CW", delay=24)
    if arm == "VE6":
        from ve6 import VE6
        return VE6(T, B, ALPHA, rng=rng, name="VE6", c_q=0.10, c_s=5.0, delay=24)
    if arm in ("Periodic", "DISCERNmon", "Windowed", "DECuSum"):
        import qcd_baselines as Q
        return {"Periodic": Q.periodic, "DISCERNmon": Q.discern_monitor, "Windowed": Q.windowed, "DECuSum": Q.DECuSum}[arm](T, B, ALPHA, rng=rng)
    if arm == "O_onset":
        return OracleMonitor(T, B, ALPHA, rng=rng, kind="onset", t0=onset)
    if arm == "O_strength":
        return OracleMonitor(T, B, ALPHA, rng=rng, kind="strength", t0=onset, p1=p1)
    if arm == "O_alloc":
        return OracleMonitor(T, B, ALPHA, rng=rng, kind="alloc", reversal=has)
    raise ValueError(arm)


def run_world(arm, w, seed, delay=24, price=0.10, switch=5.0, budget=200):
    if arm == "VE3t_d1":      # zero-delay counterfactual: same policy, labels released after 1 event
        arm, delay = "VE3t", 1
    l = generate(w, seed)
    preds, labels = rv.build_stream(l, "zeros", np.random.default_rng(0))
    pol = make(arm, w, policy_rng(7919, seed, "VE3" if arm in ("VE3t", "VE3_R120", "VE3_R160") else ("VE3b" if arm == "VE4" else ("VE5b" if arm in ("VE5b_CW", "VE6") else ("VE3" if arm in ("Periodic", "DISCERNmon", "Windowed", "DECuSum") else arm)))))  # same rng stream as VE3: paired
    res = run_episode(pol, model_predictions=preds, labels=labels, delay=delay, budget=budget, label_price=price, switch_cost=switch, trace=True)
    assert res.requested_labels <= budget
    m = metrics(res, w, price, switch, budget)
    if m["has_reversal"]:
        on = w.onset
        m["pending_at_onset"] = int(sum(1 for r in res.records[max(on - delay, 0):on] if r.get("requested")))
        tr = getattr(pol, "wealth_trace", None)
        if tr:
            k = [e for e in tr if e < on]
            m["logw_at_onset"] = float(tr[max(k)]) if k else 0.0
    return m
