"""T56 per T56_PREREGISTRATION.md."""
import json, multiprocessing as mp, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import bench_core as bc  # noqa: E402
OUT = HERE.parents[2] / "docs/promising_directions/ijcai27"
H = int(json.loads((OUT / "T49_cells.json").read_text())["hsel"]["0"])
ALPHAS = (0.05, 0.01, 0.002, 0.0004)


def job(a):
    sp, seed = a
    return bc.run_world_arms((sp, seed, ("VE5b",), sp.H, H))


if __name__ == "__main__":
    res, k = [], 0
    with mp.get_context("fork").Pool(9) as pool:
        for amp, persist in ((0.35, 0.95), (0.35, 0.99), (0.25, 0.99)):
            for al in ALPHAS:
                sp = bc.Spec(pi=0.25, p1=0.15, process="stable", persist=persist, dep_amp=amp, alpha=al)
                rows = [r for o in pool.map(job, [(sp, 1500000 + 1000 * k + i) for i in range(1000)], chunksize=10) for r in o]
                s = bc.summarise(rows, "VE5b"); res.append(dict(kind="stable", amp=amp, persist=persist, alpha=al, false_rb=s["false_rb"], ci=s["false_rb_ci"])); k += 1
        for al in ALPHAS:
            sp = bc.Spec(pi=1.0, p1=0.15, process="immediate", alpha=al)
            rows = [r for o in pool.map(job, [(sp, 1600000 + i) for i in range(500)], chunksize=10) for r in o]
            s = bc.summarise(rows, "VE5b"); res.append(dict(kind="power", alpha=al, power=s["detect"], ci=s["detect_ci"], saving=s["saving"]))
    L = ["# T56 results: smaller nominal alpha under violated conditional null", "", "Preregistration: T56_PREREGISTRATION.md. 1000 stable worlds per cell; VE5b.", "", "| swing | persistence | nominal alpha | false rollback [95% CI] |", "|---|---|---|---|"]
    for r in res:
        if r["kind"] == "stable": L.append(f"| {r['amp']} | {r['persist']} | {r['alpha']} | {r['false_rb']:.3f} [{r['ci'][0]:.3f}, {r['ci'][1]:.3f}] |")
    L += ["", "Power and saving in reversal worlds (immediate, pi 1, p1 0.15, 500 worlds):", "", "| nominal alpha | detection [CI] | saving vs Stop |", "|---|---|---|"]
    for r in res:
        if r["kind"] == "power": L.append(f"| {r['alpha']} | {r['power']:.2f} [{r['ci'][0]:.2f}, {r['ci'][1]:.2f}] | {r['saving']:.1f} |")
    (OUT / "T56_RESULTS.md").write_text("\n".join(L) + "\n"); print("\n".join(L))
