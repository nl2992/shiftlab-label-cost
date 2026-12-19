# N8 pre-registration: VE3, evidence-ramped post-promotion acquisition (written before VE3 code; dev exploration allowed)

## Why (dev exploration, runs/ve_dev.jsonl, 100 dev worlds, exploratory)
VE1/VE2 (paced reserve + adaptive-bet e-process detector) detect 0.29/0.37 at adv=0.4 with ~183 labels, the same as V1/V2 (0.28), so the detector is not what separates them from P7s native (0.64) and ungated P3b (0.69). The difference is WHEN labels are spent: V1/V2/VE pace the reserve uniformly over the remaining horizon, so about half of it is gone before the reversal; P7s native sits at a low floor while its discounted recent advantage favours the challenger and ramps to the budget pace only after the advantage deteriorates, so it holds almost all of its budget for the reversal. Stable-world label spend is also what the reserve pacing wastes (189 vs 97-119).

## VE3 specification (constants fixed now; not tuned on validation/final)
Same pre-promotion and promotion as V1 (label every disagreement until 80 labels remain; weight-1 CS, eps=0). Post-promotion:
- deterioration state from queried disagreement differences d after promotion: discounted stats (gamma_r = 0.95) with n0_r = 10 pseudo-labels at mu0 = the mean of the weight-1 queried d before promotion (a past-only estimate of the advantage at promotion): m_t = (S_t + 10 mu0) / (10 + N_t).
- ramp s_t = clip((0.20 - m_t) / (0.20 - 0.00), 0, 1).
- q_t = clip(q_floor + s_t (pace_t - q_floor), q_floor, 1) with q_floor = 0.05 and pace_t = R_rem / (rho_hat_t (T - t)) as in V1 (rho_hat from the repo's pacer prior).
- rollback: adaptive-bet e-process on queried d (lam_t = clip(-m^e_t, 0, 0.5), m^e from its own discounted mean, gamma 0.97, n0 = 10 shrunk to 0), threshold log(1/alpha), alpha = 0.05 per segment (valid by Ville, unit-tested under the null).
- All inputs are released labels at or before the current event (predictable); hard budget enforced.

## Dev exploration (allowed, labelled): 100 dev worlds, cells center, onset=500, adv=0.4, regime=stable, references from ve_dev.jsonl. Exploratory knobs may be added as NEW named candidates only; constants above stay for the registered validation run.
## Registered next steps: one validation run (seeds 101000:101500, 5 primary cells, arm VE3 + references already on disk), then freeze and one final-block run. Success targets used to guide (not to declare failure): detection at adv=0.4 near P7s native (>= 0.6) with stable-world labels near fr80/native (<= 120) and net cost at or below fr80_q05 on the three reversal cells.

## Amendment 1 (dev exploration result, before slab B confirmation and before any validation run)
Dev slab A (worlds 100000-100099), exploratory variants of VE3 (a: n0_r=4; b: n0_r=4, theta_hi=0.30; c: n0_r=4, q_floor=0.08; d: n0_r=2, theta_hi=0.30, q_floor=0.08). Best by the pre-stated dev criterion (lowest mean cost over center/onset=500/adv=0.4 with stable labels <= 120): VE3b (mean3 281.4; detection 0.58 at adv=0.4; stable labels 100.3), vs VE3 default 282.4 (det 0.38), fr80_q05 282.9, P7s native 289.1. VE3b is CANDIDATE for validation; its constants (n0_r=4, theta_hi=0.30, theta_lo=0, q_floor=0.05, gamma_r=0.95, reserve 80, e-process lam_max 0.5) are fixed here. It is first re-checked on dev slab B (worlds 100100-100199) with no further changes; if slab B contradicts slab A (VE3b not within 1 SE of the better of fr80_q05 / VE3 on mean3 cost, or stable labels > 120) the candidate is reported as not confirmed and nothing goes to validation without a new named change.
