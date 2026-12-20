# N6 diagnostic pre-registration: why does cheap monitoring not detect reversals?

Committed BEFORE code or runs. Data: DEV block only (worlds 100000-100049, 50 worlds), cells center, adv=0.4, regime=stable, budget 200, delay 24, price 0.10, switch 5. Validation and final blocks are NOT touched. Purpose is diagnosis for Phase 3, not a result for the paper.

Observation to explain (N5_VALIDATION.md): reversal detection is 0.00-0.04 for front-reserve and fixed-floor monitors in every cell, 0.14-0.73 only for arms that spend ~180-200 labels.

## Hypotheses and registered tests (front_reserve family, reserve R, post-promotion query rate q_mon)
- **H-rate**: the monitoring propensity is too low (weights 1/q_mon make the CS wide). Test: R=80, q_mon in {0.05, 0.10, 0.20, 0.50, 1.00}. Supported if detection at adv=0.4 rises from ~0 to >=0.5 for some q_mon <= 0.5 while stable-world false rollbacks stay 0.
- **H-budget**: the reserve is spent before onset. Test: q_mon=0.20, R in {40, 80, 120, 160}. Supported if detection rises with R and remaining budget at onset is 0 for the smaller reserves.
- **H-stale**: cumulative evidence since promotion dominates, so a restart-based CS detects faster. Test: q_mon in {0.20, 0.50}, R=80, CS restarted after every K ingested post-promotion labels, K in {20, 50} (compared with no restart). Supported if detection and delay improve at equal labels. Restarts are NOT alpha-allocated: any rollback error rate is unknown, so this is reported as a diagnostic only, and the false-rollback rate in the stable world is the check.

## Outcomes and rules (fixed now)
- A hypothesis is called supported only if its stated criterion holds on the adv=0.4 cell with detection difference >=0.15 vs the baseline fr80_q05 (paired 50 worlds), and stable-world unnecessary rollbacks <= 0.05 per world. Otherwise reported as not supported. Several may hold.
- Whatever the outcome, Phase 3 candidates V1 (reserve + state-dependent acquisition) and V2 (adaptive floor) are specified AFTER this diagnostic and registered before any validation-block run of them.
- Controlled post-promotion evaluation (needs policies that start at a forced promotion time with fixed budget and evidence state) is deferred: the front_reserve family can start monitoring at a given event by construction (pre-phase replaced by a scripted promotion), which will be implemented as `forced_promotion_at` in N7 and used in all later comparisons.
