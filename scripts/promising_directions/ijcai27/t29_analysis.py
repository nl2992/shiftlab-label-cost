"""T29 analysis per T29_PREREGISTRATION.md. Writes T29_RESULTS.md."""
import gzip, json, collections
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[3]; D_ = ROOT / "docs/promising_directions/ijcai27"
rows = collections.defaultdict(list)
for l in gzip.open(D_ / "T29_RUNS.jsonl.gz", "rt"):
    r = json.loads(l); rows[(r["pi"], r["p1"], r["H"])].append(r)
def pd(rs, a, b):
    x = np.array([r[a] - r[b] for r in rs]); return x.mean(), x.std(ddof=1) / np.sqrt(len(x))
L = ["# T29 results: audit-regime DP (q0 0.5, c_q 0.05, c_s 5, B 200, delay 24, 500 worlds per cell, seeds 161000+)", "",
     "Entries are mean cost saving over Stop (positive = cheaper than Stop) with paired SE; z = saving / SE.", "",
     "| Delta | H | pi | label-free | DP zero-delay | DP delay-24 (z) | VE5b | VE4 | DE-CuSum | VE5b share of (label-free - DP24 gap)* |", "|---|---|---|---|---|---|---|---|---|---|"]
res = {}
for key in sorted(rows, key=lambda k: (k[1] != 0.365, k[2], k[0])):
    pi, p1, H = key; rs = rows[key]; delta = 2 * (1 - p1) - 1
    s = {a: pd(rs, "stop", a) for a in ("labelfree", "dp0", "dp24", "VE5b", "VE4", "DECuSum")}
    res[key] = s
    gap = s["dp24"][0] - s["labelfree"][0]
    share = (s["VE5b"][0] - s["labelfree"][0]) / gap if gap > 2 * np.hypot(s["dp24"][1], s["labelfree"][1]) else float("nan")
    z = s["dp24"][0] / s["dp24"][1] if s["dp24"][1] > 0 else float("nan")
    L.append(f"| {delta:.2f} | {H} | {pi} | {s['labelfree'][0]:+.1f} | {s['dp0'][0]:+.1f} | {s['dp24'][0]:+.1f} ({z:.1f}) | {s['VE5b'][0]:+.1f} | {s['VE4'][0]:+.1f} | {s['DECuSum'][0]:+.1f} | {'n.r.' if share != share else f'{share:.2f}'} |")
L += ["", "*n.r. when the delayed-optimum gain over label-free is below 2 SE."]
ok = {H: (res[(0.063, 0.365, H)]["dp24"][0] / res[(0.063, 0.365, H)]["dp24"][1] > 2) for H in (700, 850)}
be = {}
for H in (700, 850):
    zs = [(pi, res[(pi, 0.365, H)]["dp24"][0] / res[(pi, 0.365, H)]["dp24"][1]) for pi in (0.02, 0.04, 0.063, 0.10, 0.17, 0.25)]
    be[H] = next((pi for pi, z in zs if z > 2), None)
L += ["", f"Preregistered check at pi = 0.063: delay-24 optimum beats Stop by more than 2 SE: H=700 {ok[700]}, H=850 {ok[850]}.",
      f"Optimal-policy (delay-24) break-even prevalence, Delta 0.27: smallest pi in the sweep with z > 2: H=700 {be[700]}, H=850 {be[850]}.",
      "Reading: " + ("keep the detectability-and-efficiency sentence" if all(ok.values()) else "delete that sentence; report the optimal-policy break-even prevalence")]
(D_ / "T29_RESULTS.md").write_text("\n".join(L) + "\n"); print("\n".join(L))
