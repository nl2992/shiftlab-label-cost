"""P2-38/39 runner: python n38_run.py --seeds 100000:100100 --cells center,... --arms VE3t,O_onset,... --out runs/n38_dev.jsonl (resumable)"""
import argparse, json, sys
from multiprocessing import Pool
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE / "competitors"))
from n38_harness import run_world  # noqa: E402
from n5_run import cells  # noqa: E402


def task(a):
    cell, seed, arm = a
    w, kw = cells()[cell]
    return {"cell": cell, "seed": seed, "arm": arm, **run_world(arm, w, seed, **kw)}


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--seeds", required=True); ap.add_argument("--cells", required=True)
    ap.add_argument("--arms", required=True); ap.add_argument("--workers", type=int, default=7); ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args(); s0, s1 = map(int, a.seeds.split(":"))
    done = set()
    if a.out.exists() and a.out.read_text().strip():
        done = {(r["cell"], r["seed"], r["arm"]) for r in map(json.loads, a.out.read_text().splitlines())}
    tasks = [(c, s, m) for c in a.cells.split(",") for s in range(s0, s1) for m in a.arms.split(",") if (c, s, m) not in done]
    print(len(tasks), "tasks", flush=True)
    with Pool(a.workers) as p, open(a.out, "a") as f:
        for r in p.imap_unordered(task, tasks, chunksize=4):
            f.write(json.dumps(r) + "\n"); f.flush()
