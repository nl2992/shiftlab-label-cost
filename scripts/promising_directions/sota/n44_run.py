"""P2-44 runner: python n44_run.py --seeds 100000:100100 --out runs/n44_dev.jsonl (resumable)"""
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
DELAY, PRICE, SWITCH = 24, 0.10, 5.0
RNG_NAME = {"VE4": "VE3b"}
CONFIGS = [("abs", T, 200) for T in (500, 1000, 2000, 5000, 10000)] + [("frac", T, int(round(0.1 * T))) for T in (500, 1000, 5000, 10000)]


def make(arm, T, B, rng, variant):
    R = 80 if variant == "abs" else int(round(0.4 * B))
    if arm == "VE5b": return VE5(T, B, 0.05, rng=rng, reserve=R, start=3.0, full=30.0, name="VE5b")
    if arm == "VE3": return ReversalAdaptiveStop(T, B, 0.05, rng=rng, variant="V1", detector="eproc", window=None, ramp=True, reserve=R, name="VE3")
    if arm == "VE4": return ReversalAdaptiveStop(T, B, 0.05, rng=rng, variant="V1", detector="eproc", window=None, ramp=True, reserve=R, theta_hi=0.30, n0_r=4.0, name="VE3b")
    if arm == "fr80_q05": return FrontReserveStop(T, B, 0.05, 0.0, rng=rng, reserve=R, q_mon=0.05)
    return h5.ARMS[arm](T, B, PRICE, SWITCH, DELAY, rng)


def task(a):
    var, T, B, kind, seed, arm = a
    w = World(T=T, onset=T // 2, adv=0.4, kind=kind); l = generate(w, seed)
    preds, labels = rv.build_stream(l, "zeros", np.random.default_rng(0))
    pol = make(arm, T, B, policy_rng(7919, seed, RNG_NAME.get(arm, arm)), var)
    res = run_episode(pol, model_predictions=preds, labels=labels, delay=DELAY, budget=B, label_price=PRICE, switch_cost=SWITCH, trace=True)
    assert res.requested_labels <= B
    m = h5.metrics(res, w, PRICE, SWITCH, B)
    return {"var": var, "T": T, "B": B, "kind": kind, "seed": seed, "arm": arm, **{k: m[k] for k in ("cost", "labels", "promoted", "detected", "unnecessary_rollbacks")}}


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--seeds", required=True); ap.add_argument("--out", type=Path, required=True); ap.add_argument("--workers", type=int, default=7)
    a = ap.parse_args(); s0, s1 = map(int, a.seeds.split(":"))
    done = set()
    if a.out.exists():
        done = {(r["var"], r["T"], r["B"], r["kind"], r["seed"], r["arm"]) for r in map(json.loads, filter(None, a.out.read_text().splitlines()))}
    tasks = [(v, T, B, k, s, m) for (v, T, B) in CONFIGS for k in ("step", "stable") for s in range(s0, s1) for m in ARMS if (v, T, B, k, s, m) not in done]
    tasks.sort(key=lambda x: -x[1])   # long horizons first
    print(len(tasks), "tasks", flush=True)
    with Pool(a.workers) as p, open(a.out, "a") as f:
        for r in p.imap_unordered(task, tasks, chunksize=4):
            f.write(json.dumps(r) + "\n"); f.flush()
