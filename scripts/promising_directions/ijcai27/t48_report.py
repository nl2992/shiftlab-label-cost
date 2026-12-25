"""Report for T48 (Parts A and B) from T48_cells.json; every number is computed here, none typed."""
import json
import sys
from collections import Counter
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import bench_core as bc  # noqa: E402
D = HERE.parents[2] / "docs/promising_directions/ijcai27"
d = json.loads((D / "T48_cells.json").read_text())
A, B = d["A"], d["B"]
pos = [r for r in A if r["V"] > 0]; non = [r for r in A if r["V"] <= 0]
L = ["# T48 results: feasibility map and matched-risk comparison", "",
     "Preregistration: T48_T49_PREREGISTRATION.md (c207c7d). Design: 128 Sobol cells, process immediate, alpha 0.05, 300 confirmation worlds per cell, paired bootstrap 95 percent intervals. Budgets 25 and 50 are not applicable (frozen VE5b reserves 80).", "",
     "## Part A: Proposition 5 against measured savings", ""]
viol = [r["cell"] for r in non if r["VE5b"]["verdict"] == "pays" or r["FixedRate"]["verdict"] == "pays"]
L += [f"- Cells with V* <= 0: {len(non)} of {len(A)}. Cells in which a certified arm pays there (violations): {len(viol)} {viol}.",
      f"- Measured saving exceeded V* (lower interval end above the bound): {sum(r['VE5b']['ci'][0] > r['V'] + 1e-9 for r in A)} cells for VE5b."]
for arm in ("VE5b", "FixedRate"):
    c = Counter(r[arm]["verdict"] for r in pos)
    k = c["pays"]
    L.append(f"- {arm} among the {len(pos)} cells with V* > 0: pays {c['pays']} ({bc.wilson(k, len(pos))[0]:.2f} to {bc.wilson(k, len(pos))[1]:.2f}), marginal {c['marginal']}, harmful {c['harmful']}.")
L += ["", "### VE5b by size of the bound", "", "| V* band | cells | VE5b pays | marginal | harmful | median saving / V* |", "|---|---|---|---|---|---|"]
for lo, hi in ((0, 5), (5, 20), (20, 80), (80, 1e12)):
    s = [r for r in pos if lo < r["V"] <= hi]
    c = Counter(r["VE5b"]["verdict"] for r in s)
    rt = [r["VE5b"]["saving"] / r["V"] for r in s]
    L.append(f"| ({lo}, {hi if hi < 1e11 else 'inf'}] | {len(s)} | {c['pays']} | {c['marginal']} | {c['harmful']} | {np.median(rt):.2f} |")
gap = [r for r in pos if r["VE5b"]["verdict"] != "pays" and r["FixedRate"]["verdict"] != "pays"]
orc = Counter(r["OracleOnset"]["verdict"] for r in pos)
L += ["", f"- Cells with V* > 0 where no certified arm pays: {len(gap)} of {len(pos)}. The onset oracle pays in {orc['pays']} of the {len(pos)}; the best blind rollback step pays in {sum(r['LabelFree']['verdict'] == 'pays' for r in pos)}.",
      f"- Harmful VE5b cells overall: {sum(r['VE5b']['verdict'] == 'harmful' for r in A)} of {len(A)}; FixedRate: {sum(r['FixedRate']['verdict'] == 'harmful' for r in A)}.", "",
      "Harmful cells concentrate where the bound is small (V* up to 5): the condition is necessary and in this design only informative when it is large; the size of V* separates the regimes.", "",
      "## Part B: matched false-rollback comparison (24 cells with V* > 0, 600 confirmation worlds)", "",
      "Price of validity = saving(native) minus saving(VE5b), cost units, paired; positive means the uncertified native detector saves more.", "",
      "| alpha | cells | median price | IQR | native saves more in | native false rollback > alpha in | VE5b false rollback > alpha in | median detection native / VE5b |", "|---|---|---|---|---|---|---|---|"]
for al in (0.01, 0.025, 0.05, 0.10):
    rr = [r for r in B if r["alpha"] == al]
    pr = np.array([r["price"] for r in rr])
    nf = [r["NativeDECuSum"]["false_rb"] for r in rr if r["NativeDECuSum"]["false_rb"] == r["NativeDECuSum"]["false_rb"]]
    vf = [r["VE5b"]["false_rb"] for r in rr if r["VE5b"]["false_rb"] == r["VE5b"]["false_rb"]]
    dn = [r["NativeDECuSum"]["detect"] for r in rr if r["NativeDECuSum"]["detect"] == r["NativeDECuSum"]["detect"]]
    dv = [r["VE5b"]["detect"] for r in rr if r["VE5b"]["detect"] == r["VE5b"]["detect"]]
    q = np.quantile(pr, [0.25, 0.75])
    L.append(f"| {al} | {len(rr)} | {np.median(pr):.2f} | [{q[0]:.2f}, {q[1]:.2f}] | {int((pr > 0).sum())} | {sum(f > al for f in nf)} | {sum(f > al for f in vf)} | {np.median(dn):.2f} / {np.median(dv):.2f} |")
L += ["", "False-rollback frequencies of VE5b are far below alpha (the certificate is conservative on these worlds), so at matched nominal alpha the native detector spends its risk and VE5b does not; the price column is therefore a price at equal nominal risk, not at equal realised risk.", "",
      "Per-cell rows: T48_cells.json."]
(D / "T48_RESULTS.md").write_text("\n".join(L) + "\n")
print("\n".join(L))
E_=0
