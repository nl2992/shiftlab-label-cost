# P2-42 regime map (dev worlds 100000-100099; 100 pure-reversal + 100 pure-stable worlds per configuration)

Mixture cost(pi) = pi * C_reversal + (1 - pi) * C_stable. Letters: 3 = VE3, 4 = VE4, f = front reserve, n = P7s native, u = ungated P3b, s = stop-at-verdict, d = DISCERN-literal; a '~' marks a tie (runner-up within 1 paired SE). Rows: factor value; columns: reversal probability pi.

## Preferred policy vs adv (other factors at central values)

| adv | pi=0% | pi=10% | pi=25% | pi=50% | pi=75% | pi=100% |
|---|---|---|---|---|---|---|
| 0.05 | d | d | d | d | d | d |
| 0.1 | d | d | d | d | d | d |
| 0.2 | d | d | d | d | d | f |
| 0.4 | d | d | d | d~ | 4 | 4 |
| 0.6 | d | d | d~ | 4 | 4~ | u |

## Preferred policy vs T (other factors at central values)

| T | pi=0% | pi=10% | pi=25% | pi=50% | pi=75% | pi=100% |
|---|---|---|---|---|---|---|
| 250 | s~ | s~ | d~ | d | d | d |
| 500 | s | s | s | s | f | f |
| 1000 | s | s | s | s | s | 4~ |
| 2000 | d | d | d | d~ | 4 | 4 |

## Preferred policy vs B (other factors at central values)

| B | pi=0% | pi=10% | pi=25% | pi=50% | pi=75% | pi=100% |
|---|---|---|---|---|---|---|
| 50 | n~ | n~ | s~ | d~ | d | f~ |
| 100 | d | d | d | d | d | 4~ |
| 200 | d | d | d | d~ | 4 | 4 |
| 400 | s | s | 4~ | 4 | 4 | u |
| 800 | s | s | s | 4 | 4 | u~ |

## Preferred policy vs delay (other factors at central values)

| delay | pi=0% | pi=10% | pi=25% | pi=50% | pi=75% | pi=100% |
|---|---|---|---|---|---|---|
| 1 | d | d | d | 4~ | 4 | 4 |
| 5 | d | d | d | 4~ | 4 | 4 |
| 24 | d | d | d | d~ | 4 | 4 |
| 50 | d | d | d | d | 4 | 4 |
| 100 | d | d | d | d | 4~ | 4~ |

## Preferred policy vs price (other factors at central values)

| price | pi=0% | pi=10% | pi=25% | pi=50% | pi=75% | pi=100% |
|---|---|---|---|---|---|---|
| 0.01 | d | d | d | 4 | 4 | 4 |
| 0.05 | d | d | d | 4 | 4 | 4 |
| 0.1 | d | d | d | d~ | 4 | 4 |
| 0.25 | d | d | d | d | 4 | 4 |
| 0.5 | d | d | d | d | d | f |

## Break-even reversal probability pi* (monitoring policy cheaper than the reference for pi >= pi*), central configuration

| policy | vs stop-at-verdict (s) | vs front reserve (f) | vs DISCERN-literal (d) |
|---|---|---|---|
| VE3 | never (always cheaper) | 0.02 | 0.57 |
| VE4 | never (always cheaper) | 0.04 | 0.50 |
| P7s_native | 0.01 | never (always dearer) | 0.85 |
| P3b_ungated | 0.43 | 0.83 | 0.75 |

## Where the preferred policy changes between neighbouring sweep values (cells for a targeted validation follow-up)

- adv: 0.1 -> 0.2 at pi=100%: discern_literal -> fr_q05
- adv: 0.2 -> 0.4 at pi=75%: discern_literal -> VE4
- adv: 0.2 -> 0.4 at pi=100%: fr_q05 -> VE4
- adv: 0.4 -> 0.6 at pi=50%: discern_literal -> VE4
- adv: 0.4 -> 0.6 at pi=100%: VE4 -> P3b_ungated
- T: 250 -> 500 at pi=25%: discern_literal -> P7s_stop
- T: 250 -> 500 at pi=50%: discern_literal -> P7s_stop
- T: 250 -> 500 at pi=75%: discern_literal -> fr_q05
- T: 250 -> 500 at pi=100%: discern_literal -> fr_q05
- T: 500 -> 1000 at pi=75%: fr_q05 -> P7s_stop
- T: 500 -> 1000 at pi=100%: fr_q05 -> VE4
- T: 1000 -> 2000 at pi=0%: P7s_stop -> discern_literal
- T: 1000 -> 2000 at pi=10%: P7s_stop -> discern_literal
- T: 1000 -> 2000 at pi=25%: P7s_stop -> discern_literal
- T: 1000 -> 2000 at pi=50%: P7s_stop -> discern_literal
- T: 1000 -> 2000 at pi=75%: P7s_stop -> VE4
- B: 50 -> 100 at pi=0%: P7s_native -> discern_literal
- B: 50 -> 100 at pi=10%: P7s_native -> discern_literal
- B: 50 -> 100 at pi=25%: P7s_stop -> discern_literal
- B: 50 -> 100 at pi=100%: fr_q05 -> VE4
- B: 100 -> 200 at pi=75%: discern_literal -> VE4
- B: 200 -> 400 at pi=0%: discern_literal -> P7s_stop
- B: 200 -> 400 at pi=10%: discern_literal -> P7s_stop
- B: 200 -> 400 at pi=25%: discern_literal -> VE4
- B: 200 -> 400 at pi=50%: discern_literal -> VE4
- B: 200 -> 400 at pi=100%: VE4 -> P3b_ungated
- B: 400 -> 800 at pi=25%: VE4 -> P7s_stop
- delay: 5 -> 24 at pi=50%: VE4 -> discern_literal
- price: 0.05 -> 0.1 at pi=50%: VE4 -> discern_literal
- price: 0.25 -> 0.5 at pi=75%: VE4 -> discern_literal
- price: 0.25 -> 0.5 at pi=100%: VE4 -> fr_q05

## Monitoring-pays region (VE3 or VE4 preferred): 37 of 144 sweep cells

- adv: 0.4@pi=75%, 0.4@pi=100%, 0.6@pi=50%, 0.6@pi=75%
- T: 1000@pi=100%, 2000@pi=75%, 2000@pi=100%
- B: 100@pi=100%, 200@pi=75%, 200@pi=100%, 400@pi=25%, 400@pi=50%, 400@pi=75%, 800@pi=50%, 800@pi=75%
- delay: 1@pi=50%, 1@pi=75%, 1@pi=100%, 5@pi=50%, 5@pi=75%, 5@pi=100%, 24@pi=75%, 24@pi=100%, 50@pi=75%, 50@pi=100%, 100@pi=75%, 100@pi=100%
- price: 0.01@pi=50%, 0.01@pi=75%, 0.01@pi=100%, 0.05@pi=50%, 0.05@pi=75%, 0.05@pi=100%, 0.1@pi=75%, 0.1@pi=100%, 0.25@pi=75%, 0.25@pi=100%