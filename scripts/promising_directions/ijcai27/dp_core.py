"""T06 solvers for the monitoring decision after a certified promotion (protocol: docs/promising_directions/ijcai27/DP_PROTOCOL.md).

Model. Steps s = 0..H-1 are disagreements. Onset tau in {0..H-1} (geometric hazard h, P(tau <= H-1) = pi) or never. Steps s >= tau are reversed.
The challenger errs with probability q1 on reversed steps and q0 otherwise; after a rollback the incumbent errs with 1 - q. A label bought at step t
shows whether the challenger lost on that disagreement and is released before the decision of step t + D (D >= 1; D = 1 is feedback before the next step).
Rolling back at step t costs cs, takes effect at step t, and ends the episode. Costs are expected mistakes plus cq per label plus cs per switch.
Constraint: false rollback = rollback in a world with no onset within the horizon; Lagrangian penalty mu * P(no onset | information) at the rollback action.
Three solvers: exact (memoised expectimax over information states, any D), brute (unmemoised enumeration of worlds, for verification), zdp (belief grid, D = 1 only).
"""
from __future__ import annotations

import math
from dataclasses import dataclass
from functools import lru_cache

import numpy as np


@dataclass(frozen=True)
class Model:
    H: int
    B: int
    pi: float
    q0: float = 0.5
    q1: float = 0.7          # P(challenger loses a disagreement) after the reversal
    cq: float = 0.1
    cs: float = 2.0
    D: int = 1

    @property
    def hazard(self):
        return 1.0 - (1.0 - self.pi) ** (1.0 / self.H) if self.pi < 1 else 1.0

    def prior(self):
        """weights over tau = 0..H-1 and index H for 'never'."""
        h = self.hazard
        w = np.array([(1 - h) ** t * h for t in range(self.H)] + [(1 - h) ** self.H])
        return w / w.sum()


def _post(m: Model, released):
    w = m.prior().copy()
    for (u, loss) in released:
        for tau in range(m.H + 1):
            rev = tau <= u
            p = (m.q1 if rev else m.q0)
            w[tau] *= p if loss else (1 - p)
    return w / w.sum()


def _rev_prob(w, s):  # P(reversed at step s)
    return float(w[: s + 1].sum())


def exact(m: Model, mu: float = 0.0, want_policy: bool = False, cert_alpha: float | None = None):
    """Optimal value and (optionally) the policy evaluation metrics. Returns dict."""
    H, D = m.H, m.D

    @lru_cache(maxsize=None)
    def V(t, r, released, pending):
        if t >= H:
            return 0.0, "end"
        w = _post(m, released)
        pt = _rev_prob(w, t)
        stay = pt * m.q1 + (1 - pt) * m.q0
        # rollback
        inc = sum((_rev_prob(w, s)) * (1 - m.q1) + (1 - _rev_prob(w, s)) * (1 - m.q0) for s in range(t, H))
        rb = m.cs + inc + mu * float(w[H])
        best, act = rb, "rollback"
        if cert_alpha is not None:   # constant bet 1/2: wealth 1.5^(#loss) 0.5^(#win) over released labels; rollback only once it reaches 1/alpha
            nl = sum(1 for (_, loss) in released if loss)
            if nl * math.log(1.5) + (len(released) - nl) * math.log(0.5) < math.log(1.0 / cert_alpha) - 1e-12:
                best, act = math.inf, "none"
        for buy in ((False, True) if r > 0 and t + D < H else (False,)):
            nt = t + 1
            npend = pending + ((t,) if buy else ())
            nr = r - (1 if buy else 0)
            base = stay + (m.cq if buy else 0.0)
            due = [u for u in npend if u + D == nt]
            keep = tuple(u for u in npend if u + D != nt)
            if not due:
                val = base + V(nt, nr, released, keep)[0]
            else:
                u = due[0]
                wr = _post(m, released)
                pl = sum(wr[tau] * (m.q1 if tau <= u else m.q0) for tau in range(H + 1))
                val = base
                for loss, pr in ((True, pl), (False, 1 - pl)):
                    if pr > 0:
                        val += pr * V(nt, nr, tuple(sorted(released + ((u, loss),))), keep)[0]
            if val < best - 1e-12:
                best, act = val, ("buy" if buy else "continue")
            elif act == "rollback" and val <= best + 1e-12 and False:
                pass
        return best, act

    val = V(0, m.B, (), ())[0]
    out = dict(value=val)
    if want_policy:
        out.update(evaluate_policy(m, V, mu))
    return out


def evaluate_policy(m: Model, V, mu):
    """Forward pass over the optimal policy tree: labels, rollback outcomes. Uses the memoised V for the actions."""
    H, D = m.H, m.D
    res = dict(cost=0.0, labels=0.0, detect=0.0, false_rollback=0.0, early=0.0, rollback=0.0, mean_delay_num=0.0)

    def go(t, r, released, pending, prob):
        if t >= H or prob < 1e-15:
            return
        act = V(t, r, released, pending)[1]
        w = _post(m, released)
        pt = _rev_prob(w, t)
        if act == "rollback":
            inc = sum(_rev_prob(w, s) * (1 - m.q1) + (1 - _rev_prob(w, s)) * (1 - m.q0) for s in range(t, H))
            res["cost"] += prob * (m.cs + inc)
            res["rollback"] += prob
            res["false_rollback"] += prob * float(w[H])
            res["detect"] += prob * pt
            res["early"] += prob * (1 - pt - float(w[H]))
            res["mean_delay_num"] += prob * (pt * 0 + 0)
            return
        buy = act == "buy"
        stay = pt * m.q1 + (1 - pt) * m.q0
        res["cost"] += prob * (stay + (m.cq if buy else 0.0))
        res["labels"] += prob * (1 if buy else 0)
        nt = t + 1
        npend = pending + ((t,) if buy else ())
        nr = r - (1 if buy else 0)
        due = [u for u in npend if u + D == nt]
        keep = tuple(u for u in npend if u + D != nt)
        if not due:
            go(nt, nr, released, keep, prob)
        else:
            u = due[0]
            pl = sum(w[tau] * (m.q1 if tau <= u else m.q0) for tau in range(H + 1))
            for loss, pr in ((True, pl), (False, 1 - pl)):
                go(nt, nr, tuple(sorted(released + ((u, loss),))), keep, prob * pr)

    go(0, m.B, (), (), 1.0)
    return res


def brute(m: Model, mu: float = 0.0):
    """Unmemoised expectimax by explicit enumeration of (tau, label outcomes). Verification only (tiny H)."""
    H, D = m.H, m.D
    prior = list(m.prior())

    def lik(tau, hist):
        p = 1.0
        for (u, loss) in hist:
            q = m.q1 if tau <= u else m.q0
            p *= q if loss else 1 - q
        return p

    def rec(t, r, hist, pend):
        if t >= H:
            return 0.0
        post = [prior[k] * lik(k, hist) for k in range(H + 1)]
        z = sum(post)
        post = [p / z for p in post]
        rev = lambda s: sum(post[: s + 1])
        stay = rev(t) * m.q1 + (1 - rev(t)) * m.q0
        best = m.cs + sum(rev(s) * (1 - m.q1) + (1 - rev(s)) * (1 - m.q0) for s in range(t, H)) + mu * post[H]
        for buy in (False, True):
            if buy and (r == 0 or t + D >= H):
                continue
            nt = t + 1
            npend = pend + ([t] if buy else [])
            due = [u for u in npend if u + D == nt]
            keep = [u for u in npend if u + D != nt]
            base = stay + (m.cq if buy else 0.0)
            nr = r - (1 if buy else 0)
            if not due:
                val = base + rec(nt, nr, hist, keep)
            else:
                u = due[0]
                pl = sum(post[k] * (m.q1 if k <= u else m.q0) for k in range(H + 1))
                val = base + pl * rec(nt, nr, hist + [(u, True)], keep) + (1 - pl) * rec(nt, nr, hist + [(u, False)], keep)
            best = min(best, val)
        return best

    return rec(0, m.B, [], [])


def stop_cost(m: Model):
    w = m.prior()
    return sum((_rev_prob(w, s)) * m.q1 + (1 - _rev_prob(w, s)) * m.q0 for s in range(m.H))


def blind_best(m: Model):
    """Best label-free policy: roll back at a fixed step k (k = H means never)."""
    w = m.prior(); best = (stop_cost(m), m.H)
    for k in range(m.H):
        c = sum(_rev_prob(w, s) * m.q1 + (1 - _rev_prob(w, s)) * m.q0 for s in range(k))
        c += m.cs + sum(_rev_prob(w, s) * (1 - m.q1) + (1 - _rev_prob(w, s)) * (1 - m.q0) for s in range(k, m.H))
        if c < best[0]:
            best = (c, k)
    return best


def zdp(m: Model, mu: float = 0.0, grid: int = 801):
    """Belief-grid backward induction for D = 1 (feedback before the next step). z = P(reversed at the current step)."""
    assert m.D == 1
    H, B = m.H, m.B
    h = m.hazard
    Z = np.linspace(0, 1, grid)
    V = np.zeros((grid, B + 1))
    S_rem = lambda t: (1 - h) ** (H - t)                       # P(no onset from step t on | stable at t)
    for t in range(H - 1, -1, -1):
        Vn = np.empty_like(V)
        for r in range(B + 1):
            stay = Z * m.q1 + (1 - Z) * m.q0
            # belief at t+1 before observation: reversed now persists; stable now becomes reversed with prob h
            zn = Z + (1 - Z) * h
            cont0 = stay + np.interp(zn, Z, V[:, r])
            best = cont0
            if r > 0 and t + 1 < H:
                zs = Z  # observation concerns step t: posterior of reversed at t given the label
                pl = Z * m.q1 + (1 - Z) * m.q0
                zl = np.where(pl > 0, Z * m.q1 / np.maximum(pl, 1e-300), 0.0)
                zw = np.where(pl < 1, Z * (1 - m.q1) / np.maximum(1 - pl, 1e-300), 0.0)
                nl = zl + (1 - zl) * h; nw = zw + (1 - zw) * h
                cont1 = stay + m.cq + pl * np.interp(nl, Z, V[:, r - 1]) + (1 - pl) * np.interp(nw, Z, V[:, r - 1])
                best = np.minimum(best, cont1)
            # rollback now: incumbent cost for the remaining steps; reversed prob at step s given reversed-now z: z + (1 - z)(1 - (1 - h)^(s - t))
            inc = np.zeros_like(Z)
            for s in range(t, H):
                zs_ = Z + (1 - Z) * (1 - (1 - h) ** (s - t))
                inc += zs_ * (1 - m.q1) + (1 - zs_) * (1 - m.q0)
            rb = m.cs + inc + mu * (1 - Z) * S_rem(t)
            Vn[:, r] = np.minimum(best, rb)
        V = Vn
    return float(np.interp(0.0 if False else m.prior()[0] * 0 + 0.0, Z, V[:, B])) if False else _start_value(m, V, Z)


def _start_value(m, V, Z):
    # belief that the challenger is reversed at step 0 = P(tau = 0) = hazard
    return float(np.interp(m.hazard, Z, V[:, m.B]))
