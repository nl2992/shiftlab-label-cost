import gzip, json, collections, numpy as np, sys
R = collections.defaultdict(dict)
for l in gzip.open("docs/promising_directions/sota/runs/n52_frontier_validation.jsonl.gz", "rt"):
    r = json.loads(l); R[(r["cfg"], r["arm"])][r["seed"]] = r
cfgs = ["adv0.4_on500", "adv0.4_on1000", "adv0.4_on1500", "adv0.2", "recover", "stable"]
arms = ["O_onset", "VE5b", "VE4", "DECuSum", "VE6", "DISCERNmon", "Windowed", "Periodic"]
rng = np.random.default_rng(0)
def mean(c, a, f, only_prom=False):
    v = [r[f] for r in R[(c, a)].values() if (not only_prom or r["promoted"])]
    return float(np.mean(v)) if v else float("nan")
def ci(c, a, b):
    s = sorted(R[(c, a)]); d = np.array([R[(c, a)][x]["cost"] - R[(c, b)][x]["cost"] for x in s])
    bs = [d[rng.integers(0, len(d), len(d))].mean() for _ in range(2000)]
    return d.mean(), np.percentile(bs, 2.5), np.percentile(bs, 97.5)
out = ["# P3-13 matched frontier, validation seeds 141000-141499 (500 worlds per cell and arm)\n", "Preregistered in P3_13_PREREGISTRATION.md; analysis `n52_analysis.py`; runs `runs/n52_frontier_validation.jsonl.gz`.\n"]
gate = {}
for c in cfgs:
    out += [f"## {c}\n", "| arm | cost | labels | detection (promoted reversal worlds) | false rollbacks / world |", "|---|---|---|---|---|"]
    for a in arms:
        det = mean(c, a, "detected", True) if c != "stable" else float("nan")
        out.append(f"| {a} | {mean(c,a,'cost'):.1f} | {mean(c,a,'labels'):.1f} | {det:.2f} | {mean(c,a,'unnecessary_rollbacks'):.3f} |")
    if c != "stable":
        comp = min(["VE4", "VE5b", "DECuSum"], key=lambda a: mean(c, a, "cost"))
        dl = 1 - mean(c, "VE6", "labels") / mean(c, comp, "labels"); dd = mean(c, "VE6", "detected", True) - mean(c, comp, "detected", True)
        m, lo, hi = ci(c, "VE6", comp)
        a_ok = dd >= -0.05 and dl >= 0.15 and m <= (hi - lo) / 2
        b_ok = abs(dl) <= 0.10 and dd >= 0.10 and m <= (hi - lo) / 2
        gate[c] = a_ok or b_ok
        out.append(f"\nStrongest comparator by cost: {comp}. VE6 minus {comp}: cost {m:+.1f} [{lo:+.1f}, {hi:+.1f}], labels {-dl*100:+.0f}%, detection {dd:+.2f}. Frontier claim (a) {a_ok}, (b) {b_ok}.\n")
n = sum(gate.values())
out.append(f"## Gate\nFrontier claim earned in {n} of {len(gate)} reversal regimes ({[c for c,v in gate.items() if v]}). Gate (more than one regime): {'held' if n > 1 else 'missed'}.\n")
open("docs/promising_directions/sota/P3_13_RESULTS.md", "w").write("\n".join(out) + "\n")
print("\n".join(out))
