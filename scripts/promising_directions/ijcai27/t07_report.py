"""T07 report from T07_ARMS.jsonl and T06_REALISTIC.jsonl -> docs/promising_directions/ijcai27/T07_DP_RESULTS.md (interpretation rules of DP_PROTOCOL.md section 5)."""
import json
from collections import defaultdict
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[3]
D = ROOT / "docs/promising_directions/ijcai27"
rows = [json.loads(l) for l in open(D / "T07_ARMS.jsonl")]
dp = {(r["pi"], r["p1"]): r for r in (json.loads(l) for l in open(D / "T06_REALISTIC.jsonl")) if r["q0"] == 0.3}
by = defaultdict(dict)
for r in rows:
    by[(r["pi"], r["p1"], r["arm"])][r["i"]] = r
ARMS = ["stop", "labelfree", "VE3", "VE4", "VE5b", "VE6", "Periodic", "DISCERNmon", "DECuSum", "O_onset", "B5_oracle"]
cells = sorted({(r["pi"], r["p1"]) for r in rows})
sem = lambda x: float(np.std(x, ddof=1) / np.sqrt(len(x)))
L = ["# T07: registered arms against the DP benchmark (same stylised worlds)", "",
     "Worlds, seeds and arms: `scripts/promising_directions/ijcai27/t07_arms.py` (500 worlds per cell, seeds 148000-148499, forced promotion at event 0, budget 120, delay 24 events, c_q 0.10, c_s 5; stable challenger loses 30% of disagreements, reversal as p1). DP values are the T06 zero-delay values from 6000 forward worlds (B2 = unconstrained, B3 = false-rollback <= 0.05; B3 = B2 in every cell here). No arm parameter was changed from the P3-12/P3-13 development settings. 'DISCERNmon' is constant-rate monitoring at 0.05 with the same certificate; the DISCERN-literal front-reserve variant is not run. Costs are mean +- paired-world standard error.", ""]
hdr = "| arm | cost | vs label-free (paired) | labels | rolled back | detected given reversal | false rollback given none |"
sep = "|---|---|---|---|---|---|---|"
frac_rows = []
for (pi, p1) in cells:
    ref = by[(pi, p1, "labelfree")]
    n = len(ref)
    L += [f"## pi = {pi}, p1 = {p1}  (DP: label-free {dp[(pi,p1)]['blind']:.1f}, B2/B3 {dp[(pi,p1)]['B2']['cost']:.1f} +- {dp[(pi,p1)]['B2']['se']:.2f}, zero delay)", "", hdr, sep]
    for a in ARMS:
        d = by[(pi, p1, a)]
        ids = sorted(d)
        c = np.array([d[i]["cost"] for i in ids]); cr = np.array([ref[i]["cost"] for i in ids])
        diff = c - cr
        rev = [d[i] for i in ids if d[i]["k"] is not None]; non = [d[i] for i in ids if d[i]["k"] is None]
        lab = np.mean([d[i]["labels"] for i in ids])
        rb = np.mean([d[i].get("rolled", d[i]["cost"] != 0 and False) for i in ids]) if "rolled" in d[ids[0]] else float("nan")
        det = np.mean([x.get("detect", False) for x in rev]) if rev and "detect" in d[ids[0]] else float("nan")
        fr = np.mean([x.get("rolled", False) for x in non]) if non and "rolled" in d[ids[0]] else float("nan")
        L.append(f"| {a} | {c.mean():.1f} +- {sem(c):.2f} | {diff.mean():+.1f} +- {sem(diff):.2f} | {lab:.0f} | {rb:.2f} | {det:.2f} | {fr:.3f} |")
    c5 = np.array([by[(pi, p1, 'VE5b')][i]["cost"] for i in sorted(ref)]); cb1 = np.array([ref[i]["cost"] for i in sorted(ref)])
    g = cb1.mean() - dp[(pi, p1)]["B3_0.05"]["cost"] if dp[(pi, p1)]["B3_0.05"] else float("nan")
    capt = (cb1.mean() - c5.mean()) / g if g >= 5.0 else None
    frac_rows.append((pi, p1, g, cb1.mean() - c5.mean(), capt))
    L.append("")
L += ["## Fraction of attainable improvement captured by VE5b", "", "Rule: (C(label-free) - C(VE5b)) / (C(label-free) - C(B3)), reported only where the denominator is at least 5 cost units (c_s). Label-free and VE5b are paired means on the same worlds; B3 is the zero-delay optimum, an optimistic denominator.", "",
      "| pi | p1 | attainable (label-free - B3) | VE5b gain | fraction captured | reading |", "|---|---|---|---|---|---|"]
for pi, p1, g, gain, capt in frac_rows:
    rd = "denominator below 5: not reported" if capt is None else ("reasonably efficient (>= 80%)" if capt >= 0.8 else "meaningful but incomplete (30-80%)" if capt >= 0.3 else "room in acquisition design (< 30%)")
    L.append(f"| {pi} | {p1} | {g:.1f} | {gain:+.1f} | {'-' if capt is None else f'{capt:.2f}'} | {rd} |")
(D / "T07_DP_RESULTS.md").write_text("\n".join(L) + "\n"); print("\n".join(L))
with open(D / "T07_DP_RESULTS.md", "a") as f:
    f.write("""
## Reading (interpretation rules of DP_PROTOCOL.md section 5 applied)

- Capture. Where the attainable gain is at least 5 units, VE5b captures 0.45 to 0.80 of it in the five cells with a reversal that is frequent or strong (pi 0.05 with p1 0.15; pi 0.25 with p1 0.15 and 0.30; pi 0.5 with p1 0.15 and 0.30): 'meaningful but incomplete' in all five (pi 0.5, p1 0.15 is 0.798, at the 0.80 boundary). Against the zero-delay B3 this is a lower bound on efficiency, since B3 ignores delay (24 events, about 6 disagreement steps) and the certificate.
- Mild reversal (p1 = 0.4) at pi 0.25 and 0.5: B3 still beats label-free by 7.9 and 19.2, but VE5b and every other arm cost 4 to 5 units more than label-free, with detection 0.15 to 0.17. Fraction captured is negative: the acquisition design leaves the whole attainable gain unclaimed there. The certified detector cannot confirm a 0.4 win rate inside a 120-label budget within the horizon.
- Certain reversal (pi = 1): the DP and the label-free policy know pi = 1 and roll back at step 0. No arm is told pi, so every arm pays for finding out (VE5b +59, +63, +86 over label-free). This is the price of not knowing prevalence, not an acquisition fault, and it is why the capture rule is not reported at pi = 1 (denominator below 5).
- Ordering of arms where monitoring pays: VE5b is cheapest of the non-oracle arms in every cell with pi 0.25 or 0.5 and p1 <= 0.3, followed by VE4 and DE-CuSum (DE-CuSum is second at pi 0.5, p1 0.15 and uses 95 labels against VE4's 38). Periodic monitoring spends the whole budget (100 to 120 labels) and is the dearest arm when the reversal is mild or absent. Constant-rate DISCERN-style monitoring at 0.05 almost never detects (detection 0.01 to 0.23).
- Oracle gaps. The onset oracle with the same certificate costs 148.8 / 140.9 / 169.3 at (pi 0.05, p1 0.15), (pi 0.5, p1 0.15), (pi 0.5, p1 0.3) against VE5b's 155.8 / 159.4 / 185.8; the pure rollback-at-onset bound B5 costs 147.6 / 129.9 / 152.9. At (0.5, 0.3), B2 = B3 = 165.3 (zero delay, non-oracle) sits between the oracle (169.3, delayed and certified) and B5, so onset information is worth roughly as much as the zero-delay, uncertified optimum already captures: the information advantage of the oracle (VE5b - O_onset = 16.5) is of the same size as the DP gap (VE5b - B3 = 20.5).
- False rollbacks: 0.000 for every arm in every no-reversal world (the certificate holds with margin at these budgets); the optimal DP's rate is also 0.007 or below, so the constraint is slack in both.
- Not run: horizons H > 500, onsets pinned at event 500 and 1000, DISCERN-literal front-reserve monitoring, delay-exact DP at realistic scale. The DP and label-free values use knowledge of pi that no arm has.
- Decision input for T15 (VE7): the exploitable region is the frequent, strong or moderate reversal (VE5b 45% to 80% of attainable) and the mild-reversal region (VE5b negative); the mild region is where a decision-value acquisition (VE6) loses less than VE5b (VE6 +1.7 against VE5b +4.2 at pi 0.5, p1 0.4) but also does not gain.
""")
