"""P3-02: VE5b vs VE5b_CW on development worlds, and the CW null block. python n49_cw.py dev out.jsonl | null out.jsonl"""
import json, sys
from multiprocessing import Pool
import numpy as np
sys.path.insert(0, ".")
from n38_harness import run_world  # noqa: E402
from n5_synth import World  # noqa: E402
CFG = {"adv0.4": dict(kind="step", adv=0.4), "adv0.2": dict(kind="step", adv=0.2), "stable": dict(kind="stable", adv=0.4)}
def task(a):
    cfg, arm, s = a
    m = run_world(arm, World(**CFG[cfg]), s)
    return {"cfg": cfg, "arm": arm, "seed": s, **{k: (float(v) if isinstance(v, (int, float, np.floating, np.integer)) and v is not None else v) for k, v in m.items()}}
if __name__ == "__main__":
    mode, out = sys.argv[1], sys.argv[2]
    tasks = [(c, a, s) for c in CFG for a in ("VE5b", "VE5b_CW") for s in range(140000, 140100)] if mode == "dev" else [("stable", "VE5b_CW", s) for s in range(146000, 166000)]
    with Pool(7) as p, open(out, "w") as f:
        for r in p.imap_unordered(task, tasks, chunksize=20): f.write(json.dumps(r) + "\n")
