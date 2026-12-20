# P3-10 VE6 design note and preregistration (written before any VE6 code exists)

One successor only. VE6 keeps VE3's front reserve, weight-1 promotion certificate and adaptive-bet e-process rollback unchanged, so Theorem 1 applies (the rollback e-process is untouched; VE6 changes only the predictable query propensity). It replaces VE5b's acquisition rule.

## Why
P3-03 and P3-06 show two costs of VE5b on natural streams: it spends +12.5 per stable episode against stop-at-verdict, and its early rollbacks come from transient dips that its change statistic chases (a 150-event gate and a ramp tuned on synthetic reversals). P3-08 shows monitoring pays only if the labels it buys are worth their price at the remaining horizon. VE6 states that condition directly.

## Rule (post-promotion, per disagreement at event t, H_t = T - t remaining events, R_t remaining labels)
- Reserve for the floor: spendable_t = R_t - f * H_t, with f = 0.05 (no burst exhaustion: bursts cannot eat the floor rate for the rest of the horizon). If spendable_t <= 0 the propensity is f when R_t > 0 and 0 otherwise.
- Posterior change odds S_t: the Shiryaev-Roberts statistic of VE5b with p1_ref = 0.30, restarted at 0 at promotion and after any rollback; pi_t = S_t / (1 + S_t).
- Persistent gap: ghat_t = max(0, -mbar_t) * rhohat_t, where mbar_t is the undiscounted mean of d over all released labels since promotion shrunk by n0 = 10 pseudo-labels at zero, and rhohat_t the observed disagreement rate. Slow estimate: one transient dip moves it little.
- Labels needed: k_t = max(1, ceil((log(1/alpha) - log W_t)/log(1.5))) minus pending negatives m_t (Theorem 2'').
- Value of querying: V_t = pi_t * max(0, (H_t - D) * ghat_t - c_s) / k_t.
- Propensity: q_t = f + (1 - f) * min(1, V_t / c_q) if V_t >= c_q else f; capped at q_max = 0.5 so no single dip draws a burst. No 150-event gate: the (H_t - D) term removes late queries.
- Pending labels count in R_t and W_t as in VE5.

## Frozen hyperparameters
f = 0.05, p1_ref = 0.30, n0 = 10, q_max = 0.5, reserve 80, alpha = 0.05, delay 24. None are tuned; if the development run shows a wiring error the fix is made before validation and recorded. No other hyperparameter exists.

## Plan
1. P3-11 development only, seeds 140000-140099: unit tests (budget never exceeded, floor reserve respected, propensity zero at H_t <= D), no-reversal and strong-reversal scenarios.
2. P3-12 baselines, P3-13 matched frontier on validation seeds 141000+ (one run, reported as is).
3. Confirmation on new real families (P3-16) and the final block 145000-145499, once, after freezing.

## Gate (a development target, not a pass/fail claim)
At matched false-rollback rate and matched detection, at least 15% fewer labels than the strongest monitoring comparator (VE4, VE5b, DE-CuSum adaptation) in more than one regime; or a clear detection gain at matched spend. If the gate is missed after the validation block, the paper reports the frontier as measured and the contribution is the theory plus the regime map (P3-19 decision).

## Expected failure modes, recorded in advance
- ghat_t needs labels to move off zero, so VE6 may start slower than VE5b on early strong reversals.
- k_t uses the fresh-segment ceiling and may undercount labels needed after a long run of positive evidence.
