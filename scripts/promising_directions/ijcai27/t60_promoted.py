"""T60 per T60_PREREGISTRATION.md."""
"""T51 analysis per T51_PROTOCOL.md: prevalence and matched break-even on four new families, alone and pooled with the 11 registered families."""
import collections, gzip, json, sys
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import t11_prevalence as P, t13_breakeven as T13  # noqa: E402
ROOT = HERE.parents[2]; D = ROOT / "docs/promising_directions/ijcai27"; R = ROOT / "docs/promising_directions/results/d2"
meta = json.load(open(D / "T51_STREAMS.json"))


def load(path):
    out = collections.defaultdict(dict)
    for l in gzip.open(path, "rt"):
        r = json.loads(l); out[(r["stream"], r["episode"], r["arm"])][r["seed"]] = r
    return out


new, old = load(D / "T51_RUNS.jsonl.gz"), load(D / "T28_RUNS.jsonl.gz")
gt_old = P.ground_truth()
gt_new = {}
for name, m in meta.items():
    if not m["valid"]: continue
    z = np.load(R / f"{name}.npz")
    for ep in m["eligible_episodes"]: gt_new[(name, ep)] = P.episode_stats(z, ep)


def fam(n): return n[4:] if n.startswith("t51_") else T13.fam(n)


def diffs(runs, gt):
    return {k: np.mean([r["cost"] for r in runs[(*k, "VE5b")].values()]) - np.mean([r["cost"] for r in runs[(*k, "StopMatched")].values()]) for k in gt if (*k, "VE5b") in runs}


dn, do = diffs(new, gt_new), diffs(old, gt_old)
rows = [(k, dn[k], gt_new[k]) for k in dn] + [(k, do[k], gt_old[k]) for k in do]
newrows = rows[:len(dn)]
rows = [(k, dn[k], gt_new[k]) for k in dn] + [(k, do[k], gt_old[k]) for k in do]


def be(sel):
    rev = [r for r in sel if r[2]["main"]]; non = [r for r in sel if not r[2]["main"]]
    if not rev or not non: return None
    g, e = np.mean([-r[1] for r in rev]), np.mean([r[1] for r in non])
    return (e / (g + e) if g > 0 and g + e > 0 else float("nan")), g, e, len(rev) / len(sel)


def prom_share(k):
    runs = (new if k in dn else old)[(*k, "VE5b")].values()
    return np.mean([r["promoted"] for r in runs]), runs


prom = [r for r in rows if prom_share(r[0])[0] >= 0.5]
b_all, b_p = be(rows), be(prom)
L = ["# T60 results: promoted episodes and time resolution", "", "Preregistration: T60_PREREGISTRATION.md.", "",
     f"Episodes {len(rows)}; promoted in at least half of seeds: {len(prom)} ({len(prom)/len(rows):.2f}).", "",
     "| subset | episodes | pi* | g | e | prevalence |", "|---|---|---|---|---|---|",
     f"| all | {len(rows)} | {b_all[0]:.3f} | {b_all[1]:.1f} | {b_all[2]:.1f} | {b_all[3]:.3f} |", f"| promoted | {len(prom)} | {b_p[0]:.3f} | {b_p[1]:.1f} | {b_p[2]:.1f} | {b_p[3]:.3f} |", ""]
by = collections.defaultdict(list)
for r in prom: by[fam(r[0][0])].append(r)
fp = np.mean([np.mean([r[2]["main"] for r in v]) for v in by.values()])
L.append(f"Family-weighted prevalence among promoted episodes: {fp:.3f} over {len(by)} families.")
tp, rbs, dl = [], [], []
for r in prom:
    if not r[2]["main"]: continue
    runs = list((new if r[0] in dn else old)[(*r[0], "VE5b")].values())
    pr = [x for x in runs if x["promoted"]]
    tp.append(np.mean([x["t_prom"] for x in pr])); rbs.append(np.mean([x["n_rb"] > 0 for x in pr]))
L += ["", f"Promoted reversal episodes (n = {len(tp)}): mean promotion event {np.mean(tp):.0f}, share of promoted seeds with a rollback {np.mean(rbs):.2f}." if tp else "No promoted reversal episodes."]
(D / "T60_RESULTS.md").write_text("\n".join(L) + "\n"); print("\n".join(L))
