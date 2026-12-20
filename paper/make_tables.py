"""Write paper/tables.tex from the result tables (final synthetic block; per-family real spliced costs)."""
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[1]; S = ROOT / "docs/promising_directions/sota"
def rows(path, header_start):
    L = path.read_text().splitlines(); i = next(k for k, l in enumerate(L) if l.startswith(header_start)); out = []
    for l in L[i + 2:]:
        if not l.startswith("|"): break
        out.append([c.strip() for c in l.strip("|").split("|")])
    return out
NAME = {"VE5b": "VE5b", "VE3b": "VE4", "VE3": "VE3", "fr80_q05": "front reserve", "P7s_native": "P7s native", "P3b_ungated": "ungated", "P7s_stop": "stop", "discern_literal": "DISCERN-literal"}
blk = rows(S / "P2_47_FINAL.md", "| cell | arm"); D = {(c, a): float(x) for c, a, x, *_ in blk}
cells = ["center", "onset=500", "adv=0.4"]; order = ["VE5b", "VE3b", "VE3", "fr80_q05", "P7s_native", "P3b_ungated", "P7s_stop", "discern_literal"]
t1 = ["\\begin{table}[t]\\centering\\small\\begin{tabular}{lrrrrr}\\toprule", "policy & central & onset 500 & strong & mean & stable \\\\\\midrule"]
for a in order:
    v = [D[(c, a)] for c in cells]; t1.append(f"{NAME[a]} & " + " & ".join(f"{x:.1f}" for x in v) + f" & {np.mean(v):.1f} & {D[('regime=stable', a)]:.1f} \\\\")
t1 += ["\\bottomrule\\end{tabular}\\caption{Mean net cost per world on the fresh synthetic block (500 worlds per cell): central reversal, early onset, strong reversal, their mean, and stable worlds.}\\label{tab:final}\\end{table}"]
fam = rows(S / "P2_45_RESULTS.md", "| family | LOFO"); hdr = [l for l in (S / "P2_45_RESULTS.md").read_text().splitlines() if l.startswith("| family | LOFO")][0]
cols = [c.strip() for c in hdr.strip("|").split("|")]; idx = {c: i for i, c in enumerate(cols)}
use = ["VE5b", "VE3b", "VE3", "fr80_q05", "P7s_native"]
t2 = ["\\begin{table}[t]\\centering\\small\\begin{tabular}{l" + "r" * len(use) + "}\\toprule", "family & " + " & ".join(NAME[a] for a in use) + " \\\\\\midrule"]
for r in fam:
    nm = r[0].replace("**", "").replace("_", "\\_"); t2.append((("\\midrule " if nm.startswith("mean") else "") + nm + " & " + " & ".join(r[idx[a]].replace("**", "") for a in use) + " \\\\"))
t2 += ["\\bottomrule\\end{tabular}\\caption{Mean net cost on real streams with a spliced reversal, per family (seeds 8000--8049, held-out episodes).}\\label{tab:fam}\\end{table}"]
(Path(__file__).parent / "tables.tex").write_text("\n".join(t1) + "\n\n" + "\n".join(t2) + "\n"); print("ok")
