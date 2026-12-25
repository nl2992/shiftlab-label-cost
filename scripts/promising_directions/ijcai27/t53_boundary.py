"""T53 (V2 item 5.4): the economic necessary condition in interpretable special cases, parameter sensitivity of its boundary, and delay / false-rollback dependence.
Analytic and numeric, no random seeds. Base point: q0 = 0.5 (worst case for the stable challenger), pi 0.05, H 2000 events, rho 0.25, D 24, c_q 0.05, c_s 5, alpha 0.05."""
import json, math, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from t01_economic_bound import min_delta, best_advantage, advantage_ub, label_free_value  # noqa: E402
OUT = HERE.parents[2] / "docs/promising_directions/ijcai27"
BASE = dict(pi=0.05, H=2000, q0=0.5, alpha=0.05, rho=0.25, D=24, c_q=0.05, c_s=5.0)


def md(**kw):
    a = {**BASE, **kw}
    return min_delta(a.pop("pi"), a.pop("H"), q0=a.pop("q0"), alpha=a.pop("alpha"), **a)


L = ["# T53: the economic necessary condition, simplified, with sensitivities", "", "Analytic and numeric; no seeds. Delta = 2 q1 - 1 is the reversal strength; the table entries are the smallest Delta at which Proposition 5 can hold (nan: never).",
     f"Base point: {BASE}.", "", "## Special cases (closed forms, checked against the numeric boundary)", "",
     "Let g = rho * Delta (excess loss per event while reversed), gross = pi * P * (g (H - D) - c_s) and harm = (1 - pi) a (c_s + g0 ell), spend = c_q (pi kl(P,a)/KL1 + (1 - pi) kl(a,P)/KL0).",
     "1. Free labels and no false rollback (c_q = 0, a = 0, P = 1): the condition reduces to rho * Delta * (H - D) > c_s, that is H > D + c_s / (rho Delta): the horizon must outlast the delay plus the switch cost divided by the per-event excess loss. Prevalence drops out.",
     "2. Immediate feedback (D = 0): same with D = 0.", "3. Zero switch cost (c_s = 0): the gross term is positive for any Delta > 0 and the condition is carried by the spend term, c_q kl(P,a)/KL1 against pi P rho Delta H.",
     "4. Rare reversals (pi small): the spend on stable worlds, c_q (1 - pi) kl(a,P)/KL0, does not vanish while the gross term scales with pi, so a small a and a large P must be traded; the label-free benchmark alpha * max(L, 0) with L = pi (g (H - D) - c_s) - (1 - pi) c_s is then the reference.", ""]
# check case 1 numerically
rows = []
for H in (100, 300, 1000, 3000):
    for delta in (0.2, 0.4, 0.8):
        cf = BASE["D"] + BASE["c_s"] / (BASE["rho"] * delta)
        v = advantage_ub(1.0, 1.0 - 1e-12, 1e-12, H, 0.5, 0.5 + delta / 2, rho=BASE["rho"], D=BASE["D"], c_q=0.0, c_s=BASE["c_s"])
        rows.append((H, delta, cf, v, (H > cf) == (v > 0)))
L += ["Check of case 1 (c_q 0, a 0, P 1, pi 1): H, Delta, closed-form horizon, numeric bound, sign agrees", "", "| H | Delta | D + c_s/(rho Delta) | V | agrees |", "|---|---|---|---|---|"]
L += [f"| {H} | {d} | {cf:.0f} | {v:.1f} | {a} |" for H, d, cf, v, a in rows]
L += ["", "## Sensitivity of the boundary (elasticities of the smallest Delta, by finite difference at the base point)", "", "| parameter | base | smallest Delta at base | elasticity d log Delta / d log x |", "|---|---|---|---|"]
b0 = md()
for k in ("pi", "H", "rho", "D", "c_q", "c_s", "alpha"):
    x = BASE[k]; hi = md(**{k: x * 1.1}); lo = md(**{k: x * 0.9})
    el = (math.log(hi) - math.log(lo)) / (math.log(1.1) - math.log(0.9)) if hi == hi and lo == lo else float("nan")
    L.append(f"| {k} | {x} | {b0:.3f} | {el:.2f} |")
L += ["", "## Dependence on delay and on the false-rollback tolerance", "", "| D (events) | " + " | ".join(f"alpha {a}" for a in (0.01, 0.025, 0.05, 0.10)) + " |", "|---|---|---|---|---|"]
for D in (0, 4, 8, 24, 100, 300):
    L.append(f"| {D} | " + " | ".join(f"{md(D=D, alpha=a):.3f}" for a in (0.01, 0.025, 0.05, 0.10)) + " |")
L += ["", "## Smallest Delta over prevalence and horizon (q0 0.5, base prices)", "", "| pi | " + " | ".join(f"H {h}" for h in (300, 1000, 3000, 10000)) + " |", "|---|---|---|---|---|"]
data = {}
for pi in (0.01, 0.025, 0.05, 0.1, 0.25, 0.5):
    vals = [md(pi=pi, H=h) for h in (300, 1000, 3000, 10000)]
    L.append(f"| {pi} | " + " | ".join(("nan" if v != v else f"{v:.3f}") for v in vals) + " |")
L += ["", "Reading. The boundary is driven by horizon, prevalence and per-event excess loss (elasticities about -0.6 each) and, more weakly, by the switch cost (0.39) and the label price (0.20). It is insensitive to the false-rollback tolerance alpha because the maximiser of the bound sits at a false-rollback probability well inside the allowed range, and nearly insensitive to the delay until the delay is a sizeable share of the horizon (Delta 0.137 at D 24, 0.141 at 100, 0.150 at 300). The bound is necessary only: the measured regimes of T48 are smaller than the region it allows."]
(OUT / "T53_RESULTS.md").write_text("\n".join(L) + "\n"); print("\n".join(L))
