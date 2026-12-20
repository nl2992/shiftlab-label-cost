# P2-42 regime map (dev worlds 100000-100099; 100 pure-reversal + 100 pure-stable worlds per configuration)

Mixture cost(pi) = pi * C_reversal + (1 - pi) * C_stable. Letters: 3 = VE3, 4 = VE4, f = front reserve, n = P7s native, u = ungated P3b, s = stop-at-verdict, d = DISCERN-literal; a '~' marks a tie (runner-up within 1 paired SE). Rows: factor value; columns: reversal probability pi.

## Preferred policy vs adv (other factors at central values)

| adv | pi=0% | pi=10% | pi=25% | pi=50% | pi=75% | pi=100% |
|---|---|---|---|---|---|---|
| 0.05 | d | d | d | d | d | d |
| 0.1 | d | d | d | d | d | d |
| 0.2 | d | d | d | d | d | f |
| 0.4 | d | d | d | 4~ | 4 | 4 |
| 0.6 | d | d | 4~ | 4 | 4 | 4~ |

## Preferred policy vs T (other factors at central values)

| T | pi=0% | pi=10% | pi=25% | pi=50% | pi=75% | pi=100% |
|---|---|---|---|---|---|---|
| 250 | s | s | s | s~ | d | d |
| 500 | s | s | s | s | f~ | f |
| 1000 | s | s | s | s | s | s~ |
| 2000 | d | d | d | 4~ | 4 | 4 |

## Preferred policy vs B (other factors at central values)

| B | pi=0% | pi=10% | pi=25% | pi=50% | pi=75% | pi=100% |
|---|---|---|---|---|---|---|
| 50 | d~ | d~ | d | d | d | f~ |
| 100 | d | d | d | d | d | 4~ |
| 200 | d | d | d | 4~ | 4 | 4 |
| 400 | s | s | 4~ | 4 | 4 | 4 |
| 800 | s | s | s | 4 | 4 | 4 |

## Preferred policy vs delay (other factors at central values)

| delay | pi=0% | pi=10% | pi=25% | pi=50% | pi=75% | pi=100% |
|---|---|---|---|---|---|---|
| 1 | d | d | d | 4 | 4 | 4 |
| 5 | d | d | d | 4~ | 4 | 4 |
| 24 | d | d | d | 4~ | 4 | 4 |
| 50 | d | d | d | d~ | 4 | 4 |
| 100 | d | d | d | d | 4~ | 4~ |

## Preferred policy vs price (other factors at central values)

| price | pi=0% | pi=10% | pi=25% | pi=50% | pi=75% | pi=100% |
|---|---|---|---|---|---|---|
| 0.01 | d | d | d | 4 | 4 | 4 |
| 0.05 | d | d | d | 4 | 4 | 4 |
| 0.1 | d | d | d | 4~ | 4 | 4 |
| 0.25 | d | d | d | d | 4 | 4 |
| 0.5 | d | d | d | d~ | s~ | f~ |

## Break-even reversal probability pi* (monitoring policy cheaper than the reference for pi >= pi*), central configuration

| policy | vs stop-at-verdict (s) | vs front reserve (f) | vs DISCERN-literal (d) |
|---|---|---|---|
| VE3 | never (always cheaper) | 0.02 | 0.59 |
| VE4 | never (always cheaper) | 0.03 | 0.50 |
| P7s_native | 0.01 | never (always dearer) | 0.86 |
| P3b_ungated | 0.57 | 0.95 | 0.79 |

## Where the preferred policy changes between neighbouring sweep values (cells for a targeted validation follow-up)

- adv: 0.1 -> 0.2 at pi=100%: discern_literal -> fr_q05
- adv: 0.2 -> 0.4 at pi=50%: discern_literal -> VE4
- adv: 0.2 -> 0.4 at pi=75%: discern_literal -> VE4
- adv: 0.2 -> 0.4 at pi=100%: fr_q05 -> VE4
- adv: 0.4 -> 0.6 at pi=25%: discern_literal -> VE4
- T: 250 -> 500 at pi=75%: discern_literal -> fr_q05
- T: 250 -> 500 at pi=100%: discern_literal -> fr_q05
- T: 500 -> 1000 at pi=75%: fr_q05 -> P7s_stop
- T: 500 -> 1000 at pi=100%: fr_q05 -> P7s_stop
- T: 1000 -> 2000 at pi=0%: P7s_stop -> discern_literal
- T: 1000 -> 2000 at pi=10%: P7s_stop -> discern_literal
- T: 1000 -> 2000 at pi=25%: P7s_stop -> discern_literal
- T: 1000 -> 2000 at pi=50%: P7s_stop -> VE4
- T: 1000 -> 2000 at pi=75%: P7s_stop -> VE4
- T: 1000 -> 2000 at pi=100%: P7s_stop -> VE4
- B: 50 -> 100 at pi=100%: fr_q05 -> VE4
- B: 100 -> 200 at pi=50%: discern_literal -> VE4
- B: 100 -> 200 at pi=75%: discern_literal -> VE4
- B: 200 -> 400 at pi=0%: discern_literal -> P7s_stop
- B: 200 -> 400 at pi=10%: discern_literal -> P7s_stop
- B: 200 -> 400 at pi=25%: discern_literal -> VE4
- B: 400 -> 800 at pi=25%: VE4 -> P7s_stop
- delay: 24 -> 50 at pi=50%: VE4 -> discern_literal
- price: 0.1 -> 0.25 at pi=50%: VE4 -> discern_literal
- price: 0.25 -> 0.5 at pi=75%: VE4 -> P7s_stop
- price: 0.25 -> 0.5 at pi=100%: VE4 -> fr_q05

## Monitoring-pays region (VE3 or VE4 preferred): 45 of 144 sweep cells

- adv: 0.4@pi=50%, 0.4@pi=75%, 0.4@pi=100%, 0.6@pi=25%, 0.6@pi=50%, 0.6@pi=75%, 0.6@pi=100%
- T: 2000@pi=50%, 2000@pi=75%, 2000@pi=100%
- B: 100@pi=100%, 200@pi=50%, 200@pi=75%, 200@pi=100%, 400@pi=25%, 400@pi=50%, 400@pi=75%, 400@pi=100%, 800@pi=50%, 800@pi=75%, 800@pi=100%
- delay: 1@pi=50%, 1@pi=75%, 1@pi=100%, 5@pi=50%, 5@pi=75%, 5@pi=100%, 24@pi=50%, 24@pi=75%, 24@pi=100%, 50@pi=75%, 50@pi=100%, 100@pi=75%, 100@pi=100%
- price: 0.01@pi=50%, 0.01@pi=75%, 0.01@pi=100%, 0.05@pi=50%, 0.05@pi=75%, 0.05@pi=100%, 0.1@pi=50%, 0.1@pi=75%, 0.1@pi=100%, 0.25@pi=75%, 0.25@pi=100%
## Reading (dev; honest)
- At the central configuration (strong reversal adv=0.4, T=2000, B=200, delay 24, price 0.10) the preferred policy is DISCERN-literal for reversal probability pi <= 25%, and VE4 for pi >= 50% (tie at 50%): VE4's break-even against DISCERN-literal is pi* ~ 0.50 (VE3 0.59, P7s native 0.86, ungated 0.79); against the front reserve VE3/VE4 are cheaper from pi* ~ 0.02-0.03 (essentially always); against stop-at-verdict they are always cheaper at this configuration.
- Monitoring pays (VE3/VE4 preferred over all other policies) only in a bounded region: strong reversals (adv >= 0.4, or 0.6 from pi = 25%), long horizons (T = 2000; at T <= 1000 stop-at-verdict or the front reserve win because too few events remain to recoup monitoring), adequate budget (B = 100-400), short-to-moderate delay (<= 50, up to 100 for pi >= 75%), and cheap-to-moderate labels (price <= 0.25 for pi >= 75%; at price 0.5 stop/front reserve win). Outside this region the preferred policy is DISCERN-literal at low pi, stop-at-verdict at large B with low pi, and the front reserve for weak or late reversals at pi = 100%.
- VE4 is preferred over VE3 in every cell where either wins; P7s native and ungated are never preferred in this map (they spend too many labels), i.e. at a fixed price they are dominated by VE4 on the cost axis, not on the detection axis.
- Weak reversals (adv <= 0.1) are never worth monitoring (DISCERN-literal at all pi), consistent with Theorem 4: detection needs about 95 labels at p1 = 0.4.
- Caveats: dev worlds only (100 per kind per configuration, one-factor sweeps with the other factors at central values, so interactions are not mapped); reserve scaled as 0.4 B in budget sweeps; the first tie rule is 1 paired SE; the worlds are synthetic with a binary regime and a single onset at T/2; map cells are descriptive until the registered validation follow-up below.
- Figure: sota/P2_42_map.png (preferred policy over pi x factor value).

## Addendum (registered before the follow-up run): validation follow-up
Same 20 configurations and 7 policies on validation worlds 101000-101199 (200 per kind), output runs/n42_val.jsonl, analysed with the same script into P2_42_VAL_RESULTS.md; report which dev-map cells change preferred policy and the share of cells whose preferred policy is unchanged. No tuning.
