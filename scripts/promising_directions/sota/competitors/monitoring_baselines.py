"""N3 reversible baselines: certified promotion followed by fixed-rate monitoring with rollback.

ADAPTED, not native: both classes are OUR constructions around published promotion rules. Published guarantees do not
transfer. Rollback rule: after promotion a FRESH confidence sequence is started on post-promotion increments only; the
policy rolls back (deploys the incumbent, stops) when its upper bound on G = E[l0 - l1] falls below 0. The post-promotion
CS is run at level alpha with no allocation against the promotion error (disclosed; this is a monitoring heuristic and the
rollback error rate is not controlled here).

* GatedPeriodicStop     gated deployment (Karampatziakis et al.) to promote, then constant-propensity ``q_mon`` queries.
* FrontReserveStop      DISCERN-literal promotion (label every disagreement) but only while remaining budget > ``reserve``;
                        after promotion, the reserve is spent at constant propensity ``q_mon`` for rollback monitoring.
Hard budget respected in both. Propensities are frozen at issue time and predictable (they depend only on past events).
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from certificate_stops import DiscernLiteralStop, GatedDeploymentStop, MopeCS, PrPlEBCS  # noqa: E402


class _FixedRate:
    """Constant propensity on disagreements while budget remains (same interface as the pacers)."""

    def __init__(self, q: float, n_disagree: int = 0):
        self.q, self.n_disagree, self.p_min = float(q), int(n_disagree), float(q)

    def propensity(self, t: int, remaining: int, disagree: bool) -> float:
        return self.q if (disagree and remaining > 0) else 0.0

    def note_event(self, disagree: bool) -> None:
        self.n_disagree += int(disagree)


class GatedPeriodicStop(GatedDeploymentStop):
    def __init__(self, horizon, budget, alpha, *, rng, p_min=0.05, q_mon=0.05, name="gated_periodic"):
        super().__init__(horizon, budget, alpha, rng=rng, p_min=p_min, name=name)
        if not 0.0 < q_mon <= 1.0:
            raise ValueError("q_mon in (0,1]")
        self.q_mon, self.phase, self.promote_event = float(q_mon), "pre", -1
        self.rolled_back = False

    def _check(self) -> str:
        g_lo, g_hi = self.gain_bounds
        if self.phase == "pre":
            return super()._check()
        return "discard" if g_hi < 0.0 else ""  # post-promotion: only rollback

    def _fire(self, verdict: str, ref: int) -> None:
        if self.phase == "pre" and verdict == "deploy":
            self.phase, self.deployed, self.verdict, self.promote_event = "post", 1, "deploy", int(ref)
            self._queue.clear()  # pre-promotion evidence is not reused for the rollback test
            self._pending.clear()
            self.cs = MopeCS(self.alpha, 1.0 / self.q_mon)
            self.acq = _FixedRate(self.q_mon, self.acq.n_disagree)
            self.exhausted = False
            return
        if self.phase == "post":
            self.rolled_back = True
        super()._fire(verdict, ref)


class FrontReserveStop(DiscernLiteralStop):
    def __init__(self, horizon, budget, alpha, eps, *, rng, reserve=40, q_mon=0.05, restart_every=None, unweighted_post=False, name="front_reserve"):
        super().__init__(horizon, budget, alpha, eps, rng=rng, name=name)
        self.restart_every, self._post_n, self.unweighted_post = restart_every, 0, bool(unweighted_post)
        if not 0 <= reserve < budget:
            raise ValueError("0 <= reserve < budget")
        self.reserve, self.q_mon, self.phase, self.promote_event = int(reserve), float(q_mon), "pre", -1
        self.rolled_back = False
        self._pre_acq = self.acq
        self.acq = _Front(self._pre_acq, self.reserve)

    def _check(self) -> str:
        if self.phase == "pre":
            return super()._check()
        g_lo, g_hi = self.gain_bounds
        return "regression" if g_hi < 0.0 else ""

    def _ingest(self, w: float, d: int, event_ref: int) -> None:
        self._last_d = d
        if self.phase == "post" and self.unweighted_post:
            # H-weight (N6 addendum): constant q_mon, so queried disagreements are a uniform sample of disagreements;
            # use the unweighted differences d in {-1,+1} with c = 1 and skip unqueried records and agreements (d == 0).
            if d != 0:
                self.cs1.update((d + 1.0) / 2.0)
            return
        super()._ingest(w, d, event_ref)

    def _after_ingest(self, ref: int) -> None:
        super()._after_ingest(ref)
        if self.phase == "post" and not self.stopped and self.restart_every and getattr(self, "_last_d", 0) != 0:
            self._post_n += 1  # count only queried disagreements (d != 0); the first N6 version counted every record (bug)
            if self._post_n % int(self.restart_every) == 0:  # N6 diagnostic only: restarts are not alpha-allocated
                self.cs1 = PrPlEBCS(self.alpha, 0.5)

    def _fire(self, verdict: str, ref: int) -> None:
        if self.phase == "pre" and verdict in self.deploy_verdicts:
            self.phase, self.deployed, self.verdict, self.promote_event = "post", 1, verdict, int(ref)
            self._queue.clear()
            self._pending.clear()
            self.cs1 = PrPlEBCS(self.alpha, 0.5)
            self.c = 1.0 if self.unweighted_post else 1.0 / self.q_mon
            self.acq = _FixedRate(self.q_mon, self.acq.n_disagree)
            self.exhausted = False
            return
        if self.phase == "post":
            self.rolled_back = True
        super()._fire(verdict, ref)


class _Front:
    """Label every disagreement until only ``reserve`` labels remain; then nothing (reserve kept for monitoring)."""

    def __init__(self, base, reserve):
        self.base, self.reserve = base, int(reserve)
        self.p_min = base.p_min

    @property
    def n_disagree(self):
        return self.base.n_disagree

    @n_disagree.setter
    def n_disagree(self, v):
        self.base.n_disagree = v

    def propensity(self, t, remaining, disagree):
        return self.base.propensity(t, max(remaining - self.reserve, 0), disagree)

    def note_event(self, disagree):
        self.base.note_event(disagree)


# ================================================================ N7 candidates (pre-registered in sota/N7_PREREGISTRATION.md)
class _PacedReserve:
    """Post-promotion acquisition of V1/V2: q_t = clip(R_rem / (rho_hat_t (T - t)), q_lo, 1), times the V2 multiplier.

    Predictable: uses only past events (``n_disagree`` counts disagreements strictly before the current event) and the
    labels released so far (through the owner's window statistics). ``const_q`` replaces the pacing by a constant (ablation).
    """

    def __init__(self, owner, horizon, q_lo=0.02, const_q=None, n_disagree=0):
        self.owner, self.T, self.q_lo, self.const_q = owner, int(horizon), float(q_lo), const_q
        self.n_disagree, self.p_min = int(n_disagree), float(q_lo)

    def propensity(self, t, remaining, disagree):
        if not disagree or remaining <= 0:
            return 0.0
        if self.const_q is not None:
            q = self.const_q
        else:
            rho = (self.n_disagree + 0.25 * 20.0) / (t + 20.0)
            q = float(np.clip(remaining / max(rho * (self.T - t), 1e-9), self.q_lo, 1.0))
        if self.owner.ramp:
            f = self.owner.q_floor
            q = f + self.owner.deterioration() * (max(q, f) - f)
        return min(1.0, q * self.owner.multiplier())

    def note_event(self, disagree):
        self.n_disagree += int(disagree)


class ReversalAdaptiveStop(FrontReserveStop):
    """V1 / V2 (N7). variant 'V1': paced reserve + unweighted windowed rollback test; 'V2': V1 with a deterioration multiplier.

    Ablations (N10): weighted=True (HT-weighted CS, c = 1/q_lo), restart_every=None (cumulative), const_q=0.3 (no pacing),
    reserve=0 (no reserve). Rollback error is NOT alpha-allocated across windows (disclosed in N7).
    """

    def __init__(self, horizon, budget, alpha, *, rng, variant="V1", reserve=80, window=50, q_lo=0.02,
                 weighted=False, const_q=None, detector="cs", gamma=0.97, n0=10.0, lam_max=0.5,
                 ramp=False, q_floor=0.05, theta_hi=0.20, theta_lo=0.0, gamma_r=0.95, n0_r=10.0, name=None):  # fmt: skip
        if variant not in ("V1", "V2"):
            raise ValueError(variant)
        super().__init__(horizon, budget, alpha, 0.0, rng=rng, reserve=reserve if reserve > 0 else 0, q_mon=q_lo,
                         restart_every=window, unweighted_post=not weighted, name=name or variant)
        if reserve == 0:
            self.acq = self._pre_acq  # no reserve: label every disagreement until promotion
        self.variant, self.q_lo, self.const_q, self.weighted = variant, q_lo, const_q, bool(weighted)
        self.horizon = int(horizon)
        self._win_n, self._win_sum = 0, 0.0
        # detector "eproc": adaptive-bet e-process for the null "queried disagreement differences have conditional mean >= 0".
        # W *= 1 - lam*d with lam = clip(-m_hat, 0, lam_max) predictable (discounted mean of PAST d, shrunk with n0), so lam = 0 while the
        # challenger looks fine and stale pre-reversal wins never have to be overturned. Ville: P(sup W >= 1/alpha) <= alpha per segment.
        if detector not in ("cs", "eproc"):
            raise ValueError(detector)
        self.detector, self._gamma, self._n0, self._lam_max = detector, float(gamma), float(n0), float(lam_max)
        self._dn, self._ds, self._logw, self._thr = 0.0, 0.0, 0.0, math.log(1.0 / alpha)
        # VE3 ramp (N8): floor-level acquisition while the discounted post-promotion advantage looks fine, ramping to the budget pace
        self.ramp, self.q_floor, self._th_hi, self._th_lo = bool(ramp), float(q_floor), float(theta_hi), float(theta_lo)
        self._gr, self._n0r, self._rn, self._rs = float(gamma_r), float(n0_r), 0.0, 0.0
        self._pre_n, self._pre_s, self._mu0 = 0, 0.0, 0.0

    def deterioration(self) -> float:
        """VE3 ramp s_t in [0, 1] from past released labels only."""
        m = (self._rs + self._n0r * self._mu0) / (self._n0r + self._rn)
        return float(min(max((self._th_hi - m) / (self._th_hi - self._th_lo), 0.0), 1.0))

    def multiplier(self) -> float:
        if self.variant == "V2" and self._win_n >= 10 and self._win_sum / self._win_n < 0.10:
            return 2.0
        return 1.0

    def _ingest(self, w, d, event_ref):
        if self.phase == "pre" and d != 0:
            self._pre_n += 1
            self._pre_s += d
        if self.phase == "post" and self.ramp and d != 0:
            self._rn = self._gr * self._rn + 1.0
            self._rs = self._gr * self._rs + d
        if self.phase == "post" and self.detector == "eproc":
            if d != 0:
                m_hat = self._ds / (self._n0 + self._dn)          # uses PAST labels only
                lam = min(max(-m_hat, 0.0), self._lam_max)
                self._logw += math.log(1.0 - lam * d)
                self._dn = self._gamma * self._dn + 1.0
                self._ds = self._gamma * self._ds + d
                self._win_n, self._win_sum = self._dn, self._ds     # V2 multiplier reads the discounted statistics
            return
        if self.phase == "post" and d != 0:
            self._win_n += 1
            self._win_sum += d
        super()._ingest(w, d, event_ref)

    def _check(self) -> str:
        if self.phase == "post" and self.detector == "eproc":
            return "regression" if self._logw >= self._thr else ""
        return super()._check()

    def _after_ingest(self, ref):
        before = self.cs1
        super()._after_ingest(ref)
        if self.detector == "cs" and self.cs1 is not before:  # window restarted
            self._win_n, self._win_sum = 0, 0.0

    def _fire(self, verdict, ref):
        was_pre = self.phase == "pre"
        n_dis = self.acq.n_disagree
        super()._fire(verdict, ref)
        if was_pre and self.phase == "post":
            self._mu0 = self._pre_s / self._pre_n if self._pre_n else 0.0
            self.acq = _PacedReserve(self, self.horizon, self.q_lo, self.const_q, n_dis)
            if self.weighted:
                self.c = 1.0 / self.q_lo
