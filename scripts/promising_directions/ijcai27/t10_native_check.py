"""T10 follow-up diagnostic on development seeds only: native DE-CuSum (h = 6) stable-world false-rollback share under the T10 world generator (natural promotion) versus the T09 calibration generator."""
import sys
from multiprocessing import Pool
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
import t10_confirm as t  # noqa: E402

def f(a):
    return t.run_one(a)

if __name__ == "__main__":
    with Pool(8) as p:
        r = p.map(f, [("S01_stable", "NativeDECuSum", 140000 + i) for i in range(100)])
    print("dev seeds 140000-140099, T10 stable generator: unnecessary-rollback share", np.mean([x["unnecessary_rb"] > 0 for x in r]), "promoted", np.mean([x["promoted"] for x in r]))
