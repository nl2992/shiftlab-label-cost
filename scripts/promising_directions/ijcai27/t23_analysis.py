"""T23 analysis per T23_PREREGISTRATION.md. python t23_analysis.py ORACLE.gz OARMS.gz CALIB.gz CONF.gz"""
import gzip, json, sys
from collections import defaultdict
from pathlib import Path
import numpy as np
from scipy.stats import beta

D = Path(__file__).resolve().parents[3] / "docs/promising_directions/ijcai27"
rd = lambda p: [json.loads(l) for l in gzip.open(p, "rt")]
orc, oarms, cal, conf = (rd(a) for a in sys.argv[1:5])
rng = np.random.default_rng(0)


def cp(k, n):
    return (0.0 if k == 0 else beta.ppf(0.025, k, n - k + 1), 1.0 if k == n else beta.ppf(0.975, k + 1, n - k))


def boot(x, reps=2000):
    x = np.asarray(x); m = [x[rng.integers(0, len(x), len(x))].mean() for _ in range(reps)]
    return float(x.mean()), float(np.percentile(m, 2.5)), float(np.percentile(m, 97.5))


L = ["# T23 results: pure rollback-at-onset oracle and matched-risk native comparison", "", "Protocol `T23_PREREGISTRATION.md`, committed before any run. Seeds 149000-149499 (oracle), 149500-149799 (calibration), 150000-150499 (confirmation).", "", "## A. Pure rollback-at-onset oracle (O_pure)", "",
     "O_pure: Stop's promotion, no labels, incumbent restored at the true onset (one switch). Diagnostic floor, not deployable. Mean net cost over 500 worlds.", "",
     "| scenario | Stop | O_pure | O_onset (labels from onset) | VE5b | gap Stop - O_pure | share of gap closed by VE5b |", "|---|---|---|---|---|---|---|"]
by = defaultdict(dict)
for r in orc: by[r["scn"]].setdefault("stop", {})[r["seed"]] = r["stop_cost"]; by[r["scn"]].setdefault("pure", {})[r["seed"]] = r["o_pure"]
for r in oarms: by[r["scn"]].setdefault(r["arm"], {})[r["seed"]] = r["cost"]
for s in sorted(by):
    m = {a: np.mean(list(v.values())) for a, v in by[s].items()}
    gap = m["stop"] - m["pure"]
    sh = f"{(m['stop'] - m['VE5b']) / gap:.2f}" if gap > 10 else "n/a (gap <= 10)"
    L.append(f"| {s} | {m['stop']:.1f} | {m['pure']:.1f} | {m['O_onset']:.1f} | {m['VE5b']:.1f} | {gap:.1f} | {sh} |")
L += ["", "## B. Matched-risk native DE-CuSum", "", "Calibration (S01 of the T10 generator, 300 worlds, seeds 149500-149799): unnecessary-rollback share per world by threshold h.", "", "| h | share | promoted |", "|---|---|---|"]
hs = defaultdict(list)
for r in cal: hs[r["h"]].append(r)
chosen = None
for h in sorted(hs):
    sh = np.mean([x["unnecessary_rb"] > 0 for x in hs[h]]); L.append(f"| {h} | {sh:.3f} | {np.mean([x['promoted'] for x in hs[h]]):.2f} |")
    if chosen is None and sh <= 0.05: chosen = h
L += ["", f"Chosen h* = {chosen} (smallest with share <= 0.05); h = 6 is the T10 value.", "", "Confirmation (500 worlds per scenario, seeds 150000-150499, paired by seed).", "",
      "| scenario | arm | cost | detection (promoted reversal worlds) | labels | unnecessary-rollback share [CP 95%] |", "|---|---|---|---|---|---|"]
res = defaultdict(dict)
for r in conf:
    nm = "Native h=%g" % r["h"] if r["arm"] == "NativeDECuSum" else r["arm"]
    res[r["scn"]].setdefault(nm, {})[r["seed"]] = r
for s in sorted(res):
    for nm, v in sorted(res[s].items()):
        rs = list(v.values()); k = sum(x["unnecessary_rb"] > 0 for x in rs); lo, hi = cp(k, len(rs))
        dd = [x["detected"] for x in rs if x["has_reversal"] and x["promoted"]]
        L.append(f"| {s} | {nm} | {np.mean([x['cost'] for x in rs]):.1f} | {np.mean(dd):.2f} |" .replace("| nan |", "| - |") if dd else f"| {s} | {nm} | {np.mean([x['cost'] for x in rs]):.1f} | - |")
        L[-1] += f" {np.mean([x['labels'] for x in rs]):.0f} | {k / len(rs):.3f} [{lo:.3f}, {hi:.3f}] |"
L += ["", "Native(h*) cost minus VE5b cost, as a share of VE5b cost (paired bootstrap, 2000 draws):", "", "| scenario | share [95%] | native unnecessary-rollback CP upper bound |", "|---|---|---|"]
verdict = {}
for s in sorted(res):
    nm = "Native h=%g" % chosen
    seeds = sorted(res[s][nm]); diff = [(res[s][nm][x]["cost"] - res[s]["VE5b"][x]["cost"]) / np.mean([res[s]["VE5b"][y]["cost"] for y in seeds]) for x in seeds]
    m, lo, hi = boot(diff); k = sum(res[s][nm][x]["unnecessary_rb"] > 0 for x in seeds); up = cp(k, len(seeds))[1]
    verdict[s] = (m, lo, hi, up); L.append(f"| {s} | {m:+.3f} [{lo:+.3f}, {hi:+.3f}] | {up:.3f} |")
ok = all(verdict[s][2] < 0 for s in ("S03_strong_early", "S04_strong_middle")) and verdict["S01_stable"][3] <= 0.10
bad = any(verdict[s][1] > 0 for s in ("S03_strong_early", "S04_strong_middle")) or verdict["S01_stable"][3] > 0.10
L += ["", "Preregistered reading: " + ("the native detector stays cheaper than VE5b when matched." if ok else "the advantage does not survive matching." if bad else "unresolved."), ""]
(D / "T23_RESULTS.md").write_text("\n".join(L) + "\n")
print("\n".join(L))
