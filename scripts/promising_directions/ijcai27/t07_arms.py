"""T07: registered VE arms against the DP benchmark on the same stylised worlds (DP_PROTOCOL.md section 4).

World: T = 2000 events with exactly H = 500 disagreement events (rho 0.25) at random positions; promotion forced at event 0 with budget 120 remaining
(the inherited post-promotion budget of the realistic DP tier); label delay 24 events (arms) -- the DP values are zero-delay, so they are optimistic bounds.
Per disagreement the challenger loses w.p. q0 before onset and 1 - p1 after. Onset: with probability pi a reversal starts at disagreement step k from the
truncated geometric hazard h = 1 - (1-pi)^(1/H) used by the DP (inversion sampling), otherwise none. Prices c_q 0.10, c_s 5. Seeds 148000 + i.
Arms: VE3 (ramp), VE4, VE5b, VE6, Periodic, DISCERNmon, DECuSum through `run_episode`; onset oracle through OracleMonitor(kind='onset'); analytic arms
stop (never roll back), label-free (blind rollback at the DP's best step), and B5 (roll back exactly at onset, no labels) on the same realised losses.
Output: docs/promising_directions/ijcai27/T07_ARMS.jsonl (one row per world and arm)."""
import json
import math
import sys
from multiprocessing import Pool
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
SOTA = ROOT / "scripts/promising_directions/sota"
sys.path.insert(0, str(SOTA)); sys.path.insert(0, str(SOTA / "competitors"))
import run_vs_sota as rv  # noqa: E402
from simulator import policy_rng, run_episode  # noqa: E402
from monitoring_baselines import ReversalAdaptiveStop  # noqa: E402
from oracle_monitors import OracleMonitor  # noqa: E402
from ve5 import VE5  # noqa: E402
from ve6 import VE6  # noqa: E402
import qcd_baselines as Q  # noqa: E402

T, H, B, ALPHA, DELAY, CQ, CS, Q0 = 2000, 500, 120, 0.05, 24, 0.10, 5.0, 0.3
MU0 = 1.0 - 2.0 * Q0          # mean label difference of the stable challenger, what a promotion phase would have estimated
ARMS = ("VE3", "VE4", "VE5b", "VE6", "Periodic", "DISCERNmon", "DECuSum", "O_onset")


def make_world(pi, p1, seed):
    rng = np.random.default_rng(np.random.SeedSequence([seed, 0x07]))
    pos = np.sort(rng.choice(T, H, replace=False))                       # event index of each disagreement step
    h = 1.0 - (1.0 - pi) ** (1.0 / H) if pi < 1.0 else 1.0
    u = rng.random()
    k = None
    if u < pi:
        k = 0 if pi >= 1.0 else int(min(max(math.ceil(math.log(1.0 - u) / math.log(1.0 - h)) - 1, 0), H - 1))
    chall_loses = np.where(np.arange(H) >= (k if k is not None else H), rng.random(H) < 1.0 - p1, rng.random(H) < Q0)
    l = np.zeros((T, 2), dtype=int)
    l[pos[chall_loses], 1] = 1
    l[pos[~chall_loses], 0] = 1
    return l, k, (int(pos[k]) if k is not None else None), chall_loses


def build(arm, rng, t0):
    if arm == "VE3":
        p = ReversalAdaptiveStop(T, B, ALPHA, rng=rng, variant="V1", detector="eproc", window=None, ramp=True, reserve=80, name="VE3")
    elif arm == "VE4":
        p = ReversalAdaptiveStop(T, B, ALPHA, rng=rng, variant="V1", detector="eproc", window=None, ramp=True, reserve=80, theta_hi=0.30, n0_r=4.0, name="VE4")
    elif arm == "VE5b":
        p = VE5(T, B, ALPHA, rng=rng, start=3.0, full=30.0, name="VE5b")
    elif arm == "VE6":
        p = VE6(T, B, ALPHA, rng=rng, name="VE6", c_q=CQ, c_s=CS, delay=DELAY)
    elif arm == "Periodic":
        p = Q.periodic(T, B, ALPHA, rng=rng)
    elif arm == "DISCERNmon":
        p = Q.discern_monitor(T, B, ALPHA, rng=rng)
    elif arm == "DECuSum":
        p = Q.DECuSum(T, B, ALPHA, rng=rng)
    elif arm == "O_onset":
        p = OracleMonitor(T, B, ALPHA, rng=rng, kind="onset", t0=t0)
    else:
        raise ValueError(arm)
    p._mu0 = MU0 if hasattr(p, "_mu0") else None
    p._pre_s, p._pre_n = MU0 * 100.0, 100          # a promotion phase of 100 labelled disagreements at the true mean
    p._fire("safe", 0)                            # forced promotion at event 0
    p._mu0 = MU0
    return p


def run_arm(arm, pi, p1, i, seed0=148000):
    seed = seed0 + i
    l, k, t0, cl = make_world(pi, p1, seed)
    preds, labels = rv.build_stream(l, "zeros", np.random.default_rng(0))
    pol = build(arm, policy_rng(7919, seed, arm), t0)
    res = run_episode(pol, model_predictions=preds, labels=labels, delay=DELAY, budget=B, label_price=CQ, switch_cost=CS, initial_model=1, trace=True)
    dep = np.array([r["deployed_model"] for r in res.records])
    rb = np.flatnonzero(dep == 0)
    t_rb = int(rb[0]) if len(rb) else None
    return dict(arm=arm, pi=pi, p1=p1, i=i, k=k, t0=t0, cost=res.net_cost, labels=res.requested_labels, rolled=t_rb is not None, t_rb=t_rb,
                false_rb=bool(t_rb is not None and (t0 is None or t_rb < t0)), detect=bool(t_rb is not None and t0 is not None and t_rb >= t0))


def analytic(pi, p1, i, blind_k, seed0=148000):
    seed = seed0 + i
    l, k, t0, cl = make_world(pi, p1, seed)
    out = []
    ch = cl.astype(float)                                              # challenger loss per disagreement step
    inc = 1.0 - ch                                                     # the incumbent loses exactly when the challenger wins
    out.append(dict(arm="stop", pi=pi, p1=p1, i=i, k=k, cost=float(ch.sum()), labels=0))
    kb = int(blind_k)
    out.append(dict(arm="labelfree", pi=pi, p1=p1, i=i, k=k, cost=float(ch[:kb].sum() + (CS + inc[kb:].sum() if kb < H else 0.0)), labels=0))
    ko = k if k is not None else H
    out.append(dict(arm="B5_oracle", pi=pi, p1=p1, i=i, k=k, cost=float(ch[:ko].sum() + (CS + inc[ko:].sum() if k is not None else 0.0)), labels=0))
    return out


def job(a):
    pi, p1, i, blind_k = a
    rows = analytic(pi, p1, i, blind_k)
    for arm in ARMS:
        rows.append(run_arm(arm, pi, p1, i))
    return rows


if __name__ == "__main__":
    import itertools, time
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 500
    rt = {(r["pi"], r["p1"]): r["blind_k"] for r in (json.loads(l) for l in open(ROOT / "docs/promising_directions/ijcai27/T06_REALISTIC.jsonl")) if r["q0"] == 0.3}
    cells = list(itertools.product((0.05, 0.25, 0.5, 1.0), (0.15, 0.30, 0.40)))
    tasks = [(pi, p1, i, rt[(pi, p1)]) for pi, p1 in cells for i in range(N)]
    out = ROOT / ("docs/promising_directions/ijcai27/T07_ARMS.jsonl" if N >= 100 else "/private/tmp/claude-501/s/690479296460/scratchpad/t07_smoke.jsonl")
    t = time.time()
    with Pool(9) as p, open(out, "w") as f:
        for rows in p.imap_unordered(job, tasks, chunksize=2):
            for r in rows:
                f.write(json.dumps(r) + "\n")
    print("done", time.time() - t)
