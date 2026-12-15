# P7s: authoritative method specification (F1)

Supersedes `B3_PLUS_METHOD.md` for everything the paper claims. That file specifies the P7 family and its ablations; this file specifies only **P7s**, the variant the paper submits, as implemented in `scripts/promising_directions/b3_plus_policy.py` (`CertPlus`, `PlusParams`) with parameters from `b3_plus_experiments._plus_params("P7s")` and `b1_certified_switching.Params` defaults. Every numeric constant in the table below is machine-checked against the code by `tests/promising_directions/test_method_spec.py`. If code and this file disagree the test fails.

## 1. Setting
Two frozen models, incumbent `f0` (deployed at t = 0) and challenger `f1`. Events t = 0..T-1 (T = 2000). Each event shows both predictions; the paired loss difference is `D_t = l0_t - l1_t` in {-1, 0, 1}. D_t is nonzero only on disagreements. A label for event t reveals `D_t` and is released `delay` events later (delay is dataset-specific). A hard budget B (200) caps labels per episode. Net cost = loss + c_q * labels + c_s * switches (c_q = 0.05, c_s = 5).

## 2. Per-event order (as in the code)
For event t: (1) **issue** the propensity `q_t` and bet `lam_t` using only information released at or before t - delay - 1; if the event is a disagreement, ask with probability `q_t`; an asked event stores `x_t = D_t / q_t` (zero if not asked); (2) **release** the label of event s = t - delay: its increment `y_s = sgn * x_s` enters the evidence with the bet frozen when it was issued, where `sgn = +1` while deployed on the incumbent and `-1` on the challenger; (3) **decide**: if the segment wealth crosses the threshold, switch, effective from t + 1.

## 3. Evidence and the switching rule (the only thing the validity claims rest on)
- Evidence process: segment wealth `W = prod (1 + lam_s * y_s)`, `lam_s` in `[0, q_s/2]` chosen from discounted statistics of already-released increments (`b1.bet_from_stats`, `gamma = 0.99`, `n0 = 10`), hence predictable, with every factor at least 1/2.
- **Switch test:** switch (promote from incumbent, or roll back from challenger) exactly when `log W >= log(1/alpha)`, `alpha = 0.05`. There is no economic gate in P7s (`econ` is false): the break-even test of P7 is not used.
- On a switch: the segment restarts (`W = 1`, bet statistics and the recent-advantage tracker reset, margin grids cleared). `seg` is the segment's start time, not a counter.
- Margin grid and UCB/LCB (`lb_K = 10`, `lb_M = 31`, `lb_step = 0.01`, `lb_offset = 150`): used **only** to shape acquisition (the HOPELESS gate); they never trigger a switch.

## 4. Acquisition (steers spend, not validity)
`pace = rem / (rate * (T - t))` with `rate = (n_dis + 0.25*20)/(t + 20)`; multiplier `r`:
- deployed on challenger: `r = 0` (settled floor) if SETTLED, else 1;
- deployed on incumbent: `r = 0.25` if HOPELESS, else 1.
SETTLED = on the challenger and the discounted recent advantage `pst` (gamma 0.97, released labels only) still favours it. HOPELESS = on the incumbent, `UCB * (T - t) < c_s`, and `pst < 0`.
`q = clip(r * pace, p_min, 1)` with `p_min = 0.05`, and `q = 0` when the budget is spent. Because `r <= 1` the gate only attenuates; because of the `p_min` clip every disagreement keeps positive propensity, including while SETTLED, so rollback evidence keeps accruing at 5% (and the pacer returns to full rate as soon as `pst >= 0`).
Settled floor 0 means "no budget-paced excess after promotion", not "no labels": the clip makes the post-promotion rate exactly 0.05.

## 5. Machine-checked constants
```json
{"variant": "P7s", "acq_shape": "settled", "alpha": 0.05, "T": 2000, "pmin": 0.05,
 "r_max": 1.0, "r_floor": 0.25, "settled_floor": 0.0, "use_hopeless": true, "settled_stop": false,
 "persist_gamma": 0.97, "gamma": 0.99, "n0": 10.0, "prior_rate": 0.25, "prior_w": 20.0,
 "lb_K": 10, "lb_M": 31, "lb_step": 0.01, "lb_offset": 150,
 "alpha_schedule": "per_segment", "post_mode": "native"}
```

## 6. What is guaranteed, with its scope
- **Per-segment validity (Proposition 1).** Within one segment, if the deployed arm is not worse in the sense of the null for that segment (the increments have conditional mean `<= 0` given the past), `W` is a nonnegative supermartingale, so `P(logW ever >= log(1/alpha)) <= alpha` (Ville). Holds for P7s's adaptive propensities because bets are predictable and the IPW increment has the right conditional mean.
- **Episode-level false switching.** Under the default `per_segment` schedule there is **no** episode-level theorem: each segment spends the full alpha. A1 (`GLOBAL_ALPHA_SPENDING.md`) proves `P(any false switch) <= sum_j alpha_j <= alpha` for the `basel` and `harmonic` schedules, implemented behind `PlusParams.alpha_schedule` and *not* the default. Simulation (A3, `A3_A4_RESULTS.md`) puts the default's empirical false-switch rate at no more than 26% of nominal in 18 configurations, growing with the number of segments; this is evidence, not a guarantee.
- **Budget.** The cap is exact: `queries <= budget` is asserted and `q = 0` once exhausted.

## 7. What is not claimed
- No power or cost optimality: P7s is not cheaper than DISCERN as printed or than uncertified selectors on the 20-stream benchmark (`sota/C6_ANALYSIS.md`); it beats gated deployment and never switching.
- Rollback detection after promotion is weak (no arm reaches 80% on moderate reversals; `reversal/REVERSAL_ANALYSIS.md`); the post-promotion floor is not a guarantee of detecting a reversal.
- No guarantee against the assumption that increments are conditionally mean-nonpositive under the null being violated by selection of the pair (the benchmark pairs are headroom-screened; see C6b for the harm case).
