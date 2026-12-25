"""T57 per T57_PREREGISTRATION.md (with its amendment)."""
import json, multiprocessing as mp, sys
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import bench_core as bc  # noqa: E402
OUT = HERE.parents[2] / "docs/promising_directions/ijcai27"
ABL = ["no_floor", "no_sr", "no_ramp_full", "fixed_bet", "no_discount", "prior_strong", "reserve_0", "reserve_100", "hmin_0", "hmin_400", "floor_0.02", "floor_0.10"]
ARMS = ("VE5b",) + tuple(f"VE5b-{a}" for a in ABL)
WORLDS = {"strong-common": (0.5, 0.15), "strong-rare": (0.1, 0.15), "weak-common": (0.5, 0.35), "weak-rare": (0.1, 0.35)}


def job(a):
    sp, seed = a
    return bc.run_world_arms((sp, seed, ARMS, sp.H, 6.0))


if __name__ == "__main__":
    res = {}
    with mp.get_context("fork").Pool(9) as pool:
        for k, (name, (pi, p1)) in enumerate(WORLDS.items()):
            sp = bc.Spec(pi=pi, p1=p1, process="immediate", budget=200)
            rows = [r for o in pool.map(job, [(sp, 1700000 + 1000 * k + i) for i in range(800)], chunksize=10) for r in o]
            by = {a: {r["seed"]: r for r in rows if r["arm"] == a} for a in set(r["arm"] for r in rows)}
            seeds = sorted(by["Stop"]); base = np.array([by["Stop"][s]["cost"] - by["VE5b"][s]["cost"] for s in seeds])
            cell = {}
            for a in ARMS:
                sm = bc.summarise(rows, a); sav = np.array([by["Stop"][s]["cost"] - by[a][s]["cost"] for s in seeds])
                cell[a] = dict(saving=sm["saving"], saving_ci=sm["saving_ci"], diff=float((sav - base).mean()), diff_ci=bc.boot_ci(sav - base), false_rb=sm["false_rb"], false_ci=sm["false_rb_ci"], detect=sm["detect"], labels=sm["labels"])
            res[name] = cell
    L = ["# T57 results: VE5b component ablations", "", "Preregistration: T57_PREREGISTRATION.md (with amendment). 800 paired worlds per cell; saving is cost of Stop minus cost of the arm; diff is saving minus the saving of full VE5b (paired bootstrap 95% interval).", ""]
    for name, cell in res.items():
        L += [f"## {name} (pi {WORLDS[name][0]}, p1 {WORLDS[name][1]})", "", "| arm | saving [CI] | diff vs full [CI] | false rb | detection | labels |", "|---|---|---|---|---|---|"]
        for a in ARMS:
            c = cell[a]; L.append(f"| {a} | {c['saving']:.1f} [{c['saving_ci'][0]:.1f}, {c['saving_ci'][1]:.1f}] | {c['diff']:+.1f} [{c['diff_ci'][0]:+.1f}, {c['diff_ci'][1]:+.1f}] | {c['false_rb']:.3f} | {c['detect']:.2f} | {c['labels']:.0f} |")
        L.append("")
    (OUT / "T57_RESULTS.md").write_text("\n".join(L) + "\n"); (OUT / "T57_cells.json").write_text(json.dumps(res)); print("\n".join(L))
