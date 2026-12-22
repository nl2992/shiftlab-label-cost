"""T14 analysis per T14_PROTOCOL.md: reversal prevalence and paired arm costs on the three new families. python t14_analysis.py RUNS.jsonl"""
import gzip, json, sys
from collections import defaultdict
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(Path(__file__).parent))
from t11_prevalence import episode_stats, VARS  # noqa: E402

D = ROOT / "docs/promising_directions/ijcai27"
R = ROOT / "docs/promising_directions/results/d2"
meta = json.load(open(D / "T14_STREAMS.json"))
runs = defaultdict(lambda: defaultdict(list))
for line in (gzip.open(sys.argv[1], "rt") if sys.argv[1].endswith(".gz") else open(sys.argv[1])):
    r = json.loads(line); runs[(r["stream"], r["episode"])][r["arm"]].append((r["seed"], r["cost"]))
L = ["# T14 results: three new independent natural-drift families", "",
     "Protocol `T14_PROTOCOL.md` (written before any loss was computed). Recipe, eligibility and definitions as D4 and T11. Query seeds 11000 to 11049 are paired; the unit of inference is the family, so only the family count (3) and the episode counts below are reported, with no interval across families.", "",
     "## Streams", "", "| family | rows | episodes | eligible | err incumbent | err challenger | eligible disagreement | positive rate | valid |", "|---|---|---|---|---|---|---|---|---|"]
for k, m in meta.items():
    L.append(f"| {k} | {m['rows']} | {m['episodes']} | {len(m['eligible_episodes'])} | {m['mean_err_f0']:.3f} | {m['mean_err_f1']:.3f} | {m['disagreement_rate_eligible']:.3f} | {m['pos_rate']:.3f} | {m['valid']} |")
gt = {}
for k, m in meta.items():
    z = np.load(R / f"{k}.npz")
    for ep in m["eligible_episodes"]:
        gt[(k, ep)] = episode_stats(z, ep)
L += ["", "## Reversal prevalence (policy-independent, events [1000, 2000))", "", "| family | eligible | loose | main | strict | main share |", "|---|---|---|---|---|---|"]
tot = defaultdict(int)
for k in meta:
    ks = [e for e in gt if e[0] == k]
    c = {v: sum(gt[e][v] for e in ks) for v in VARS}
    for v in VARS: tot[v] += c[v]
    L.append(f"| {k} | {len(ks)} | {c['loose']} | {c['main']} | {c['strict']} | {c['main'] / max(len(ks), 1):.3f} |")
n = len(gt)
L.append(f"| pooled | {n} | {tot['loose']} | {tot['main']} | {tot['strict']} | {tot['main'] / n:.3f} |")
fam_main = [np.mean([gt[e]["main"] for e in gt if e[0] == k]) for k in meta]
L += ["", f"Family-equal mean main share {np.mean(fam_main):.3f}; the break-even prevalence in T13 is 0.20, and the earlier 11-family pooled estimate is 6.3% [2.1%, 17.0%].", ""]
L += ["## Paired arm cost per episode (mean over 50 seeds; lower is better)", "", "| family | episodes | VE5b | VE3 | P3b_ungated | P7s_stop | VE5b - Stop (mean per episode) | episodes VE5b cheaper than Stop |", "|---|---|---|---|---|---|---|---|"]
allv, per = [], {}
for k in meta:
    eps = [e for e in runs if e[0] == k]
    mc = {a: np.array([np.mean([c for _, c in runs[e][a]]) for e in eps]) for a in ("VE5b", "VE3", "P3b_ungated", "P7s_stop")}
    diff = mc["VE5b"] - mc["P7s_stop"]; allv += list(diff); per[k] = diff
    L.append(f"| {k} | {len(eps)} | " + " | ".join(f"{mc[a].mean():.1f}" for a in mc) + f" | {diff.mean():+.1f} | {(diff < 0).sum()} / {len(diff)} |")
allv = np.array(allv)
L.append(f"| pooled | {len(allv)} | | | | | {allv.mean():+.1f} | {(allv < 0).sum()} / {len(allv)} |")
L += ["", "Positive VE5b - Stop means VE5b costs more than stopping at the verdict (the earlier pooled estimate on natural drift was +5.7 per episode)."]
(D / "T14_RESULTS.md").write_text("\n".join(L) + "\n")
print("\n".join(L))
