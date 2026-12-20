"""P2-42 runner (resumable): python n42_run.py --seeds 100000:100100 --out runs/n42_dev.jsonl"""
import argparse, json, sys
from multiprocessing import Pool
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE / "competitors"))
from n42_harness import POLICIES, run  # noqa: E402
from n5_synth import World  # noqa: E402

CENTRAL = dict(adv=0.4, T=2000, B=200, delay=24, price=0.10)
SWEEPS = {"adv": [0.05, 0.1, 0.2, 0.4, 0.6], "T": [250, 500, 1000, 2000], "B": [50, 100, 200, 400, 800], "delay": [1, 5, 24, 50, 100], "price": [0.01, 0.05, 0.10, 0.25, 0.50]}


def configs():
    out = {}
    for f, vals in SWEEPS.items():
        for v in vals:
            c = dict(CENTRAL); c[f] = v
            out[(c["adv"], c["T"], c["B"], c["delay"], c["price"])] = c
    return list(out.values())


def task(a):
    c, kind, seed, arm = a
    w = World(T=c["T"], onset=c["T"] // 2, adv=c["adv"], kind=kind)
    m = run(arm, w, seed, c["delay"], c["price"], 5.0, c["B"])
    return {**{k: c[k] for k in c}, "kind": kind, "seed": seed, "arm": arm, **{k: m[k] for k in ("cost", "labels", "promoted", "detected", "unnecessary_rollbacks", "switches")}}


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--seeds", required=True); ap.add_argument("--out", type=Path, required=True); ap.add_argument("--workers", type=int, default=7)
    a = ap.parse_args(); s0, s1 = map(int, a.seeds.split(":"))
    key = lambda r: (r["adv"], r["T"], r["B"], r["delay"], r["price"], r["kind"], r["seed"], r["arm"])
    done = {key(r) for r in map(json.loads, a.out.read_text().splitlines())} if a.out.exists() and a.out.read_text().strip() else set()
    tasks = [(c, k, s, m) for c in configs() for k in ("step", "stable") for s in range(s0, s1) for m in POLICIES
             if (c["adv"], c["T"], c["B"], c["delay"], c["price"], k, s, m) not in done]
    print(len(tasks), "tasks", flush=True)
    with Pool(a.workers) as p, open(a.out, "a") as f:
        for r in p.imap_unordered(task, tasks, chunksize=8):
            f.write(json.dumps(r) + "\n"); f.flush()
