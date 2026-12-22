"""T10 analysis exactly as fixed in T10_PREREGISTRATION.md. Reads T10_RUNS.jsonl.gz, writes T10_RESULTS.md."""
import gzip
import json
from collections import defaultdict
from pathlib import Path
import numpy as np
from scipy.stats import beta

ROOT = Path(__file__).resolve().parents[3]
D = ROOT / "docs/promising_directions/ijcai27"
rows = [json.loads(l) for l in gzip.open(D / "T10_RUNS.jsonl.gz", "rt")]
by = defaultdict(dict)
for r in rows:
    by[(r["scn"], r["arm"])][r["seed"]] = r
SCN = sorted({r["scn"] for r in rows})
ARMS = ["Stop", "DISCERN_literal", "DISCERNmon", "Periodic", "Windowed", "DECuSum", "NativeDECuSum", "VE3", "VE4", "VE5b", "VE6", "O_onset"]
LABEL = {"Windowed": "Windowed (not alpha-allocated)", "NativeDECuSum": "NativeDECuSum (native detector, not alpha-valid)", "DISCERN_literal": "DISCERN_literal (own promotion; reference)", "O_onset": "O_onset (oracle; diagnostic)"}
rng = np.random.default_rng(0)


def paired(scn, a, b, f="cost"):
    ids = sorted(set(by[(scn, a)]) & set(by[(scn, b)]))
    return np.array([by[(scn, a)][i][f] - by[(scn, b)][i][f] for i in ids])


def boot(x, base=None, reps=2000):
    n = len(x); idx = rng.integers(0, n, (reps, n))
    m = x[idx].mean(axis=1) if base is None else x[idx].mean(axis=1) / base[idx].mean(axis=1)
    return float(np.percentile(m, 2.5)), float(np.percentile(m, 97.5))


def cp(k, n):
    return (0.0 if k == 0 else float(beta.ppf(0.025, k, n - k + 1)), 1.0 if k == n else float(beta.ppf(0.975, k + 1, n - k)))


def stats(scn, a):
    d = list(by[(scn, a)].values()); n = len(d)
    rev = [x for x in d if x["has_reversal"] and x["promoted"]]
    dl = [x["detect_delay"] for x in d if x["detected"]]
    return dict(n=n, cost=np.mean([x["cost"] for x in d]), se=np.std([x["cost"] for x in d], ddof=1) / np.sqrt(n), labels=np.mean([x["labels"] for x in d]),
                post=np.mean([x["post_labels"] for x in d]), sw=np.mean([x["switches"] for x in d]), loss=np.mean([x["pred_loss"] for x in d]),
                det=np.mean([x["detected"] for x in rev]) if rev else float("nan"), det_all=np.mean([x["detected"] for x in d if x["has_reversal"]]) if any(x["has_reversal"] for x in d) else float("nan"),
                delay=np.mean(dl) if dl else float("nan"), unn=np.mean([x["unnecessary_rb"] > 0 for x in d]), unn_k=sum(x["unnecessary_rb"] > 0 for x in d),
                exh=np.mean([x["exhausted"] for x in d]), prom=np.mean([x["promoted"] for x in d]))


L = ["# T10 results: final synthetic confirmation (fixed promotion), seeds 147000-147499", "",
     "Frozen by T10_PREREGISTRATION.md; one run; nothing retuned. 500 worlds per scenario and arm, all worlds analysed. Cost is mean net cost +- SE; detection is among promoted reversal worlds; 'unnecessary' is the share of worlds with at least one rollback in an event without a reversal.", ""]
S = {}
for scn in SCN:
    L += [f"## {scn}", "", "| arm | cost | labels | post-promotion labels | detection | detection (all reversal worlds) | delay (events) | unnecessary rollback share | switches | exhausted | promoted |", "|---|---|---|---|---|---|---|---|---|---|---|"]
    for a in ARMS:
        s = stats(scn, a); S[(scn, a)] = s
        L.append(f"| {LABEL.get(a, a)} | {s['cost']:.1f} +- {s['se']:.1f} | {s['labels']:.0f} | {s['post']:.0f} | {s['det']:.2f} | {s['det_all']:.2f} | {s['delay']:.0f} | {s['unn']:.3f} | {s['sw']:.2f} | {s['exh']:.2f} | {s['prom']:.2f} |")
    L.append("")
L += ["## Confirmatory comparisons", ""]
L += ["### C1 value of monitoring (VE5b minus Stop, share of Stop cost)", "", "| scenario | VE5b - Stop | share of Stop [95% CI] | claim (<= -8% and upper bound < 0) |", "|---|---|---|---|"]
for scn in ("S03_strong_early", "S04_strong_middle", "S05_strong_late", "S10_long_fixed_budget"):
    x = paired(scn, "VE5b", "Stop"); base = np.array([by[(scn, "Stop")][i]["cost"] for i in sorted(by[(scn, "Stop")])])
    ids = sorted(set(by[(scn, "VE5b")]) & set(by[(scn, "Stop")])); base = np.array([by[(scn, "Stop")][i]["cost"] for i in ids])
    sh = x.mean() / base.mean(); lo, hi = boot(x, base)
    L.append(f"| {scn} | {x.mean():+.1f} | {sh:+.3f} [{lo:+.3f}, {hi:+.3f}] | {'yes' if sh <= -0.08 and hi < 0 else 'no'} |")
L += ["", "### C2 cost ceiling in the stable world (S01)", "", "| arm | cost - Stop, share of Stop [95% CI] | unnecessary rollback share [Clopper-Pearson 95%] | ceiling met (<= +10% and upper bound <= 0.05) |", "|---|---|---|---|"]
scn = "S01_stable"
for a in ("VE5b", "VE3", "VE4", "DECuSum", "Periodic", "NativeDECuSum", "DISCERNmon", "Windowed", "VE6"):
    x = paired(scn, a, "Stop"); ids = sorted(set(by[(scn, a)]) & set(by[(scn, "Stop")])); base = np.array([by[(scn, "Stop")][i]["cost"] for i in ids])
    sh = x.mean() / base.mean(); lo, hi = boot(x, base); s = S[(scn, a)]; c0, c1 = cp(s["unn_k"], s["n"])
    L.append(f"| {LABEL.get(a, a)} | {sh:+.3f} [{lo:+.3f}, {hi:+.3f}] | {s['unn']:.3f} [{c0:.3f}, {c1:.3f}] | {'yes' if sh <= 0.10 and c1 <= 0.05 else 'no'} |")
L += ["", "### C3 comparator gate (VE5b against the strongest non-oracle comparator)", "", "| scenario | strongest comparator (lowest cost) | VE5b cost / comparator cost | paired diff share [95% CI] | labels ratio | detection VE5b / comparator | route | claim earned |", "|---|---|---|---|---|---|---|---|"]
earned = 0
for scn in ("S03_strong_early", "S04_strong_middle", "S05_strong_late"):
    comp = min(("VE4", "DECuSum", "NativeDECuSum", "Periodic", "DISCERNmon", "Windowed"), key=lambda a: S[(scn, a)]["cost"])
    ids = sorted(set(by[(scn, "VE5b")]) & set(by[(scn, comp)])); x = np.array([by[(scn, "VE5b")][i]["cost"] - by[(scn, comp)][i]["cost"] for i in ids]); base = np.array([by[(scn, comp)][i]["cost"] for i in ids])
    sh = x.mean() / base.mean(); lo, hi = boot(x, base); v, c = S[(scn, "VE5b")], S[(scn, comp)]
    half = (hi - lo) / 2 * base.mean()
    ra = sh <= -0.05 and hi < 0 and v["det"] >= c["det"] - 0.05
    rb = abs(v["labels"] / c["labels"] - 1) <= 0.10 and v["det"] - c["det"] >= 0.10
    rc = v["labels"] <= 0.85 * c["labels"] and abs(v["det"] - c["det"]) <= 0.05 and x.mean() <= half
    route = "a" if ra else "b" if rb else "c" if rc else "-"
    earned += route != "-"
    L.append(f"| {scn} | {comp} | {v['cost']:.1f} / {c['cost']:.1f} | {sh:+.3f} [{lo:+.3f}, {hi:+.3f}] | {v['labels'] / c['labels']:.2f} | {v['det']:.2f} / {c['det']:.2f} | {route} | {'yes' if route != '-' else 'no'} |")
L += ["", f"Gate: earned in {earned} of 3 scenarios, so the gate is **{'met' if earned >= 2 else 'partial' if earned == 1 else 'missed'}**." + ("" if earned >= 2 else " VE5b is reported as an illustrative heuristic, not as the best method; nothing is retuned."), ""]
L += ["### C4 direction check (VE5b minus Stop, exploratory)", "", "| scenario | VE5b - Stop [95% CI] |", "|---|---|"]
for scn in ("S02_weak_persistent", "S06_gradual", "S07_temporary_recovery", "S08_multiple_reversals", "S09_uncertain_onset", "S11_long_proportional_budget"):
    x = paired(scn, "VE5b", "Stop"); lo, hi = boot(x)
    L.append(f"| {scn} | {x.mean():+.1f} [{lo:+.1f}, {hi:+.1f}] |")
(D / "T10_RESULTS.md").write_text("\n".join(L) + "\n"); print("\n".join(L))
