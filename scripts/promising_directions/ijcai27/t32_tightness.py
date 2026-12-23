"""T32 per T32_PREREGISTRATION.md: Proposition 5 bound against the optimum when the reversal holds from the promotion."""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
import t01_economic_bound as E  # noqa: E402
ROOT = Path(__file__).resolve().parents[3]
H, B, Q0, CQ, CS, GRID = 500, 120, 0.3, 0.10, 5.0, 801


def solve0(pi, q1):
    Z = np.linspace(0, 1, GRID); V = np.zeros((GRID, B + 1))
    pl = Z * q1 + (1 - Z) * Q0
    zl = Z * q1 / np.maximum(pl, 1e-300); zw = Z * (1 - q1) / np.maximum(1 - pl, 1e-300)
    stay = Z * q1 + (1 - Z) * Q0
    for t in range(H - 1, -1, -1):
        n = H - t
        rb = CS + n * (Z * (1 - q1) + (1 - Z) * (1 - Q0))
        Vn = np.empty_like(V)
        for r in range(B + 1):
            c0 = stay + V[:, r]
            best = c0
            if r > 0 and t + 1 < H:
                c1 = stay + CQ + pl * np.interp(zl, Z, V[:, r - 1]) + (1 - pl) * np.interp(zw, Z, V[:, r - 1])
                best = np.minimum(best, c1)
            best = np.minimum(best, rb)
            Vn[:, r] = best
        V = Vn
    return float(np.interp(pi, Z, V[:, B]))


L = ["# T32 tightness of Proposition 5 where the reversal holds from the promotion (q0 0.3, c_q 0.10, c_s 5, B 120, H 500 disagreements = 2000 events)", "",
     "| pi | p1 | bound (T26-B) | Stop cost | optimum (zero delay) | saving | ratio bound / saving | trivial bound pi(g H - c_s) | ratio trivial / saving |", "|---|---|---|---|---|---|---|---|---|"]
ratios = []
for pi in (0.05, 0.25, 0.5):
    for p1 in (0.15, 0.30, 0.40):
        q1 = 1 - p1
        stop = H * (pi * q1 + (1 - pi) * Q0)
        opt = solve0(pi, q1); sav = stop - opt
        v, P, a = E.best_advantage(pi, 2000, Q0, q1, alpha=0.05, c_q=CQ)
        r = v / sav if sav > 0.5 else float("nan"); ratios.append(r)
        triv = pi * ((2 * q1 - 1) * H - CS); rt = triv / sav if sav > 0.5 else float("nan")
        L.append(f"| {pi} | {p1} | {v:.1f} | {stop:.1f} | {opt:.1f} | {sav:.1f} | {('%.2f' % r) if r == r else 'n.r.'} | {triv:.1f} | {('%.2f' % rt) if rt == rt else 'n.r.'} |")
ok = sum(1 for r in ratios if r == r and r <= 2)
L += ["", f"Cells with ratio at most 2: {ok} of {len(ratios)} (n.r. when the saving is below 0.5). Range {np.nanmin(ratios):.2f}-{np.nanmax(ratios):.2f}, median {np.nanmedian(ratios):.2f}.",
      "Reading (preregistered): " + ("within a factor 2 where the assumption holds" if ok >= 6 else "loose here too; report range and median")]
(ROOT / "docs/promising_directions/ijcai27/T32_RESULTS.md").write_text("\n".join(L) + "\n"); print("\n".join(L))

open(ROOT / "docs/promising_directions/ijcai27/T32_RESULTS.md", "a").write("\nThe trivial bound (perfect identification at no label cost, no Wald term, no delay) is the gross term of Proposition 5; the Wald spend term lowers the ratio most in the mild cells. The bound is evaluated at D = 24 against a zero-delay reference, and the reference is unconstrained: it is optimistic for level-alpha delayed monitors (round 6 review).\n")
