"""D2 Insects analysis: python d2_insects_analysis.py docs/promising_directions/results/d2/insects_runs.jsonl[.gz] > tables.md"""
import gzip, json, sys
from collections import defaultdict
import numpy as np

path = sys.argv[1]
rows = [json.loads(l) for l in (gzip.open(path, "rt") if path.endswith(".gz") else open(path))]
ARMS = ["VE5b", "VE3", "VE3b", "fr80_q05", "P7s_native", "P3b_ungated", "P7s_stop", "discern_literal"]
agg = defaultdict(lambda: defaultdict(list))
for r in rows:
    k = (r["stream"], r["episode"], r["arm"])
    for m in ("cost", "labels", "promoted", "rb_early", "rb_late"): agg[k][m].append(float(r[m]))
eps = sorted({(k[0], k[1]) for k in agg}); streams = sorted({e[0] for e in eps})
E = lambda s, e, a, m: float(np.mean(agg[(s, e, a)][m]))
rng = np.random.default_rng(0)
print("# D2 Insects: natural-drift streams, frozen arms (protocol D2_INSECTS_PROTOCOL.md; seeds 9000-9099)\n")
print("Rows %d; eligible episodes %d over %d files (one independent sensor family). Means are over episodes (mean over seeds first).\n" % (len(rows), len(eps), len(streams)))
print("## Pooled (episode-weighted)\n\n| arm | cost | labels | promoted | rollbacks before event 1000 per episode | late rollbacks/ep (natural reversal detected) |\n|---|---|---|---|---|---|")
for a in ARMS:
    print("| %s | %.1f | %.1f | %.2f | %.3f | %.3f |" % (a, *[np.mean([E(s, e, a, m) for s, e in eps]) for m in ("cost", "labels", "promoted", "rb_early", "rb_late")]))
print("\n## File-equal-weight cost\n\n| file | episodes | " + " | ".join(ARMS) + " |\n|---|---|" + "---|" * len(ARMS))
for s in streams:
    ee = [e for ss, e in eps if ss == s]
    print("| %s | %d | " % (s, len(ee)) + " | ".join("%.0f" % np.mean([E(s, e, a, "cost") for e in ee]) for a in ARMS) + " |")
print("| **mean over files** | | " + " | ".join("%.1f" % np.mean([np.mean([E(s, e, a, "cost") for ss, e in eps if ss == s]) for s in streams]) for a in ARMS) + " |")
print("\n## Paired VE5b minus reference (negative = VE5b cheaper); episode-level bootstrap 95% CI (descriptive: episodes within a file are dependent, files share one family)\n\n| ref | pooled diff [CI] | file-equal-weight diff | files VE5b cheaper |\n|---|---|---|---|")
for b in ARMS[1:]:
    d = np.array([E(s, e, "VE5b", "cost") - E(s, e, b, "cost") for s, e in eps])
    bs = [d[rng.integers(0, len(d), len(d))].mean() for _ in range(4000)]
    pf = {s: np.mean([d[i] for i, (ss, _) in enumerate(eps) if ss == s]) for s in streams}
    print("| %s | %+.2f [%+.2f, %+.2f] | %+.2f | %d / %d |" % (b, d.mean(), np.percentile(bs, 2.5), np.percentile(bs, 97.5), np.mean(list(pf.values())), sum(v < 0 for v in pf.values()), len(streams)))
late = {(s, e): any(E(s, e, a, "rb_late") > 0 for a in ARMS) for s, e in eps}
prom = {(s, e): any(E(s, e, a, "promoted") > 0 for a in ARMS) for s, e in eps}
print("\nEpisodes with a late rollback by at least one arm (natural reversal visible to a policy): %d of %d (promoted by at least one arm: %d)." % (sum(late.values()), len(eps), sum(prom.values())))
print("\n## Where VE5b is not cheapest: files where another arm beats it (file-equal-weight)\n")
for s in streams:
    ee = [e for ss, e in eps if ss == s]; c = {a: np.mean([E(s, e, a, "cost") for e in ee]) for a in ARMS}; best = min(c, key=c.get)
    if best != "VE5b": print("- %s: best %s (%.1f) vs VE5b (%.1f)" % (s, best, c[best], c["VE5b"]))
