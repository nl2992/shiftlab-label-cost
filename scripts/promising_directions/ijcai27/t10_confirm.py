"""T10 final synthetic confirmation (fixed-promotion comparison), frozen by T10_PREREGISTRATION.md before the run. Seeds 147000-147499 (500 worlds per scenario and arm).
Usage: t10_confirm.py out.jsonl.gz [n_worlds] [first_seed]   (a smoke run on development seeds uses first_seed 140000 and a handful of worlds)."""
import gzip
import json
import sys
from dataclasses import replace
from multiprocessing import Pool
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
SOTA = ROOT / "scripts/promising_directions/sota"
sys.path.insert(0, str(SOTA)); sys.path.insert(0, str(SOTA / "competitors")); sys.path.insert(0, str(Path(__file__).resolve().parent))
import run_vs_sota as rv  # noqa: E402
from n5_harness import ALPHA, ARMS as N5ARMS  # noqa: E402
from n5_synth import World, generate, reversal_mask  # noqa: E402
from simulator import policy_rng, run_episode  # noqa: E402
from monitoring_baselines import ReversalAdaptiveStop  # noqa: E402
from oracle_monitors import OracleMonitor  # noqa: E402
from ve5 import VE5  # noqa: E402
from ve6 import VE6  # noqa: E402
import qcd_baselines as Q  # noqa: E402
import native_decusum as N  # noqa: E402

DELAY, PRICE, SWITCH = 24, 0.10, 5.0
SCEN = {
    "S01_stable": (dict(kind="stable", adv=0.4), 200),
    "S02_weak_persistent": (dict(kind="step", adv=0.2, onset=1000), 200),
    "S03_strong_early": (dict(kind="step", adv=0.4, onset=500), 200),
    "S04_strong_middle": (dict(kind="step", adv=0.4, onset=1000), 200),
    "S05_strong_late": (dict(kind="step", adv=0.4, onset=1500), 200),
    "S06_gradual": (dict(kind="gradual", adv=0.4, onset=1000, ramp=300), 200),
    "S07_temporary_recovery": (dict(kind="step", adv=0.4, onset=1000, duration=300), 200),
    "S08_multiple_reversals": (dict(kind="recurring", adv=0.4, onset=500, window=100, gap=300), 200),
    "S09_uncertain_onset": (dict(kind="step", adv=0.4, onset=-1), 200),            # onset drawn per world uniformly from 500..1500
    "S10_long_fixed_budget": (dict(T=10000, kind="step", adv=0.4, onset=5000), 200),
    "S11_long_proportional_budget": (dict(T=10000, kind="step", adv=0.4, onset=5000), 1000),
}
ARMS = ("Stop", "DISCERN_literal", "DISCERNmon", "Periodic", "Windowed", "DECuSum", "NativeDECuSum", "VE3", "VE4", "VE5b", "VE6", "O_onset")
NATIVE_H = 6.0


class StopAtVerdict(ReversalAdaptiveStop):
    """Same promotion as the VE arms; after the verdict it never labels and never rolls back."""
    def _fire(self, verdict, ref):
        was_pre = self.phase == "pre"
        n = self.acq.n_disagree
        super()._fire(verdict, ref)
        if was_pre and self.phase == "post":
            class _Off:
                p_min = 1e-6
                n_disagree = n
                def propensity(self, t, remaining, disagree): return 1e-6 if disagree else 0.0
                def note_event(self, disagree): self.n_disagree += int(disagree)
            self.acq = _Off()

    def _check(self):
        return super()._check() if self.phase == "pre" else ""


def world_for(scn, seed):
    kw, B = SCEN[scn]
    kw = dict(kw)
    if kw.get("onset") == -1:
        kw["onset"] = int(np.random.default_rng(np.random.SeedSequence([seed, 0x10])).integers(500, 1501))
    return World(**kw), B


def build(arm, w, B, rng, has, onset):
    T = w.T
    if arm == "Stop":
        return StopAtVerdict(T, B, ALPHA, rng=rng, variant="V1", detector="eproc", window=None, ramp=False, reserve=80, name="Stop")
    if arm == "DISCERN_literal":
        return N5ARMS["discern_literal"](T, B, PRICE, SWITCH, DELAY, rng)
    if arm == "DISCERNmon":
        return Q.discern_monitor(T, B, ALPHA, rng=rng)
    if arm == "Periodic":
        return Q.periodic(T, B, ALPHA, rng=rng)
    if arm == "Windowed":
        return Q.windowed(T, B, ALPHA, rng=rng)
    if arm == "DECuSum":
        return Q.DECuSum(T, B, ALPHA, rng=rng)
    if arm == "NativeDECuSum":
        return N.NativeDECuSum(T, B, ALPHA, rng=rng, h=NATIVE_H)
    if arm == "VE3":
        return ReversalAdaptiveStop(T, B, ALPHA, rng=rng, variant="V1", detector="eproc", window=None, ramp=True, reserve=80, name="VE3")
    if arm == "VE4":
        return ReversalAdaptiveStop(T, B, ALPHA, rng=rng, variant="V1", detector="eproc", window=None, ramp=True, reserve=80, theta_hi=0.30, n0_r=4.0, name="VE4")
    if arm == "VE5b":
        return VE5(T, B, ALPHA, rng=rng, start=3.0, full=30.0, name="VE5b")
    if arm == "VE6":
        return VE6(T, B, ALPHA, rng=rng, name="VE6", c_q=PRICE, c_s=SWITCH, delay=DELAY)
    if arm == "O_onset":
        return OracleMonitor(T, B, ALPHA, rng=rng, kind="onset", t0=onset if has else None)
    raise ValueError(arm)


def run_one(a):
    scn, arm, seed = a
    w, B = world_for(scn, seed)
    has = bool(reversal_mask(w).any()); onset = int(np.flatnonzero(reversal_mask(w))[0]) if has else -1
    l = generate(w, seed)
    preds, labels = rv.build_stream(l, "zeros", np.random.default_rng(0))
    pol = build(arm, w, B, policy_rng(7919, seed, arm), has, onset)
    res = run_episode(pol, model_predictions=preds, labels=labels, delay=DELAY, budget=B, label_price=PRICE, switch_cost=SWITCH, trace=True)
    rec = res.records
    dep = np.array([r["deployed_model"] for r in rec], dtype=int)
    req = np.array([r["requested"] for r in rec], dtype=int)
    prom = np.flatnonzero(dep == 1); t_prom = int(prom[0]) if len(prom) else -1
    rb = np.flatnonzero((dep[1:] == 0) & (dep[:-1] == 1)) + 1
    mask = reversal_mask(w)
    det = has and t_prom >= 0 and bool((rb >= onset).any())
    t_rb = int(rb[rb >= onset][0]) if det else None
    return dict(scn=scn, arm=arm, seed=seed, cost=res.net_cost, pred_loss=res.prediction_loss, labels=int(res.requested_labels),
                post_labels=int(req[t_prom:].sum()) if t_prom >= 0 else 0, switches=int(res.deployment_switches), promoted=t_prom >= 0, t_prom=t_prom,
                has_reversal=has, onset=onset, detected=bool(det), detect_delay=(t_rb - onset) if det else None,
                unnecessary_rb=int((~mask[rb]).sum()) if len(rb) else 0, rollbacks=int(len(rb)), exhausted=bool(rec[-1]["budget_remaining"] <= 0), T=w.T, B=B)


if __name__ == "__main__":
    out = sys.argv[1]; n = int(sys.argv[2]) if len(sys.argv) > 2 else 500; s0 = int(sys.argv[3]) if len(sys.argv) > 3 else 147000
    tasks = [(s, a, seed) for s in SCEN for a in ARMS for seed in range(s0, s0 + n)]
    with Pool(9) as p, gzip.open(out, "wt") as f:
        for r in p.imap_unordered(run_one, tasks, chunksize=20):
            f.write(json.dumps(r) + "\n")
