"""T07 report from T07_ARMS.jsonl and T06_REALISTIC.jsonl -> docs/promising_directions/ijcai27/T07_DP_RESULTS.md (interpretation rules of DP_PROTOCOL.md section 5)."""
import gzip
import json
from collections import defaultdict
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[3]
D = ROOT / "docs/promising_directions/ijcai27"
rows = [json.loads(l) for l in gzip.open(D / "T07_ARMS.jsonl.gz", "rt")]
PAIR_L = {(r["pi"], r["p1"]): np.array(r["labels"]) for r in json.load(open(D / "T07_DP_PAIRED.json"))}
PAIR = {(r["pi"], r["p1"]): np.array(r["cost"]) for r in json.load(open(D / "T07_DP_PAIRED.json"))}
dp = {(r["pi"], r["p1"]): r for r in (json.loads(l) for l in open(D / "T06_REALISTIC.jsonl")) if r["q0"] == 0.3}
by = defaultdict(dict)
for r in rows:
    by[(r["pi"], r["p1"], r["arm"])][r["i"]] = r
CS = 5.0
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
    ids = sorted(ref)
    cb1 = np.array([ref[i]["cost"] for i in ids]); c5 = np.array([by[(pi, p1, "VE5b")][i]["cost"] for i in ids]); b3 = PAIR[(pi, p1)][ids]
    den = cb1 - b3; num = cb1 - c5
    rng = np.random.default_rng(0); bs = []
    for _ in range(2000):
        j = rng.integers(0, len(ids), len(ids)); bs.append(num[j].mean() / den[j].mean() if den[j].mean() > 1e-9 else np.nan)
    lo, hi = np.nanpercentile(bs, [2.5, 97.5])
    thr = max(2 * sem(den), CS)
    frac_rows.append((pi, p1, den.mean(), sem(den), num.mean(), sem(num), den.mean() >= thr, num.mean() / den.mean() if den.mean() > 1e-9 else None, lo, hi))
    L.append(f"| B3 replay (zero delay, paired) | {b3.mean():.1f} +- {sem(b3):.2f} | {(b3 - cb1).mean():+.1f} +- {sem(b3 - cb1):.2f} | {np.mean(PAIR_L[(pi, p1)]):.0f} | | | |")
    L.append("")
L += ["## Fraction of attainable improvement captured by VE5b (paired on the same worlds)", "",
      "Fraction = mean(label-free - VE5b) / mean(label-free - B3 replay), all three on the same 500 worlds; 95% interval by bootstrap over worlds (2000 draws). Reported only where the paired denominator is at least max(2 SE, c_s) = max(2 SE, 5); readings use the point estimate and its interval together.", "",
      "| pi | p1 | attainable (label-free - B3) +- SE | VE5b gain +- SE | fraction [95% CI] | reading |", "|---|---|---|---|---|---|"]
for pi, p1, den, sd, gain, sg, ok, fr, lo, hi in frac_rows:
    if not ok or fr is None:
        L.append(f"| {pi} | {p1} | {den:.1f} +- {sd:.2f} | {gain:+.1f} +- {sg:.2f} | not reported | denominator below max(2 SE, 5) |"); continue
    rd = "interval straddles a rule boundary" if (lo < 0.3 < hi or lo < 0.8 < hi) else ("reasonably efficient (>= 80%)" if fr >= 0.8 else "meaningful but incomplete (30-80%)" if fr >= 0.3 else "room in acquisition design (< 30%)")
    L.append(f"| {pi} | {p1} | {den:.1f} +- {sd:.2f} | {gain:+.1f} +- {sg:.2f} | {fr:.2f} [{lo:.2f}, {hi:.2f}] | {rd} |")
(D / "T07_DP_RESULTS.md").write_text("\n".join(L) + "\n"); print("\n".join(L))
with open(D / "T07_DP_RESULTS.md", "a") as f:
    f.write("""
Note on pairing: the first version of this report took B3 from the 6000 T06 worlds; the table above replays the stored B3 policy on the same 500 worlds as the arms (`t07_paired_dp.py`), as DP_PROTOCOL.md section 4 requires. The replay agrees with T06 within 1.5 units in every cell.

## Reading (interpretation rules of DP_PROTOCOL.md section 5 applied to the paired numbers)

- Capture. Of the cells where the paired denominator passes max(2 SE, 5): pi 0.25 with p1 0.30 (0.47 [0.36, 0.56]) and pi 0.5 with p1 0.30 (0.58 [0.53, 0.63]) are 'meaningful but incomplete'. Three cells sit on a rule boundary and are reported with their intervals, not binned: pi 0.25 with p1 0.15 (0.77 [0.73, 0.81], touches 80%), pi 0.5 with p1 0.15 (0.78 [0.75, 0.81], touches 80%) and pi 0.05 with p1 0.15 (0.44 [-0.05, 0.65], gain +3.4 +- 2.0 on an attainable 7.7 +- 2.0). Against the zero-delay B3 these fractions are lower bounds on efficiency, since B3 ignores the 24-event delay and the certificate.
- Mild reversal (p1 = 0.4) at pi 0.25 and 0.5: B3 beats label-free by 6.2 and 16.7, but every VE arm costs more than label-free (VE3, VE4, VE5b, VE6 by +1.7 to +5.0; DISCERN-style monitoring +2.4; Periodic and DE-CuSum +9.0 to +11.3). VE5b's paired fraction is -0.80 [-1.21, -0.55] and -0.25 [-0.36, -0.15]. Detection is 0.01 to 0.17 for every non-oracle arm: a 0.4 win rate cannot be certified within a 120-label budget and the horizon.
- Certain reversal (pi = 1): the DP and the label-free policy know pi = 1 and roll back at step 0 (DP gain 0 because label-free is already optimal). No arm is told pi, so each pays to find out (VE5b +59, +63, +86 over label-free). This is the price of not knowing prevalence; the capture rule is not reported there.
- Where monitoring pays, VE5b is the cheapest non-oracle arm in every cell with pi 0.25 or 0.5 and p1 <= 0.3, followed by VE4 and DE-CuSum (DE-CuSum is second at pi 0.5, p1 0.15 with 95 labels against VE4's 38). Periodic monitoring spends 100 to 120 labels and is the dearest arm when the reversal is mild or absent. Constant-rate monitoring at 0.05 rarely detects (0.01 to 0.23).
- Oracle gaps. The onset oracle with the same certificate costs 148.8 / 140.9 / 169.3 at (pi 0.05, p1 0.15), (0.5, 0.15), (0.5, 0.3) against VE5b's 155.8 / 159.4 / 185.8; the pure rollback-at-onset bound B5 costs 147.6 / 129.9 / 152.9. At (0.5, 0.3) the gap VE5b - O_onset is 16.5 and the gap VE5b - B3 is 19.0 (185.8 against the paired 166.8): onset information is worth about as much as everything else the zero-delay optimum has over VE5b.
- False rollbacks: 0.000 for every arm in every no-reversal world; the DP's own rate is at most 0.007, so the false-rollback constraint is slack for both.
- Not run: horizons above 500 disagreement steps, onsets pinned at events 500 and 1000, DISCERN-literal front-reserve monitoring, a delay-exact DP at realistic scale. DP and label-free values use knowledge of pi that no arm has.
- For T15: VE5b leaves 20% to 55% of the attainable gain where reversals are frequent or strong, and loses to label-free where the reversal is mild. The mild region is where VE6 loses least (+1.7 against VE5b +4.2 at pi 0.5, p1 0.4) but it does not gain. An exploitable inefficiency reachable without onset knowledge is not established.
""")
