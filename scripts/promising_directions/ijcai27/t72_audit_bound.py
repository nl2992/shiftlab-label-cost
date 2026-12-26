"""T72 per T72_PREREGISTRATION.md."""
import sys
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import t11_prevalence as P  # noqa: E402
import t67_timing_bound as B  # noqa: E402
import t01_economic_bound as E  # noqa: E402
D = 24; CS = 5.0; CQ = 0.05


def bound(pi, M, q0, q1):
    m = np.sort(M)[::-1] - CS; cs = np.concatenate([[0], np.cumsum(m)]) / len(m)
    g = np.interp(B.P, np.arange(len(m) + 1) / len(m), cs)
    v = pi * g[None, :] - (1 - pi) * B.AA * CS - CQ * (pi * B.klv(B.PP, B.AA) / B.klv(np.array(q1), np.array(q0)) + (1 - pi) * B.klv(B.AA, B.PP) / B.klv(np.array(q0), np.array(q1)))
    return float(np.where(B.PP >= B.AA, v, -1e9).max())


if __name__ == "__main__":
    gt = P.ground_truth(); keys = list(gt); rev = [k for k in keys if gt[k]["main"]]; Ms = []
    for k in rev:
        z = np.load(P.R / f"{k[0]}.npz"); d = (z["l1"][k[1]][1000:2000].astype(int) - z["l0"][k[1]][1000:2000].astype(int))
        s = np.append(np.cumsum(d[::-1])[::-1], 0.0); Ms.append(max(0.0, s[D:].max()))
    M = np.array(Ms); pi = len(rev) / len(keys)
    L = ["# T72 results: Proposition 9 at the natural audit", "", f"Eligible episodes {len(keys)}, reversal episodes {len(rev)}, pi {pi:.3f}; M mean {M.mean():.1f}, median {np.median(M):.1f}, max {M.max():.1f} cost units.", "", "| pi | q0 | Proposition 9 bound (empirical paths) | Proposition 5 bound (mean strength 0.27, span 730) |", "|---|---|---|---|"]
    for p in (0.021, pi, 0.17):
        for q0 in (0.27, 0.5):
            L.append(f"| {p:.3f} | {q0} | {bound(p, M, q0, 0.635):.2f} | {E.best_advantage(p, 730, q0, 0.635, alpha=0.05, rho=0.25, D=24, c_q=CQ, c_s=CS)[0]:.2f} |")
    L += ["", "T73 (spend-free bound pi E[(M-c_s)^+], no q1 needed):", "", "| pi | window, offset 24 | offset 0 |", "|---|---|---|"]
    M0 = []
    for k in rev:
        z = np.load(P.R / f"{k[0]}.npz"); d = (z["l1"][k[1]][1000:2000].astype(int) - z["l0"][k[1]][1000:2000].astype(int))
        s_ = np.append(np.cumsum(d[::-1])[::-1], 0.0); M0.append(max(0.0, s_.max()))
    M0 = np.array(M0)
    for p in (0.021, len(rev) / len(keys), 0.17):
        L.append(f"| {p:.4f} | {p * np.maximum(M - CS, 0).mean():.2f} | {p * np.maximum(M0 - CS, 0).mean():.2f} |")
    Ma, Ma0, pos = [], [], 0
    for k in keys:
        z = np.load(P.R / f"{k[0]}.npz"); d = (z["l1"][k[1]][1000:2000].astype(int) - z["l0"][k[1]][1000:2000].astype(int))
        s_ = np.append(np.cumsum(d[::-1])[::-1], 0.0); Ma.append(max(0.0, s_[D:].max())); Ma0.append(max(0.0, s_.max())); pos += int(d.sum() > 0)
    Ma, Ma0 = np.array(Ma), np.array(Ma0)
    L += ["", "T74 (all eligible episodes' realised paths, no envelope):", "", f"Episodes {len(keys)}; with positive net excess loss {pos}; mean (M - c_s)^+ at offset 24: {np.maximum(Ma - CS, 0).mean():.2f}; at offset 0: {np.maximum(Ma0 - CS, 0).mean():.2f}."]
    (HERE.parents[2] / "docs/promising_directions/ijcai27/T72_RESULTS.md").write_text("\n".join(L) + "\n"); print("\n".join(L))
