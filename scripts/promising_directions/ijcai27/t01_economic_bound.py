"""T01 (P3-14A): corrected economic necessary condition for monitoring after a certified promotion.

Model. Labels on queried disagreements are i.i.d. Bernoulli, P(d = -1) = q0 in the stable world (law P0) and q1 > q0 in the
reversal world (law P1), reversal prevalence pi, onset at promotion, H events remain, feedback delay D, excess loss per event
g1 = rho * (2 q1 - 1) in the reversal world, price c_q, switch cost c_s.
A monitor has false-rollback probability a under P0 and detection probability P under P1.

Net advantage over stop-at-verdict, upper bound:
  V(P, a) = pi * P * (g1 * (H - D) - c_s) - (1 - pi) * a * (c_s + g0 * ell) - c_q * (pi * kl(P, a) / KL1 + (1 - pi) * kl(a, P) / KL0)
with KL1 = KL(Bern(q1) || Bern(q0)), KL0 = KL(Bern(q0) || Bern(q1)); ell >= 0 a lower bound on the horizon lost by a false
rollback (ell = 0 always valid). Monitoring can pay only if max over a <= alpha, P of V is positive.
"""
import math
import json
import sys
from pathlib import Path


def kl_bern(x, y):
    def f(u, v):
        if u == 0.0:
            return 0.0
        if v == 0.0:
            return math.inf
        return u * math.log(u / v)
    return f(x, y) + f(1 - x, 1 - y)


def wald_labels(P, a, q0, q1):
    """Lower bounds on E1[N] and E0[N] (labels released before the decision)."""
    return kl_bern(P, a) / kl_bern(q1, q0), kl_bern(a, P) / kl_bern(q0, q1)


def spend_lb(pi, P, a, q0, q1, c_q):
    n1, n0 = wald_labels(P, a, q0, q1)
    return c_q * (pi * n1 + (1 - pi) * n0)


def advantage_ub(pi, P, a, H, q0, q1, rho=0.25, D=24, c_q=0.05, c_s=5.0, g0=0.0, ell=0.0):
    g1 = rho * (2 * q1 - 1)
    gross = pi * P * (g1 * max(H - D, 0) - c_s)
    harm = (1 - pi) * a * (c_s + g0 * ell)
    return gross - harm - spend_lb(pi, P, a, q0, q1, c_q)


def best_advantage(pi, H, q0, q1, alpha=0.05, grid=40, rounds=4, **kw):
    """Max over a in [0, alpha] and P in [a, 1] of the advantage upper bound: coarse grid, then repeated zooming around the best cell."""
    a_lo, a_hi, p_lo, p_hi = 0.0, alpha, 0.0, 1.0
    best = (-math.inf, None, None)
    for _ in range(rounds):
        for i in range(grid + 1):
            a = a_lo + (a_hi - a_lo) * i / grid
            for j in range(grid + 1):
                P = p_lo + (p_hi - p_lo) * j / grid
                if P < a:
                    continue
                v = advantage_ub(pi, P, a, H, q0, q1, **kw)
                if v > best[0]:
                    best = (v, P, a)
        _, Pb, ab = best
        da, dp = (a_hi - a_lo) / grid * 2, (p_hi - p_lo) / grid * 2
        a_lo, a_hi = max(0.0, ab - da), min(alpha, ab + da)
        p_lo, p_hi = max(0.0, Pb - dp), min(1.0, Pb + dp)
    return best


def label_free_value(pi, H, q1, alpha=0.05, rho=0.25, D=24, c_s=5.0, g0=0.0, ell=0.0, **_):
    """Value over stop-at-verdict of the best level-alpha policy that buys no labels: a blind rollback with probability x <= alpha.
    Linear in x, so the best is x = alpha when L > 0 and x = 0 otherwise."""
    g1 = rho * (2 * q1 - 1)
    L = pi * (g1 * max(H - D, 0) - c_s) - (1 - pi) * (c_s + g0 * ell)
    return alpha * max(L, 0.0)


def min_delta(pi, H, q0=0.5, alpha=0.05, fixed_P=None, info=False, **kw):
    """Smallest Delta = 2 q1 - 1 (with q1 > q0) at which the necessary condition can hold. fixed_P uses a = alpha, P = fixed_P."""
    def pos(delta):
        q1 = 0.5 + delta / 2
        if q1 <= q0:
            return False
        if fixed_P is not None:
            return advantage_ub(pi, fixed_P, alpha, H, q0, q1, **kw) > 0
        v = best_advantage(pi, H, q0, q1, alpha=alpha, **kw)[0]
        if info:   # value of the labels: beat the best label-free level-alpha policy
            return v - label_free_value(pi, H, q1, alpha=alpha, **kw) > 1e-9
        return v > 1e-12
    lo, hi = max(2 * q0 - 1, 0.0) + 1e-6, 1.0
    if not pos(hi):
        return math.nan
    for _ in range(40):
        mid = (lo + hi) / 2
        lo, hi = (lo, mid) if pos(mid) else (mid, hi)
    return hi


def old_min_delta(pi, H, rho=0.25, D=24, c_q=0.05, c_s=5.0, P=0.8, alpha=0.05):
    """The superseded Proposition 5: no (1 - pi) terms, spend not weighted by pi."""
    def pos(delta):
        q1 = 0.5 + delta / 2
        return pi * P * (rho * delta * (H - D) - c_s) - c_q * kl_bern(P, alpha) / kl_bern(q1, 0.5) > 0
    lo, hi = 1e-6, 1.0
    if not pos(hi):
        return math.nan
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (lo, mid) if pos(mid) else (mid, hi)
    return hi


def tables():
    out = {}
    for q0 in (0.5, 0.4):
        rows = []
        for pi in (0.05, 0.25, 0.5, 0.8, 1.0):
            for H in (300, 1000, 3000):
                rows.append(dict(pi=pi, H=H, q0=q0,
                                 new_any_P=min_delta(pi, H, q0=q0),
                                 label_free=min(1.0, 5.0 / (pi * 0.25 * (H - 24))),
                                 new_P08=min_delta(pi, H, q0=q0, fixed_P=0.8),
                                 old_P08=old_min_delta(pi, H) if q0 == 0.5 else None))
        out[f"q0={q0}"] = rows
    return out


if __name__ == "__main__":
    t = tables()
    dest = Path(__file__).resolve().parents[3] / "docs" / "promising_directions" / "ijcai27"
    dest.mkdir(parents=True, exist_ok=True)
    (dest / "T01_BREAKEVEN.json").write_text(json.dumps(t, indent=1))
    lines = ["# T01 break-even tables (minimal Delta = 2 q1 - 1 for which the corrected necessary condition can hold)", "",
             "Parameters: c_q 0.05, rho 0.25, D 24, c_s 5, alpha 0.05, g0 ell = 0 (valid for every detector). `vs stop, any monitor`: maximum over a <= alpha and P of the advantage over stop-at-verdict; at high pi this is the break-even of a label-free blind rollback (g (H - D) > c_s / pi), where the labels play no role; `label-free break-even`: c_s / (pi rho (H - D)), the Delta at which a rollback that uses no labels breaks even; the first column falls below it only where the label-spend term binds (pi <= 0.5) and equals it up to rounding at pi >= 0.8, where the bound cannot exclude buying a small amount of information; `P=0.8`: a = alpha, P = 0.8; `old`: superseded Proposition 5 at P = 0.8. NaN: no Delta <= 1 works.", ""]
    for k, rows in t.items():
        lines += [f"## stable world {k}", "", "| pi | H | vs stop, any monitor | label-free break-even | vs stop, P=0.8 | old, P=0.8 |", "|---|---|---|---|---|---|"]
        for r in rows:
            f = lambda x: "-" if x is None else f"{x:.3f}"
            lines.append(f"| {r['pi']} | {r['H']} | {f(r['new_any_P'])} | {f(r['label_free'])} | {f(r['new_P08'])} | {f(r['old_P08'])} |")
        lines.append("")
    (dest / "T01_BREAKEVEN.md").write_text("\n".join(lines))
    print("\n".join(lines))
