"""P3-15: long-horizon exhaustion, development seeds 140000-140099, T=10000, onset 5000, adv 0.4, B=200."""
import json, sys
from multiprocessing import Pool
import numpy as np
sys.path.insert(0, ".")
from n38_harness import run_world  # noqa: E402
from n5_synth import World  # noqa: E402
def task(a):
    arm, s = a
    m = run_world(arm, World(T=10000, kind="step", adv=0.4, onset=5000), s)
    return {"arm": arm, "seed": s, **{k: (float(v) if isinstance(v, (int, float, np.floating, np.integer)) and v is not None else v) for k, v in m.items()}}
if __name__ == "__main__":
    tasks = [(a, s) for a in ("VE4", "VE5b", "VE6", "DISCERNmon", "O_onset") for s in range(140000, 140100)]
    with Pool(7) as p:
        rs = p.map(task, tasks, chunksize=10)
    for a in ("VE4", "VE5b", "VE6", "DISCERNmon", "O_onset"):
        v = [r for r in rs if r["arm"] == a]; m = lambda f: np.mean([x[f] for x in v])
        print(a, "cost %.1f labels %.1f detected %.2f exhausted_before_onset %.2f" % (m("cost"), m("labels"), m("detected"), m("exhausted_before_onset")))
