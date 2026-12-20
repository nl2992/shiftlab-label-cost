"""N15 validity re-run for the new policy VE5b: false rollbacks in 20,000 stable (no-reversal) worlds, seeds 120000-139999.
Registered before running: report false-rollback rate and the exact (Clopper-Pearson) 95% upper bound; budget violations must be 0.
Usage: python n48_null_validity.py out.jsonl"""
import json, sys
from multiprocessing import Pool
import numpy as np
sys.path.insert(0, ".")
from n38_harness import run_world  # noqa: E402
from n5_synth import World  # noqa: E402
ARMS = ["VE5b", "VE4", "VE3t"]
def task(a):
    arm, s = a
    m = run_world(arm, World(kind="stable", adv=0.4), s)
    return {"arm": arm, "seed": s, **{k: (float(v) if isinstance(v, (int, float, np.floating, np.integer)) else v) for k, v in m.items()}}
if __name__ == "__main__":
    tasks = [(a, s) for s in range(120000, 140000) for a in ARMS]
    with Pool(7) as p, open(sys.argv[1], "w") as f:
        for r in p.imap_unordered(task, tasks, chunksize=50): f.write(json.dumps(r) + "\n")
