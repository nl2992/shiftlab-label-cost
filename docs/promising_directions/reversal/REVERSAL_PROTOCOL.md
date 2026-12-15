# Reversal-economics protocol (workstream B)

Written 2026-12-14 before any reversal experiment was run. **Frozen by the commit that adds this file.** Later changes are appended below
as dated amendments; nothing above the Amendments heading is edited in place. All reversals here are **semi-synthetic controlled
reversals built from real paired-loss streams**, not naturally observed reversals, and every table and figure must say so.

## 1. Question and hypotheses (stated before data)

Question: after a promotion, when is it worth paying for labels that can detect a reversal, and how much monitoring is enough?

Motivating observation (A3, `A3_A4_RESULTS.md`, stochastic simulation only): P7s promotes as often as P3b but detects a later reversal far less often (K=2, d=50: all legitimate switches made on 65% vs 99% of paths). The real-stream experiment tests whether that transfers.

- **H1.** Under moderate and strong reversals, P7s detects the reversal within the remaining horizon less often than P3b and than a fixed-floor monitor at the same floor (0.05).
- **H2.** Detection delay is monotone non-increasing in the monitoring floor.
- **H3.** There is a region of reversal probability pi above which monitoring has positive net value against stop-at-verdict, and its location depends on severity and feedback delay.
- Negative outcomes are reported as such. If monitoring never pays inside a plausible range of pi, the paper narrows to a certificate-maintenance cost analysis (Section 9).

## 2. Objective and accounting

Net cost of an arm on an episode: `J = L + c_q N_q + c_s N_s` with `c_q = 0.05`, `c_s = 5`, `L` realised deployment loss on the (possibly modified) stream, `N_q` labels, `N_s` switches. Decomposition reported per arm: `C_labels = c_q N_q`, `C_switches = c_s N_s`, `C_loss = L`.

For arm `A` against stop-at-verdict `S` (no post-promotion labels), per cell:

- monitoring premium `P = (C_labels + C_switches)_A - (C_labels + C_switches)_S`
- avoided harm `H = L_S - L_A`
- net value `V = H - P = J_S - J_A`.

Value of monitoring under reversal risk `pi` (probability that a promoted challenger later reverses), using the two measured regimes:

    V(pi) = pi * V_rev + (1 - pi) * V_norev,        pi* = -V_norev / (V_rev - V_norev)   (defined when V_norev < 0 < V_rev)

`V_rev` is measured on reversal episodes, `V_norev` on the no-reversal control (same machinery, no intervention), so label cost, false-rollback cost and the effect of budget exhaustion are measured, not approximated. This supersedes the closed-form break-even approximation for the headline frontier; the approximation is kept only as a cross-check.

## 3. Data

Five streams, one per source family, chosen by rule before looking at any reversal outcome (first in lexicographic order within the family named in the plan): `elec_MT_002` (electricity meters), `air_Dingling` (air quality), `bike_hour` (demand and mobility), `rialto`, `openml_ldpa`. Frozen losses are the files hashed in `FREEZE_8OF10.json`. Native label delays are used in the primary analysis: 96, 24, 24, 100, 100 events respectively. Primary configuration `T = 2000`, `B = 200`, `alpha = 0.05`, `p_min = 0.05`.

Development / confirmation split, fixed now: episodes with even index in each stream are **development** (used to debug, choose figures, finalise analysis code); odd-index episodes are **confirmation**, run once after the analysis code is committed and its hash recorded in `REVERSAL_PROVENANCE.json`. Headline claims come from the confirmation run; development results may be shown labelled as such.

## 4. Constructing the reversal

Per episode and seed (loss streams `l0` incumbent, `l1` challenger, binary):

1. **Pass 1 (promotion time).** Run the common pre-promotion policy (Section 5) on the unmodified stream and record the promotion decision time `tau_p` for each seed. Seeds that never promote, or with `T - tau_p < 200`, are excluded and counted (`n_promoted / n_seeds` is reported per cell).
2. **Onset.** `tau_on = tau_p + 1 + ceil(rho_on * (T - tau_p - 1))`, `rho_on in {0.20, 0.50, 0.75}`.
3. **Swap.** For every event `t >= tau_on` with `l0[t] != l1[t]` (a disagreement), swap `(l0[t], l1[t])` independently with probability `phi`, using a stream-specific RNG seeded from `(episode, seed, "reversal")`. Agreement events and the disagreement indicator are untouched; ordering and delay are unchanged. Severity `phi in {0.65 (weak), 0.80 (moderate), 1.00 (strong)}`.
4. **Reversal validity.** Let `p` = fraction of post-onset disagreements won by the challenger in the *unmodified* stream. If `p <= 0.5` the episode is not a candidate reversal (the challenger was not ahead) and is excluded and counted. The realised post-onset challenger advantage before and after the swap is reported for every cell (it depends on `p`, so `phi` is a swap fraction, not a fixed effect size).
5. **Control.** `phi = 0` (no intervention) on the same seeds gives the no-reversal control.
6. The swap depends only on events at or after `tau_on > tau_p`, so no arm's decisions before promotion can be affected. The harness asserts this (Section 5).

Secondary variant (disagreement rate): after onset, independently turn each disagreement into an agreement (set both losses to `l0`) with probability 0.5, run at moderate severity only. Native rate is the primary.

## 5. Arms and the common pre-promotion history

All arms are `CertPlus` instances (P7s code path) with identical pre-promotion behaviour by construction: pre-promotion multiplier `r = 1` (`use_hopeless = False`), P3b's budget pacer, threshold `log(1/alpha)`. They differ only after promotion:

| Arm | Post-promotion query probability |
|---|---|
| `stop` (= fixed floor 0) | 0, no labels |
| `P3b` | budget pacer (bit-identity with `b1.Cert` P3b to be tested in B2) |
| `P7s` | native settled-decision rule: floor `p_min` while SETTLED, pacer otherwise |
| `fixed_f` for `f in {0.01, 0.025, 0.05, 0.10, 0.20}` | constant `f` on every eligible disagreement while budget remains, no restoration |
| `full` | 1 on every eligible disagreement while budget remains (diagnostic reference, not a claim of optimality) |
| `P7s_global_fork` | `P7s` post-promotion with the segment-2 Basel threshold `log(1/alpha_2)`, shared first segment (isolates the rollback cost of global control; **not** the full global policy) |

The true end-to-end `P7s-global` (Basel from segment 1, so promotion itself is later and the pre-promotion histories differ) is a **secondary end-to-end analysis** only, together with end-to-end P3b, P7s and `full`.

The harness asserts, for every cell, that promotion time and pre-promotion query counts are identical across the fork arms and equal to Pass 1. Any violation is a bug, not a result.

Bets obey `lam <= q/2` with `q` the event's issued propensity in every arm, including `f < p_min`; validity of each segment's certificate is unchanged (Proposition 1). The A3 finding that low-propensity arms accrue evidence slowly is part of what is being measured.

## 6. Measurements (per cell: episode x seed, then averaged)

- detection probability: fraction of promoted seeds with a rollback decided at `t >= tau_on` before `T`
- detection delay in events: `t_rollback + 1 - tau_on`; censored at `T`; reported as detection probability by horizon and a restricted mean (horizon `T - tau_on`), never as a mean over detected cases only
- wall-clock delay: events times the source's nominal event interval, **only** where the interval is verified from the data card (B5 records the source and the check); otherwise reported in events only
- excess harm: `sum_{t >= tau_on} (loss_deployed[t] - loss_incumbent[t])` on the modified stream
- false rollback: rollback decided before `tau_on` in the reversal run, and any rollback in the no-reversal control
- labels bought, split pre/post promotion; budget exhausted (`rem = 0`) flag
- `C_labels`, `C_switches`, `C_loss`, `J`, `P`, `H`, `V`
- per-segment validity: false-switch count under the A1 definition is not computable on real streams (the truth is unknown); the A3 simulation carries the validity evidence, and the real-stream experiments report only rollbacks in the no-reversal control.

## 7. Analysis

- Unit: episode (mean over seeds) within stream; stream-level and equal-stream-weight summaries. Five streams give five clusters, so pooled intervals resample streams and are descriptive; per-stream intervals resample episodes.
- Seeds: 200 query seeds per episode, shared across arms (paired). Seed base fixed and recorded.
- **Primary comparisons (pre-specified, moderate severity `phi = 0.80`, `rho_on = 0.50`, native delay):** (1) P7s vs P3b detection probability; (2) P7s vs `fixed_0.05` detection probability; (3) `V_rev`, `V_norev` and `pi*` for P7s and `fixed_0.05` against `stop`. Everything else is secondary and descriptive; no adjusted significance claims for secondary cells.
- Frontier: `pi*` over severity x delay x floor x remaining horizon (`rho_on`), with a bootstrap interval from episode resampling; the label-price axis re-prices `C_labels` without re-running (labels are stored per cell).
- Delay sensitivity: native delays primary; override to 24, 50, 100 on `air_Dingling` and `rialto` as a secondary check.
- Success targets (targets, not guarantees): moderate-reversal detection of at least 80% within the remaining horizon for at least one arm that costs less than `full`; delay increases as the floor decreases; a region where `V_rev` exceeds the premium; stability of the frontier across the five families.

## 8. Run plan

B2 verify arm mapping and fork assertions (unit tests); B3 harness; B4 development run, then freeze analysis code and run confirmation once; B5 metrics; B6 frontier; B7 end-to-end secondary; B8 write-up. Expected cost: about 10 variants x 10 arms x 86 episodes x 200 seeds, roughly 15 to 30 minutes with 7 workers.

## 9. Decision rules (from the plan, restated)

- Monitoring pays across several regimes: make the frontier a central contribution, keep P7s as principal only if it is not dominated by `fixed_0.05` or P3b on detection at equal label spend.
- Monitoring pays only above a reversal-risk threshold: present a conditional recommendation with the region, no universal savings claim.
- Monitoring is too slow or too expensive: go to Workstream E (adaptive floor) once; if that fails, narrow the paper to certificate-maintenance cost.
- If P7s is dominated by `fixed_0.05` or P3b on detection at comparable cost, the paper's method claim changes accordingly; no tuning on the confirmation episodes.

## Amendments

**Amendment 1 (2026-12-14, found while building the B3 harness, before any reversal result).**
(a) The `full` arm, as defined (probability 1 on every eligible disagreement while budget remains), spends the 200-label budget before a late onset and then cannot detect anything; in a harness test it detected a full reversal 0% of the time while paced P3b detected it 100%. The definition is kept unchanged because it is a diagnostic reference; its budget exhaustion is reported (`exhausted`), and it must not be read as an upper bound on detection. A budget-paced arm is represented by P3b.
(b) The `P7s` arm in this protocol is the settled-only variant (hopeless gate off), because the common pre-promotion history requires `r = 1` before promotion. The paper's headline P7s has the hopeless gate on; the settled-only variant reproduces most of its saving (round 5: 1.42% vs 1.43% mean net-cost change) but the two are not identical, and the end-to-end secondary analysis includes the headline P7s.
(c) Implementation facts: seed `j` of `episode_u` depends only on `(episode, j)`, so 200 seeds contain the 100-seed set; the swap uniform stream is shared across `phi`, which nests the swapped sets as `phi` grows.

**Amendment 2 (2026-12-14, written before any reversal result was read).** Analysis rules fixed now: (a) an episode contributes to a (rho, phi) cell only if it has at least 20 eligible seeds (10% of 200); the number of excluded episodes is reported per stream. Episodes with a handful of eligible seeds would otherwise carry the same weight as well-populated ones. (b) Stream summaries are equal-weight means over contributing episodes; the pooled summary is the equal-weight mean over the five streams, shown with the per-stream minimum and maximum, because five clusters cannot support a cluster-bootstrap interval. (c) Per-stream intervals are percentile bootstrap intervals (1,000 resamples of episodes, fixed seed). (d) `pi*` is reported as: `0` when `V_norev >= 0` (monitoring does not lose in the no-reversal control), `never` when `V_rev <= V_norev` or `V_rev <= 0` with `V_norev < 0`, otherwise `-V_norev / (V_rev - V_norev)`; the bootstrap reports the share of resamples in each case.
