"""P2-45 runner. Modes: sel (even episodes, seeds 0:20, 9 candidates) or eval (odd episodes, seeds 8000:8050, arms listed).
python n45_run.py --mode sel --out runs/n45_sel.jsonl ; python n45_run.py --mode eval --choices P2_45_FOLD_CHOICES.json --out runs/n45_eval.jsonl"""
import argparse, json, sys
from multiprocessing import Pool
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE / "competitors")); sys.path.insert(0, str(HERE.parent))
import run_vs_sota as rv  # noqa: E402
from n5_harness import ARMS  # noqa: E402
from real_datasets import DELAYS, LOSSES, STREAMS  # noqa: E402
from simulator import policy_rng, run_episode  # noqa: E402
from ve5 import VE5  # noqa: E402

T0, B, PRICE, SWITCH = 1000, 200, 0.05, 5.0
FAMILY = {s: ("air_beijing" if s.startswith("air_") and s != "air_quality_co" else "elec" if s.startswith("elec_MT_") else s) for s in STREAMS}
GRID = [(p, s) for p in (0.2, 0.3, 0.4) for s in (2.0, 3.0, 5.0)]


def make(arm, T, delay, rng):
    if arm.startswith("VE5_"):
        _, p, s = arm.split("_"); return VE5(T, B, 0.05, rng=rng, p1_ref=float(p), start=float(s), full=30.0, name=arm)
    return ARMS[arm](T, B, PRICE, SWITCH, delay, rng)


def task(a):
    name, ep, kind, losses, delay, seed, arm = a
    preds, labels = rv.build_stream(losses, "zeros", np.random.default_rng(0))
    pol = make(arm, losses.shape[0], delay, policy_rng(7919, seed, arm))
    res = run_episode(pol, model_predictions=preds, labels=labels, delay=delay, budget=B, label_price=PRICE, switch_cost=SWITCH, trace=True)
    assert res.requested_labels <= B
    dep = np.array([r["deployed_model"] for r in res.records]); rb = np.flatnonzero((dep[1:] == 0) & (dep[:-1] == 1)) + 1
    return {"stream": name, "family": FAMILY[name], "episode": ep, "kind": kind, "seed": seed, "arm": arm, "cost": float(res.net_cost), "labels": int(res.requested_labels),
            "detected": bool((rb >= T0).any()) if kind == "spliced" else False, "false_rb": int((rb < T0).sum()) if kind == "spliced" else int(len(rb))}


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--mode", required=True); ap.add_argument("--out", type=Path, required=True); ap.add_argument("--choices", type=Path); a = ap.parse_args()
    parity, seeds = (0, range(0, 20)) if a.mode == "sel" else (1, range(8000, 8050))
    ch = json.loads(a.choices.read_text()) if a.choices else {}
    tasks = []
    for name in STREAMS:
        z = np.load(LOSSES / f"{name}.npz")
        arms = ["VE5_%s_%s" % g for g in GRID] if a.mode == "sel" else sorted({"VE5_%s_%s" % tuple(ch[FAMILY[name]]), "VE5_0.3_3.0", "VE3", "VE3b", "fr80_q05", "P7s_native"})
        for ep, (l0, l1) in enumerate(zip(z["l0"], z["l1"])):
            if ep % 2 != parity or l1[:T0].sum() >= l0[:T0].sum(): continue
            ctl = np.stack([l0, l1], 1).astype(float); spl = ctl.copy(); spl[T0:] = ctl[T0:, ::-1]
            for kind, L in (("spliced", spl), ("control", ctl)):
                for s in seeds:
                    for arm in arms: tasks.append((name, ep, kind, L, DELAYS[name], s, arm))
    print(len(tasks), "tasks", flush=True)
    with Pool(7) as p, open(a.out, "w") as f:
        for r in p.imap_unordered(task, tasks, chunksize=50): f.write(json.dumps(r) + "\n")
