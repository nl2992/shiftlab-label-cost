"""T58 per T58_PREREGISTRATION.md: structure of the zero-delay optimal monitoring policy on the belief grid."""
import json, sys
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import dp_core as d  # noqa: E402
OUT = HERE.parents[2] / "docs/promising_directions/ijcai27"
G = 401


def solve(m):
    H, B = m.H, m.B; h = m.hazard; Z = np.linspace(0, 1, G)
    V = np.zeros((G, B + 1)); A = np.zeros((H, G, B + 1), np.int8); Vs = np.zeros((H, G, B + 1))
    for t in range(H - 1, -1, -1):
        Vn = np.empty_like(V)
        inc = np.zeros(G)
        for s in range(t, H):
            zs_ = Z + (1 - Z) * (1 - (1 - h) ** (s - t)); inc += zs_ * (1 - m.q1) + (1 - zs_) * (1 - m.q0)
        for r in range(B + 1):
            stay = Z * m.q1 + (1 - Z) * m.q0; zn = Z + (1 - Z) * h
            c0 = stay + np.interp(zn, Z, V[:, r]); best = c0; act = np.zeros(G, np.int8)
            if r > 0 and t + 1 < H:
                pl = Z * m.q1 + (1 - Z) * m.q0
                zl = Z * m.q1 / np.maximum(pl, 1e-300); zw = Z * (1 - m.q1) / np.maximum(1 - pl, 1e-300)
                nl = zl + (1 - zl) * h; nw = zw + (1 - zw) * h
                c1 = stay + m.cq + pl * np.interp(nl, Z, V[:, r - 1]) + (1 - pl) * np.interp(nw, Z, V[:, r - 1])
                act = np.where(c1 < best - 1e-12, 1, act); best = np.minimum(best, c1)
            rb = m.cs + inc
            act = np.where(rb < best - 1e-12, 2, act); Vn[:, r] = np.minimum(best, rb)
            A[t, :, r] = act
        V = Vn; Vs[t] = V
    return Z, A, Vs


if __name__ == "__main__":
    L = ["# T58 results: structure of the zero-delay optimal policy", "", "Preregistration: T58_PREREGISTRATION.md. H 120, B 20, q0 0.3, c_q 0.10, c_s 5, 401 belief points.", "",
         "| pi | q1 | P1 threshold in z | P2a query region is an interval | P2b lower endpoint non-increasing in r | P3 rollback threshold non-decreasing in t (late half) | P4 labels never hurt | slices with a query | slices with a rollback |", "|---|---|---|---|---|---|---|---|---|"]
    for pi in (0.05, 0.25, 0.5):
        for q1 in (0.85, 0.7, 0.6):
            m = d.Model(H=120, B=20, pi=pi, q0=0.3, q1=q1, cq=0.10, cs=5.0, D=1)
            Z, A, V = solve(m)
            p1ok = p1n = p2ok = p2n = 0; lows = {}; rbth = {}
            for t in range(m.H - 1):
                for r in range(1, m.B + 1):
                    a = A[t, :, r]
                    if len(set(a)) > 1:
                        p1n += 1; p1ok += bool(np.all(np.diff(a) >= 0))
                    q = np.flatnonzero(a == 1)
                    if len(q):
                        p2n += 1; p2ok += bool(len(q) == q[-1] - q[0] + 1); lows[(t, r)] = Z[q[0]]
                    rb = np.flatnonzero(a == 2)
                    if len(rb) and r == m.B: rbth[t] = Z[rb[0]]
            nm = tot = 0
            for t in range(m.H - 1):
                for r in range(2, m.B + 1):
                    if (t, r) in lows and (t, r - 1) in lows:
                        tot += 1; nm += lows[(t, r)] <= lows[(t, r - 1)] + 1e-9
            ts = sorted(t for t in rbth if t >= m.H // 2); p3 = np.mean([rbth[b] >= rbth[a] - 1e-9 for a, b in zip(ts, ts[1:])]) if len(ts) > 1 else float("nan")
            p4 = bool(np.all(V[:, :, 1:] <= V[:, :, :-1] + 1e-9))
            L.append(f"| {pi} | {q1} | {p1ok}/{p1n} | {p2ok}/{p2n} | {nm}/{tot} | {p3:.2f} ({len(ts)} steps) | {p4} | {p2n} | {sum(1 for t in rbth)} |")
    (OUT / "T58_RESULTS.md").write_text("\n".join(L) + "\n"); print("\n".join(L))
