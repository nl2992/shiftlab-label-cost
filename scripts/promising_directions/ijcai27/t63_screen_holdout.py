"""T63 per T63_PREREGISTRATION.md."""
import collections, sys
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
src = open(HERE / "t59_holdout.py").read()
exec(compile(src[:src.index("def be(sel):")], "t59_head", "exec"))   # reuses loading of runs, gt and rows (variables rows, fam, dn, new, old, gt_new, gt_old, P, D)
from t01_economic_bound import best_advantage  # noqa: E402
byfam = collections.defaultdict(list)
for r in rows: byfam[fam(r[0][0])].append(r)
dev, hold = {}, {}
for f, rs in byfam.items():
    rs = sorted(rs, key=lambda r: (r[0][0], r[0][1])); k = len(rs) // 2
    dev[f], hold[f] = rs[:k], rs[k:]
allrev = [r for f in dev for r in dev[f] if r[2]["main"]]
q1_pool = max(0.5 + 1e-3, np.sum([r[2]["lose_share"] * r[2]["n_dis"] for r in allrev]) / max(np.sum([r[2]["n_dis"] for r in allrev]), 1))
def lose(rs): return np.sum([r[2]["lose_share"] * r[2]["n_dis"] for r in rs]) / max(np.sum([r[2]["n_dis"] for r in rs]), 1)
out = []; excluded = []
for f in sorted(byfam):
    d, h = dev[f], hold[f]
    if len(byfam[f]) < 4: excluded.append((f, len(byfam[f]))); continue
    k = sum(r[2]["main"] for r in d); pi = (k + 0.5) / (len(d) + 1); rho = np.mean([r[2]["n_dis"] for r in d]) / 1000.0
    non = [r for r in d if not r[2]["main"]]; rev = [r for r in d if r[2]["main"]]
    q0 = lose(non) if non else 0.5; q0 = min(q0, 0.5)
    q1 = max(0.5 + 1e-3, lose(rev)) if rev else q1_pool
    V = best_advantage(pi, 730, q0, q1, alpha=0.05, rho=rho, D=24, c_q=0.05, c_s=5.0)[0]
    gross = pi * (rho * (2 * q1 - 1) * (730 - 24) - 5.0)
    realised = float(np.mean([-r[1] for r in h])); devsav = float(np.mean([-r[1] for r in d]))
    out.append(dict(family=f, n_dev=len(d), n_hold=len(h), pi=pi, rho=rho, q0=q0, q1=q1, V=V, gross=gross, realised=realised, devsav=devsav))
def spearman(x, y):
    rx, ry = np.argsort(np.argsort(x)), np.argsort(np.argsort(y)); return float(np.corrcoef(rx, ry)[0, 1])
def perm(x, y, n=10000):
    rng = np.random.default_rng(0); s = spearman(x, y); return s, float(np.mean([spearman(x, rng.permutation(y)) >= s for _ in range(n)]))
y = [o["realised"] for o in out]
L = ["# T63 results: a bound frozen on earlier episodes against held-out matched savings", "", f"Preregistration: T63_PREREGISTRATION.md. Pooled development q1 for families without a reversal: {q1_pool:.3f}. Excluded (fewer than 4 episodes): {excluded}.", "",
     "| family | dev/hold episodes | pi_hat | rho_hat | q0_hat | q1_hat | V* (frozen) | gross term | realised hold-out saving | dev saving |", "|---|---|---|---|---|---|---|---|---|---|"]
for o in out: L.append(f"| {o['family']} | {o['n_dev']}/{o['n_hold']} | {o['pi']:.3f} | {o['rho']:.3f} | {o['q0']:.2f} | {o['q1']:.2f} | {o['V']:.2f} | {o['gross']:.2f} | {o['realised']:+.1f} | {o['devsav']:+.1f} |")
for lab, key in (("V*", "V"), ("gross term", "gross"), ("development mean saving", "devsav")):
    s, p = perm([o[key] for o in out], y); L.append(f"\nSpearman({lab}, realised hold-out saving) = {s:+.3f}, one-sided permutation p = {p:.3f} over {len(out)} families.")
ex = [(o["family"], o["realised"], o["V"]) for o in out if o["realised"] > o["V"]]
L.append(f"\nFamilies whose realised hold-out saving exceeds the frozen V*: {len(ex)} of {len(out)}" + (": " + ", ".join(f"{a} ({b:+.1f} vs {c:.2f})" for a, b, c in ex) if ex else "."))
(D / "T63_RESULTS.md").write_text("\n".join(L) + "\n"); print("\n".join(L))
