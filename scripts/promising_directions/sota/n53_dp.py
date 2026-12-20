"""P3-14: stylised optimal acquisition and rollback by backward induction.
Per disagreement step (H steps): challenger earns +a (not reversed) or -a (reversed); hazard h of a persistent reversal; a queried label is a win
with probability p_g (good) or p_r (reversed); a query costs c_q, a rollback costs c_s and ends the episode with value 0 afterwards.
State (t, belief pi, labels left R). Feedback delay is ignored (stylised). Policies: DP optimum; threshold rollback with query rule q in {0 never, f floor, 1 always}."""
import numpy as np

A, H_, PG, PR, CQ, CS = 0.4, 500, 0.70, 0.30, 0.10, 5.0
HAZ = 1 / 500
GRID = np.linspace(0, 1, 201)


def _post(pi, win):
    like_g, like_r = (PG, PR) if win else (1 - PG, 1 - PR)
    num = pi * like_r; den = num + (1 - pi) * like_g
    return num / np.maximum(den, 1e-12)


def solve(R0=120, policy=None, theta=None, floor=0.05):
    """policy None: DP optimum. 'thr': threshold rollback at belief theta with query prob q(f) fixed: ('thr', q)."""
    V = np.zeros((len(GRID), R0 + 1))                       # value at t = H
    interp = lambda Vn, pi, r: np.interp(pi, GRID, Vn[:, r])
    for t in range(H_ - 1, -1, -1):
        Vn = np.empty_like(V)
        step_rew = A * (1 - 2 * GRID)
        pi_d = GRID + (1 - GRID) * HAZ                      # drift without observation
        for r in range(R0 + 1):
            cont0 = step_rew + np.interp(pi_d, GRID, V[:, r])                       # no query
            if r > 0:
                pw = pi_d * PR + (1 - pi_d) * PG                                     # P(win)
                cw = np.interp(_post(pi_d, True), GRID, V[:, r - 1]); cl = np.interp(_post(pi_d, False), GRID, V[:, r - 1])
                cont1 = step_rew - CQ + pw * cw + (1 - pw) * cl
            else:
                cont1 = np.full_like(cont0, -1e9)
            rb = np.full_like(cont0, -CS)
            if policy is None:
                Vn[:, r] = np.maximum(rb, np.maximum(cont0, cont1))
            else:
                q = policy[1] if r > 0 else 0.0
                cont = (1 - q) * cont0 + q * cont1
                Vn[:, r] = np.where(GRID >= theta, rb, cont)
        V = Vn
    return float(np.interp(0.0, GRID, V[:, R0]))


if __name__ == "__main__":
    opt = solve()
    print("DP optimum from promotion (belief 0, 120 labels):", round(opt, 2))
    best = {}
    for name, q in (("never query, never roll back", 0.0), ("floor 0.05", 0.05), ("always query", 1.0), ("query 0.25", 0.25)):
        vs = [(solve(policy=("thr", q), theta=th), th) for th in (0.3, 0.5, 0.7, 0.9, 0.99, 1.01)]
        v, th = max(vs); best[name] = (round(v, 2), th); print(name, "best threshold policy:", round(v, 2), "at theta", th)
