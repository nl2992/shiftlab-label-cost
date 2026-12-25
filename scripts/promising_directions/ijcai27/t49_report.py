"""Report for T49 (Parts C and D) from T49_cells.json."""
import json
from pathlib import Path
D = Path(__file__).resolve().parents[3] / "docs/promising_directions/ijcai27"
d = json.loads((D / "T49_cells.json").read_text())
f = lambda x: "-" if x is None or x != x else f"{x:.2f}"
ci = lambda c: "-" if not c else f"[{c[0]:.1f}, {c[1]:.1f}]"
L = ["# T49 results: reversal processes and dependence at fixed marginals", "",
     "Preregistration: T48_T49_PREREGISTRATION.md (c207c7d). T=2000, rho 0.25, B 120, delay 24, c_q 0.10, c_s 5, alpha 0.05. Native threshold chosen on 200 development stable worlds (independent steps) per (pi, p1). Saving over Stop with paired bootstrap interval, cost units.", "",
     "## Part C: ten reversal processes (500 worlds each)", "",
     "| process | pi | p1 | VE5b saving [CI] | detect | FixedRate saving | Native h | Native saving [CI] | detect | false rb VE5b / native | OracleOnset saving |", "|---|---|---|---|---|---|---|---|---|---|---|"]
for r in d["C"]:
    c = r["cells"]; v, n = c["VE5b"], c["NativeDECuSum"]
    L.append(f"| {r['process']} | {r['pi']} | {r['p1']} | {v['saving']:.1f} {ci(v['ci'])} | {f(v['detect'])} | {c['FixedRate']['saving']:.1f} | {r['h']} | {n['saving']:.1f} {ci(n['ci'])} | {f(n['detect'])} | {f(v['false_rb'])} / {f(n['false_rb'])} | {c['OracleOnset']['saving']:.1f} |")
L += ["", "False rollback here is a rollback before the onset event or in a world without reversal. For temporary, multiple, bursty and markov processes a rollback after a recovery counts as detection of the first reversal.", "",
      "## Part D: temporal dependence with fixed marginal loss probability (pi 0.25, p1 0.15, 1000 worlds)", "",
      "| persistence | process | VE5b false rb [CI] | native false rb [CI] | VE5b saving [CI] | native saving [CI] | VE5b detect | native detect |", "|---|---|---|---|---|---|---|---|"]
for r in d["D"]:
    c = r["cells"]; v, n = c["VE5b"], c["NativeDECuSum"]
    fc = lambda x: "-" if not x["false_ci"] else f"{x['false_rb']:.3f} [{x['false_ci'][0]:.3f}, {x['false_ci'][1]:.3f}]"
    L.append(f"| {r['persist']} | {r['process']} | {fc(v)} | {fc(n)} | {v['saving']:.1f} {ci(v['ci'])} | {n['saving']:.1f} {ci(n['ci'])} | {f(v['detect'])} | {f(n['detect'])} |")
(D / "T49_RESULTS.md").write_text("\n".join(L) + "\n")
print("\n".join(L))
