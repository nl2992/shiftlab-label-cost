"""N5 runner: arms x cells x world seeds, resumable jsonl. Usage:
  python scripts/promising_directions/sota/n5_run.py --seeds 100000:100100 --cells center --out docs/promising_directions/sota/runs/n5_pilot.jsonl
Cells = the 17 registered cells of protocols/N5_SYNTHETIC_REVERSAL_PREREG.md plus four regime scenarios at the center.
"""
from __future__ import annotations

import argparse, dataclasses, json, sys
from multiprocessing import Pool
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from n5_harness import ARMS, run_world  # noqa: E402
from n5_synth import World, core_cells  # noqa: E402

CENTER = dict(budget=200, delay=24, price=0.10, switch=5.0)


def cells():
    out = {k: (w, dict(CENTER)) for k, w in core_cells().items()}
    c = World()
    for v in (100, 400):
        out[f"budget={v}"] = (c, {**CENTER, "budget": v})
    for v in (5, 100):
        out[f"delay={v}"] = (c, {**CENTER, "delay": v})
    for v in (0.05, 0.25):
        out[f"price={v}"] = (c, {**CENTER, "price": v})
    for v in (1.0, 20.0):
        out[f"switch={v}"] = (c, {**CENTER, "switch": v})
    for kind in ("stable", "no_benefit", "gradual", "recurring"):
        out[f"regime={kind}"] = (dataclasses.replace(c, kind=kind), dict(CENTER))
    return out


def task(a):
    cell, seed, arm = a
    w, kw = cells()[cell]
    return {"cell": cell, "seed": seed, "arm": arm, **run_world(arm, w, seed, **kw)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seeds", required=True)  # start:stop
    ap.add_argument("--cells", default="center"); ap.add_argument("--arms", default=",".join(ARMS))
    ap.add_argument("--workers", type=int, default=7); ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()
    s0, s1 = map(int, a.seeds.split(":"))
    names = list(cells()) if a.cells == "all" else a.cells.split(",")
    done = set()
    if a.out.exists() and a.out.read_text().strip():
        done = {(r["cell"], r["seed"], r["arm"]) for r in map(json.loads, a.out.read_text().splitlines())}
    tasks = [(c, s, m) for c in names for s in range(s0, s1) for m in a.arms.split(",") if (c, s, m) not in done]
    a.out.parent.mkdir(parents=True, exist_ok=True)
    print(len(tasks), "tasks", flush=True)
    with Pool(a.workers) as pool, open(a.out, "a") as f:
        for r in pool.imap_unordered(task, tasks, chunksize=4):
            f.write(json.dumps(r) + "\n"); f.flush()


if __name__ == "__main__":
    main()
