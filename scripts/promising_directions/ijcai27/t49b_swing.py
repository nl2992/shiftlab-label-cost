"""T49 Part D2 per the addendum in T48_T49_PREREGISTRATION.md. Seeds 900000 + 1000 k + i."""
import json
import multiprocessing as mp
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import bench_core as bc  # noqa: E402
OUT = HERE.parents[2] / "docs/promising_directions/ijcai27"
H = int(json.loads((OUT / "T49_cells.json").read_text())["hsel"]["0"])


def job(a):
    sp, seed = a
    return bc.run_world_arms((sp, seed, ("VE5b", "NativeDECuSum"), sp.H, H))


if __name__ == "__main__":
    out, k = [], 0
    with mp.get_context("fork").Pool(9) as pool:
        for amp in (0.25, 0.35):
            for persist in (0.95, 0.99):
                sp = bc.Spec(pi=0.25, p1=0.15, process="stable", persist=persist, dep_amp=amp)
                rows = [r for o in pool.map(job, [(sp, 900000 + 1000 * k + i) for i in range(1000)], chunksize=10) for r in o]
                rec = dict(amp=amp, persist=persist, h=H)
                for a in ("VE5b", "NativeDECuSum"):
                    s = bc.summarise(rows, a); rec[a] = dict(false_rb=s["false_rb"], false_ci=s["false_rb_ci"], saving=s["saving"], saving_ci=s["saving_ci"])
                out.append(rec); k += 1
    L = ["# T49 Part D2 results: regimes that violate the conditional null (stable process, marginal loss 0.3, 1000 worlds)", "",
         "| swing | persistence | VE5b false rb [CI] | native false rb [CI] |", "|---|---|---|---|"]
    for r in out:
        f = lambda x: f"{x['false_rb']:.3f} [{x['false_ci'][0]:.3f}, {x['false_ci'][1]:.3f}]"
        L.append(f"| {r['amp']} | {r['persist']} | {f(r['VE5b'])} | {f(r['NativeDECuSum'])} |")
    (OUT / "T49B_RESULTS.md").write_text("\n".join(L) + "\n"); (OUT / "T49B_cells.json").write_text(json.dumps(out)); print("\n".join(L))
