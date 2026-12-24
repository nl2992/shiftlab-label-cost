"""T47 per T46_T47_PREREGISTRATION.md: Proposition 6 lower bound against the T43 final-seed savings."""
import re, sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
import t01_economic_bound as E  # noqa: E402
ROOT = Path(__file__).resolve().parents[3]; D_ = ROOT / "docs/promising_directions/ijcai27"
H, B, DL, CQ, CS, AL, Q0, LAMS = 500, 120, 6, 0.10, 5.0, 0.05, 0.3, [i / 10 for i in range(1, 10)]


def lower(pi, q1):
    g = 2 * q1 - 1; best = -1e9; arg = None
    if g * (H - B - DL) < CS: return float("nan"), None
    kap = np.log(len(LAMS) / AL)
    for lam in LAMS:
        mu = q1 * np.log(1 + lam) + (1 - q1) * np.log(1 - lam)
        if mu <= 0 or B * mu <= kap: continue
        r = np.log((1 + lam) / (1 - lam)); p = np.exp(-2 * (B * mu - kap) ** 2 / (B * r * r))
        v = pi * ((1 - p) * (g * (H - DL) - CS) - g * (kap + np.log(1 + lam)) / mu) - CQ * B - (1 - pi) * AL * (CS + max(1 - 2 * Q0, 0) * H)
        if v > best: best, arg = v, lam
    return (best if arg is not None else float("nan")), arg


fin = {}; txt = (D_ / "T43_RESULTS.md").read_text().split("## Final seeds 179000")[1]
for ln in txt.splitlines():
    c = [x.strip() for x in ln.split("|")]
    try: fin[(float(c[1]), round(1 - float(c[2]), 2))] = (float(c[3].split("+-")[0]), float(c[3].split("+-")[1]))
    except (ValueError, IndexError): pass
assert len(fin) == 9
L = ["# T47 Proposition 6 lower bound for the certified burst policy (B 120, H 500, d 6 steps, mixture bet over 0.1..0.9)", "",
     "| pi | q1 | lambda | lower bound | T43 saving +- SE | Prop. 5 bound | bound / lower bound | check |", "|---|---|---|---|---|---|---|---|"]
viol = 0; ok2 = 0; pos = 0
for pi in (0.05, 0.25, 0.5):
    for p1 in (0.15, 0.3, 0.4):
        q1 = round(1 - p1, 2); lb, lam = lower(pi, q1); s, se = fin[(pi, p1)]
        bd = E.best_advantage(pi, 2000, Q0, q1, alpha=0.05, c_q=CQ)[0]
        bad = lb == lb and lb > s + 2 * se; viol += bad
        if lb == lb and lb > 0:
            pos += 1; ok2 += bd / lb <= 2
        L.append(f"| {pi} | {q1} | {lam if lam else '-'} | {('%.1f' % lb) if lb == lb else 'vacuous'} | {s:.1f} +- {se:.1f} | {bd:.1f} | {('%.2f' % (bd / lb)) if lb == lb and lb > 0 else '-'} | {'VIOLATION' if bad else 'ok'} |")
L += ["", f"Violations (lower bound above saving by more than 2 SE): {viol}. Cells with positive lower bound: {pos}; of these bound / lower bound at most 2: {ok2}.",
      "Reading (preregistered): " + ("check passed; the proposition is stated with the cells above" if viol == 0 else "VIOLATION: statement or proof in error; do not state")]
(D_ / "T47_RESULTS.md").write_text("\n".join(L) + "\n"); print("\n".join(L))
