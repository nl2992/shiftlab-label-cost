"""P3-13: matched frontier on validation seeds 141000-141499. python n52_frontier_validation.py out.jsonl"""
import json, sys
from multiprocessing import Pool
import numpy as np
sys.path.insert(0, ".")
from n38_harness import run_world  # noqa: E402
from n5_synth import World  # noqa: E402
CFG = {"adv0.4_on500": dict(kind="step", adv=0.4, onset=500), "adv0.4_on1000": dict(kind="step", adv=0.4), "adv0.4_on1500": dict(kind="step", adv=0.4, onset=1500),
       "adv0.2": dict(kind="step", adv=0.2), "recover": dict(kind="step", adv=0.4, duration=300), "stable": dict(kind="stable", adv=0.4)}
ARMS = ("VE4", "VE5b", "VE6", "DECuSum", "Periodic", "DISCERNmon", "Windowed", "O_onset")
def task(a):
    cfg, arm, s = a
    m = run_world(arm, World(**CFG[cfg]), s)
    return {"cfg": cfg, "arm": arm, "seed": s, **{k: (float(v) if isinstance(v, (int, float, np.floating, np.integer)) and v is not None else v) for k, v in m.items()}}
if __name__ == "__main__":
    tasks = [(c, a, s) for c in CFG for a in ARMS for s in range(141000, 141500)]
    with Pool(7) as p, open(sys.argv[1], "w") as f:
        for r in p.imap_unordered(task, tasks, chunksize=25): f.write(json.dumps(r) + "\n")
