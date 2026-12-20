"""P2-45 analysis: python n45_analysis.py > P2_45_RESULTS.md"""
import json, sys
from collections import defaultdict
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
import common_evaluator as ce  # noqa: E402
R = HERE.parents[2] / "docs/promising_directions/sota"
choice = json.load(open(R / "P2_45_FOLD_CHOICES.json"))
agg = defaultdict(lambda: defaultdict(list)); fam_of = {}
for l in open(R / "runs/n45_eval.jsonl"):
    r = json.loads(l); a = r["arm"]
    if a.startswith("VE5_"): a = "VE5b" if a == "VE5_0.3_3.0" else "LOFO"
    if a == "VE5b" and "VE5_%s_%s" % tuple(choice[r["family"]]) == "VE5_0.3_3.0": pass
    fam_of[r["stream"]] = r["family"]
    for m in ("cost", "labels", "detected", "false_rb"): agg[(r["kind"], a, r["stream"], r["episode"])][m].append(float(r[m]))
# families whose fold choice equals the frozen constants have LOFO == VE5b
for f, c in choice.items():
    if c == [0.3, 3.0]:
        for k in [k for k in list(agg) if k[1] == "VE5b" and fam_of[k[2]] == f]: agg[(k[0], "LOFO", k[2], k[3])] = agg[k]
ARMS = ["LOFO", "VE5b", "VE3", "VE3b", "fr80_q05", "P7s_native"]
streams = sorted(fam_of); fams = sorted(set(fam_of.values()))
eps = {s: sorted({k[3] for k in agg if k[2] == s}) for s in streams}
mean = lambda kind, a, s, m: np.mean([np.mean(agg[(kind, a, s, e)][m]) for e in eps[s]])
print("# P2-45 leave-one-family-out held-out result (prereg P2_45_PREREGISTRATION.md)\n")
print("Held-out: odd-indexed eligible episodes, new seeds 8000-8049. LOFO = VE5 with constants chosen from the other families (P2_45_FOLD_CHOICES.json); VE5b = frozen (0.3, 3.0). Independent families: %d (%s); %d streams. Families other than air_beijing and elec are single streams, so the family-level inference rests on few units.\n" % (len(fams), ", ".join(fams), len(streams)))
for kind in ("spliced", "control"):
    print("## %s: per-family mean cost (stream-equal weight inside a family)\n" % kind)
    print("| family | " + " | ".join(ARMS) + " |\n|---|" + "---|" * len(ARMS))
    for f in fams:
        st = [s for s in streams if fam_of[s] == f]
        print("| %s | " % f + " | ".join("%.1f" % np.mean([mean(kind, a, s, "cost") for s in st]) for a in ARMS) + " |")
    print("| **mean over families** | " + " | ".join("%.1f" % np.mean([np.mean([mean(kind, a, s, "cost") for s in streams if fam_of[s] == f]) for f in fams]) for a in ARMS) + " |")
    print("\n| arm | labels | detection | false rb/episode |\n|---|---|---|---|")
    for a in ARMS:
        print("| %s | %.1f | %.3f | %.3f |" % (a, np.mean([mean(kind, a, s, "labels") for s in streams]), np.mean([mean(kind, a, s, "detected") for s in streams]), np.mean([mean(kind, a, s, "false_rb") for s in streams])))
    print("\nLOFO minus reference (cluster bootstrap over FAMILIES; stream-level in brackets, pseudo-replicated):\n\n| ref | families: mean diff [95% CI] | streams: mean diff [95% CI] |\n|---|---|---|")
    rng = np.random.default_rng(0)
    for b in ARMS[1:]:
        dstream = {s: np.array([np.mean(agg[(kind, "LOFO", s, e)]["cost"]) - np.mean(agg[(kind, b, s, e)]["cost"]) for e in eps[s]]) for s in streams}
        dfam = {f: np.concatenate([dstream[s] for s in streams if fam_of[s] == f]) for f in fams}
        m1, l1, h1, _, _ = ce.cluster_bootstrap(dfam, rng); m2, l2, h2, _, _ = ce.cluster_bootstrap(dstream, rng)
        print("| %s | %+.2f [%+.2f, %+.2f] | %+.2f [%+.2f, %+.2f] |" % (b, m1, l1, h1, m2, l2, h2))
    print()
