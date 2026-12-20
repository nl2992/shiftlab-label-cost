"""P2-43 runner: python n43_run.py --seeds 100000:100100 --out runs/n43_dev.jsonl (resumable)"""
import argparse, json, sys
from multiprocessing import Pool
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE / "competitors"))
import n5_harness as h5  # noqa: E402
import run_vs_sota as rv  # noqa: E402
from monitoring_baselines import FrontReserveStop, ReversalAdaptiveStop  # noqa: E402
from n5_synth import World, generate  # noqa: E402
from simulator import policy_rng, run_episode  # noqa: E402
from ve5 import VE5  # noqa: E402

ARMS = ["VE5b", "VE3", "VE4", "fr80_q05", "P7s_native", "P3b_ungated", "P7s_stop", "discern_literal"]
SCEN = ["S0", "S1", "S2", "S3", "S4", "S5", "S6"]
T, B, DELAY, PRICE, SWITCH = 2000, 200, 24, 0.10, 5.0
RNG_NAME = {"VE4": "VE3b", "VE5b": "VE5b"}


def world(scen, seed):
    r = np.random.default_rng(np.random.SeedSequence([int(seed), 43, SCEN.index(scen)]))
    adv = float(r.choice([0.2, 0.3, 0.4, 0.5, 0.6]))
    if scen == "S0": return World(kind="stable")
    if scen == "S1": return World(kind="step", adv=adv, onset=int(r.integers(200, 1601)))
    if scen == "S2": return World(kind="step", adv=adv, onset=int(r.integers(200, 601)))
    if scen == "S3": return World(kind="step", adv=adv, onset=int(r.integers(1400, 1701)))
    if scen == "S4": return World(kind="recurring", adv=adv, onset=int(r.integers(300, 701)), window=100, gap=300)
    if scen == "S5": return World(kind="gradual", adv=adv, onset=int(r.integers(200, 1401)), ramp=300)
    if scen == "S6": return World(kind="step", adv=adv, onset=int(r.integers(300, 1201)), duration=300)


def make(arm, rng):
    if arm == "VE5b": return VE5(T, B, 0.05, rng=rng, start=3.0, full=30.0, name="VE5b")
    if arm == "VE3": return ReversalAdaptiveStop(T, B, 0.05, rng=rng, variant="V1", detector="eproc", window=None, ramp=True, reserve=80, name="VE3")
    if arm == "VE4": return ReversalAdaptiveStop(T, B, 0.05, rng=rng, variant="V1", detector="eproc", window=None, ramp=True, reserve=80, theta_hi=0.30, n0_r=4.0, name="VE3b")
    return h5.ARMS[arm](T, B, PRICE, SWITCH, DELAY, rng)


def task(a):
    scen, seed, arm = a
    w = world(scen, seed); l = generate(w, seed)
    preds, labels = rv.build_stream(l, "zeros", np.random.default_rng(0))
    pol = make(arm, policy_rng(7919, seed, RNG_NAME.get(arm, arm)))
    res = run_episode(pol, model_predictions=preds, labels=labels, delay=DELAY, budget=B, label_price=PRICE, switch_cost=SWITCH, trace=True)
    assert res.requested_labels <= B
    m = h5.metrics(res, w, PRICE, SWITCH, B)
    return {"scen": scen, "seed": seed, "arm": arm, "adv": w.adv, "onset": w.onset, **{k: m[k] for k in ("cost", "labels", "promoted", "detected", "unnecessary_rollbacks", "has_reversal")}}


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--seeds", required=True); ap.add_argument("--out", type=Path, required=True); ap.add_argument("--workers", type=int, default=7)
    a = ap.parse_args(); s0, s1 = map(int, a.seeds.split(":"))
    done = set()
    if a.out.exists():
        done = {(r["scen"], r["seed"], r["arm"]) for r in map(json.loads, filter(None, a.out.read_text().splitlines()))}
    tasks = [(c, s, m) for c in SCEN for s in range(s0, s1) for m in ARMS if (c, s, m) not in done]
    print(len(tasks), "tasks", flush=True)
    with Pool(a.workers) as p, open(a.out, "a") as f:
        for r in p.imap_unordered(task, tasks, chunksize=8):
            f.write(json.dumps(r) + "\n"); f.flush()
