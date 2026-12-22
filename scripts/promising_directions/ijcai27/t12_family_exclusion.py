"""T12: family-clustered effects of VE5b against reference arms on all natural-drift and spliced sources (existing data, no new runs).
Unit of independence: source family. Reports equal-dataset and equal-family weighting, medians, win rates, family-bootstrap intervals, leave-one-family-out and the exclusion of the largest-effect family, a forest plot, and a decision rule fixed in this file before reading the output."""
import gzip
import json
import collections
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams["pdf.fonttype"] = 42

ROOT = Path(__file__).resolve().parents[3]
D = ROOT / "docs/promising_directions/"
rng = np.random.default_rng(0)


def fam(src, name):
    if src == "spliced":
        if name.startswith("air_Dingling") or name.startswith("air_D") or name.startswith("air_S") or name.startswith("air_T") or name.startswith("air_W"):
            return "air (Beijing stations)"
        if name.startswith("elec_MT"): return "electricity (MT)"
        return name
    if src == "insects": return "insects"
    if src == "uci": return "UCI Beijing stations" if name.startswith("uci_beijing") else name
    return name


def load(path, kind=None):
    R = collections.defaultdict(lambda: collections.defaultdict(list))
    for l in gzip.open(path, "rt"):
        r = json.loads(l)
        if kind and r.get("kind") != kind: continue
        R[r["arm"]][(r["stream"], r["episode"], r["seed"])].append(r["cost"])
    return R


SRC = {"spliced": load(D / "sota/runs/n47_real.jsonl.gz", "spliced"), "insects": load(D / "results/d2/insects_runs.jsonl.gz"),
       "usp": load(D / "results/d2/usp_runs.jsonl.gz"), "uci": load(D / "results/d2/uci_runs.jsonl.gz")}
REFS = ["fr80_q05", "VE3b", "VE3", "P7s_stop", "discern_literal"]


def per_file(R, a, b):
    d = collections.defaultdict(list)
    for k in R[a]:
        if k in R[b]: d[k[0]].append(np.mean(R[a][k]) - np.mean(R[b][k]))
    return {f: float(np.mean(v)) for f, v in d.items()}


def boot(v, reps=4000):
    v = np.asarray(v, float)
    if len(v) < 2: return v.mean(), np.nan, np.nan
    bs = [v[rng.integers(0, len(v), len(v))].mean() for _ in range(reps)]
    return v.mean(), np.percentile(bs, 2.5), np.percentile(bs, 97.5)


def decide(m_ds, m_eq, ci_eq, loo_signs, n_fam):
    """Fixed decision rule: 'robust' if the equal-family estimate and every leave-one-family-out estimate keep the sign and the family-bootstrap interval excludes 0; 'concentrated' if the sign holds
    under every leave-one-family-out but the interval includes 0; 'driven by one family' if any leave-one-family-out flips the sign; 'null' if the equal-family estimate is within +-1 cost unit."""
    if n_fam < 3: return "not assessable (< 3 families)"
    if abs(m_eq) <= 1.0: return "null (|equal-family mean| <= 1)"
    if any(s != np.sign(m_eq) for s in loo_signs): return "driven by one family (sign flips under leave-one-family-out)"
    if ci_eq[0] > 0 or ci_eq[1] < 0: return "robust (sign stable, family interval excludes 0)"
    return "concentrated (sign stable, family interval includes 0)"


out = ["# T12 family-exclusion and leave-one-family-out (existing data, no new runs)", "",
       "Cost difference VE5b minus reference, averaged within file, then within family (file means), then across families. Negative favours VE5b. Families: Beijing air-quality stations are one family in every source; Insects is one family; each USP dataset is its own family; electricity meters are one family. 'DS' = equal weight per file, 'EQ' = equal weight per family; intervals bootstrap over families (4000 draws) and are undefined with fewer than two families.",
       "Decision rule (fixed in the script before the output was read): robust / concentrated / driven by one family / null as defined in `decide()`.", ""]
forest = []
for src, R in SRC.items():
    arms = set(R)
    out += [f"## {src}", "", "| reference | files | families | DS mean | EQ mean [95% CI] | median over files | win rate over files | EQ excluding largest family | worst leave-one-family-out | reading |", "|---|---|---|---|---|---|---|---|---|---|"]
    for b in REFS:
        if b not in arms or "VE5b" not in arms: continue
        pf = per_file(R, "VE5b", b)
        if not pf: continue
        fs = sorted(pf); fm = collections.defaultdict(list)
        for f in fs: fm[fam(src, f)].append(pf[f])
        fmean = {k: float(np.mean(v)) for k, v in fm.items()}; fk = sorted(fmean)
        ds = np.mean([pf[f] for f in fs]); eq, lo, hi = boot([fmean[k] for k in fk])
        big = max(fk, key=lambda k: abs(fmean[k])) if len(fk) > 1 else None
        ex = np.mean([fmean[k] for k in fk if k != big]) if big else np.nan
        loo = [np.mean([fmean[g] for g in fk if g != k]) for k in fk] if len(fk) > 1 else [eq]
        worst = (max(loo) if eq < 0 else min(loo))
        out.append(f"| {b} | {len(fs)} | {len(fk)} | {ds:+.2f} | {eq:+.2f} [{lo:+.2f}, {hi:+.2f}] | {np.median([pf[f] for f in fs]):+.2f} | {np.mean([pf[f] < 0 for f in fs]):.2f} | {ex:+.2f} | {worst:+.2f} | {decide(ds, eq, (lo, hi), [np.sign(x) for x in loo], len(fk))} |")
        if b in ("fr80_q05", "P7s_stop"): forest.append((src, b, fk, [fmean[k] for k in fk], eq, lo, hi))
    out.append("")
fig, axes = plt.subplots(1, 2, figsize=(7.0, 4.2), sharex=False)
for ax, ref in zip(axes, ("fr80_q05", "P7s_stop")):
    y = 0; ticks = []; labs = []
    for src, b, fk, vals, eq, lo, hi in forest:
        if b != ref: continue
        for k, v in zip(fk, vals):
            ax.plot(v, y, "o", ms=3, color="#444"); ticks.append(y); labs.append(k[:22]); y += 1
        ax.errorbar(eq, y, xerr=[[eq - lo if lo == lo else 0], [hi - eq if hi == hi else 0]], fmt="D", color="#d62728", ms=4); ticks.append(y); labs.append(f"{src}: EQ mean"); y += 2
    ax.axvline(0, color="k", lw=0.6); ax.set_yticks(ticks); ax.set_yticklabels(labs, fontsize=5); ax.invert_yaxis()
    ax.set_title(f"VE5b minus {ref}", fontsize=8); ax.set_xlabel("cost difference (negative favours VE5b)", fontsize=7); ax.tick_params(axis="x", labelsize=7)
plt.tight_layout(); fig.savefig(ROOT / "paper/figs/family_forest.pdf")
(D / "ijcai27/T12_FAMILY_EXCLUSION.md").write_text("\n".join(out) + "\n"); print("\n".join(out))
