"""D4 UCI analysis (confirmation/D4_UCI_PROTOCOL.md): python d4_uci_analysis.py uci_runs.jsonl[.gz] > tables.md. Unit of inference = file (family)."""
import gzip, json, sys
from collections import defaultdict
import numpy as np

path = sys.argv[1]
rows = [json.loads(l) for l in (gzip.open(path, "rt") if path.endswith(".gz") else open(path))]
ARMS = ["VE5b", "VE3", "VE3b", "fr80_q05", "P7s_native", "P3b_ungated", "P7s_stop", "discern_literal", "VE6"]
NAME = {"VE3b": "VE4", "fr80_q05": "front reserve", "P7s_native": "P7s native", "P3b_ungated": "ungated", "P7s_stop": "stop", "discern_literal": "DISCERN-literal"}
nm = lambda a: NAME.get(a, a)
agg = defaultdict(lambda: defaultdict(list))
for r in rows:
    for m in ("cost", "labels", "promoted", "rb_early", "rb_late"): agg[(r["stream"], r["episode"], r["arm"])][m].append(float(r[m]))
eps = sorted({(k[0], k[1]) for k in agg}); files = sorted({e[0] for e in eps})
E = lambda s, e, a, m: float(np.mean(agg[(s, e, a)][m]))
F = lambda s, a, m: float(np.mean([E(s, e, a, m) for ss, e in eps if ss == s]))
rng = np.random.default_rng(0)
print("# D4 UCI results: natural drift on %d independent datasets (protocol D4_UCI_PROTOCOL.md; seeds 11000-11049)\n" % len(files))
print("Rows %d; eligible episodes %d. File = unit of inference (mean over episodes and seeds within a file).\n" % (len(rows), len(eps)))
print("## Mean cost per file\n\n| file | episodes | " + " | ".join(nm(a) for a in ARMS) + " |\n|---|---|" + "---|" * len(ARMS))
for s in files:
    print("| %s | %d | " % (s.replace("uci_", ""), sum(1 for ss, _ in eps if ss == s)) + " | ".join("%.0f" % F(s, a, "cost") for a in ARMS) + " |")
print("| **mean over files** | | " + " | ".join("%.1f" % np.mean([F(s, a, "cost") for s in files]) for a in ARMS) + " |")
print("\n## Labels, promotion, rollbacks (mean over files)\n\n| arm | labels | promoted | rollbacks before event 1000 per episode | late rollbacks/ep (natural reversal) |\n|---|---|---|---|---|")
for a in ARMS: print("| %s | %.1f | %.2f | %.3f | %.3f |" % (nm(a), *[np.mean([F(s, a, m) for s in files]) for m in ("labels", "promoted", "rb_early", "rb_late")]))
print("\n## Paired VE5b minus reference (negative = VE5b cheaper); bootstrap over files\n\n| reference | mean diff [95% CI] | files VE5b cheaper |\n|---|---|---|")
for b in ARMS[1:]:
    d = np.array([F(s, "VE5b", "cost") - F(s, b, "cost") for s in files]); bs = [d[rng.integers(0, len(d), len(d))].mean() for _ in range(4000)]
    print("| %s | %+.2f [%+.2f, %+.2f] | %d / %d |" % (nm(b), d.mean(), np.percentile(bs, 2.5), np.percentile(bs, 97.5), (d < 0).sum(), len(d)))
late = sum(any(E(s, e, a, "rb_late") > 0 for a in ARMS) for s, e in eps)
print("\nEpisodes with a late rollback by at least one arm (natural reversal): %d of %d." % (late, len(eps)))
print("\n## Cheapest arm per file\n")
for s in files:
    c = {a: F(s, a, "cost") for a in ARMS}; best = min(c, key=c.get); print("- %s: %s (%.1f); VE5b %.1f" % (s.replace("uci_", ""), nm(best), c[best], c["VE5b"]))
