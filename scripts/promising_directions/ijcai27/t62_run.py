"""T62 runs per T62_PROTOCOL.md: VE5b and Stop-matched on the four new families, seeds 700000-700049."""
import gzip, json, sys
from multiprocessing import Pool
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(HERE))
import t28_run as R  # noqa: E402

if __name__ == "__main__":
    meta = json.load(open(ROOT / "docs/promising_directions/ijcai27/T62_STREAMS.json")); tasks = []
    for name, m in meta.items():
        if not m["valid"]: continue
        z = np.load(ROOT / f"docs/promising_directions/results/d2/{name}.npz")
        for ep in m["eligible_episodes"]:
            L = np.stack([z["l0"][ep], z["l1"][ep]], 1).astype(float)
            for s in range(720000, 720050):
                for arm in ("VE5b", "StopMatched"): tasks.append((name, ep, L, m["delay"], s, arm))
    with Pool(9) as p, gzip.open(ROOT / "docs/promising_directions/ijcai27/T62_RUNS.jsonl.gz", "wt") as f:
        for r in p.imap_unordered(R.task, tasks, chunksize=20): f.write(json.dumps(r) + "\n")
    print("runs", len(tasks))
