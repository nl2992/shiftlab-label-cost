"""P2-45 per-fold selection from the other families only."""
import json
from collections import defaultdict
from pathlib import Path
import numpy as np
R = Path(__file__).resolve().parents[3] / "docs/promising_directions/sota"
agg = defaultdict(list)   # (family, stream, episode, kind, arm) -> costs over seeds
for l in open(R / "runs/n45_sel.jsonl"):
    r = json.loads(l); agg[(r["family"], r["stream"], r["episode"], r["kind"], r["arm"])].append(r["cost"])
arms = sorted({k[4] for k in agg}); fams = sorted({k[0] for k in agg})
def crit(arm, fam_set):
    vals = []
    for f in fam_set:
        st = sorted({k[1] for k in agg if k[0] == f})
        per = []
        for s in st:
            eps = sorted({k[2] for k in agg if k[1] == s})
            per.append(np.mean([(np.mean(agg[(f, s, e, "spliced", arm)]) + np.mean(agg[(f, s, e, "control", arm)])) / 2 for e in eps]))
        vals.append(np.mean(per))
    return float(np.mean(vals))
choice = {}; out = ["# P2-45 selection (even-indexed eligible episodes, seeds 0-19; criterion = mean over families of (spliced + control)/2 net cost; lower is better)\n", "Families: %s\n" % ", ".join(fams)]
allc = {a: crit(a, fams) for a in arms}
out.append("All-family criterion: " + ", ".join("%s=%.2f" % (a.replace("VE5_", ""), allc[a]) for a in arms) + "\n")
out.append("| held-out family | chosen (p1_ref, start) | criterion of chosen | criterion of frozen (0.3,3.0) | spread (max-min over grid) | differs from frozen |\n|---|---|---|---|---|---|")
for F in fams:
    others = [f for f in fams if f != F]; c = {a: crit(a, others) for a in arms}; b = min(c, key=c.get)
    _, p, s = b.split("_"); choice[F] = [float(p), float(s)]
    out.append("| %s | (%s, %s) | %.2f | %.2f | %.2f | %s |" % (F, p, s, c[b], c["VE5_0.3_3.0"], max(c.values()) - min(c.values()), "yes" if b != "VE5_0.3_3.0" else "no"))
(R / "P2_45_FOLD_CHOICES.json").write_text(json.dumps(choice, indent=1)); (R / "P2_45_SELECTION.md").write_text("\n".join(out) + "\n")
print("\n".join(out))
