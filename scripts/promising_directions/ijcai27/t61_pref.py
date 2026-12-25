"""T61 per T61_PREREGISTRATION.md."""
import json, multiprocessing as mp, sys
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import bench_core as bc  # noqa: E402
OUT = HERE.parents[2] / "docs/promising_directions/ijcai27"
PR = [0.15, 0.20, 0.40, 0.50]
ARMS = ("VE5b",) + tuple(f"VE5b-pref_{x}" for x in PR)
WORLDS = [(0.5, 0.15), (0.5, 0.35), (0.1, 0.15), (0.1, 0.35)]


def job(a):
    sp, seed = a
    return bc.run_world_arms((sp, seed, ARMS, sp.H, 6.0))


if __name__ == "__main__":
    L = ["# T61 results: sensitivity to the reference reversal strength", "", "Preregistration: T61_PREREGISTRATION.md. 800 paired worlds per cell; frozen value p1_ref = 0.30 (arm VE5b).", ""]
    with mp.get_context("fork").Pool(9) as pool:
        for k, (pi, p1) in enumerate(WORLDS):
            sp = bc.Spec(pi=pi, p1=p1, process="immediate", budget=200)
            rows = [r for o in pool.map(job, [(sp, 1900000 + 1000 * k + i) for i in range(800)], chunksize=10) for r in o]
            by = {a: {r["seed"]: r for r in rows if r["arm"] == a} for a in set(r["arm"] for r in rows)}
            seeds = sorted(by["Stop"]); base = np.array([by["Stop"][s]["cost"] - by["VE5b"][s]["cost"] for s in seeds])
            L += [f"## pi {pi}, true p1 {p1}", "", "| arm | saving | diff vs frozen [CI] | false rb | detection | labels |", "|---|---|---|---|---|---|"]
            for a in ARMS:
                sm = bc.summarise(rows, a); sav = np.array([by["Stop"][s]["cost"] - by[a][s]["cost"] for s in seeds]); ci = bc.boot_ci(sav - base)
                L.append(f"| {a} | {sm['saving']:.1f} | {(sav-base).mean():+.1f} [{ci[0]:+.1f}, {ci[1]:+.1f}] | {sm['false_rb']:.3f} | {sm['detect']:.2f} | {sm['labels']:.0f} |")
            L.append("")
    (OUT / "T61_RESULTS.md").write_text("\n".join(L) + "\n"); print("\n".join(L))
