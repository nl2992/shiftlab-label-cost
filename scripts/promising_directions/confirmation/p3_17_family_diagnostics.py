"""P3-17: leave-one-family-out and excluding-the-largest-family diagnostics, file-clustered paired differences (VE5b minus reference)."""
import gzip, json, collections, numpy as np
D = "docs/promising_directions/"
rng = np.random.default_rng(0)
def load(f, kind=None):
    R = collections.defaultdict(lambda: collections.defaultdict(list))
    for l in gzip.open(f, "rt"):
        r = json.loads(l)
        if kind and r.get("kind") != kind: continue
        R[r["arm"]][(r["stream"], r["episode"], r["seed"])].append(r["cost"])
    return R
def per_file(R, a, b):
    d = collections.defaultdict(list)
    for k in R[a]:
        if k in R[b]: d[k[0]].append(np.mean(R[a][k]) - np.mean(R[b][k]))
    return {f: float(np.mean(v)) for f, v in d.items()}, {f: len(v) for f, v in d.items()}
def boot(vals):
    v = np.array(vals); bs = [v[rng.integers(0, len(v), len(v))].mean() for _ in range(4000)]
    return v.mean(), np.percentile(bs, 2.5), np.percentile(bs, 97.5)
def block(title, R, a, refs):
    out = [f"## {title}\n", "| reference | files | mean diff [95% CI] | excluding largest-effect family | worst leave-one-out (file dropped) | sign changes under leave-one-out |", "|---|---|---|---|---|---|"]
    for b in refs:
        pf, n = per_file(R, a, b); fs = sorted(pf); vals = [pf[f] for f in fs]
        m, lo, hi = boot(vals)
        big = max(fs, key=lambda f: abs(pf[f])); ex = boot([pf[f] for f in fs if f != big])
        loo = [(np.mean([pf[g] for g in fs if g != f]), f) for f in fs]
        worst = max(loo, key=lambda x: x[0]) if m < 0 else min(loo, key=lambda x: x[0])
        flips = sum(1 for x, _ in loo if np.sign(x) != np.sign(m))
        out.append(f"| {b} | {len(fs)} | {m:+.2f} [{lo:+.2f}, {hi:+.2f}] | {ex[0]:+.2f} [{ex[1]:+.2f}, {ex[2]:+.2f}] (dropped {big}) | {worst[0]:+.2f} ({worst[1]}) | {flips} |")
    return "\n".join(out) + "\n"
out = ["# P3-17 family-exclusion and concentration diagnostics (existing data, no new runs)\n", "Cost differences are VE5b minus the reference, averaged within file (episode and seed), then bootstrapped across files (4000 draws). Negative favours VE5b.\n"]
R = load(D + "sota/runs/n47_real.jsonl.gz", "spliced")
out.append(block("Real spliced streams (P2-47 block, 19 datasets)", R, "VE5b", [x for x in ("VE3", "VE3b", "fr80_q05", "P7s_native", "P3b_ungated") if x in R]))
U = load(D + "results/d2/usp_runs.jsonl.gz"); I = load(D + "results/d2/insects_runs.jsonl.gz")
refs = [a for a in U if a != "VE5b"]
out.append(block("D3 USP natural drift (8 files)", U, "VE5b", refs))
out.append(block("D2 Insects natural drift (10 files)", I, "VE5b", [a for a in I if a != "VE5b"]))
open(D + "confirmation/P3_17_FAMILY_DIAGNOSTICS.md", "w").write("\n".join(out))
print("\n".join(out))
