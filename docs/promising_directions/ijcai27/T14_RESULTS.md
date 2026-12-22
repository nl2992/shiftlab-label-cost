# T14 results: three new independent natural-drift families

Protocol `T14_PROTOCOL.md` (written before any loss was computed). Recipe, eligibility and definitions as D4 and T11. Query seeds 11000 to 11049 are paired; the unit of inference is the family, so only the family count (3) and the episode counts below are reported, with no interval across families.

## Streams

| family | rows | episodes | eligible | err incumbent | err challenger | eligible disagreement | positive rate | valid |
|---|---|---|---|---|---|---|---|---|
| t14_bank_uci222 | 45211 | 20 | 17 | 0.259 | 0.110 | 0.231 | 0.117 | True |
| t14_onp_uci332 | 39644 | 18 | 14 | 0.497 | 0.464 | 0.301 | 0.534 | True |
| t14_intel_lab | 1819114 | 20 | 13 | 0.646 | 0.406 | 0.376 | 0.897 | True |

## Reversal prevalence (policy-independent, events [1000, 2000))

| family | eligible | loose | main | strict | main share |
|---|---|---|---|---|---|
| t14_bank_uci222 | 17 | 0 | 0 | 0 | 0.000 |
| t14_onp_uci332 | 14 | 0 | 0 | 0 | 0.000 |
| t14_intel_lab | 13 | 0 | 0 | 0 | 0.000 |
| pooled | 44 | 0 | 0 | 0 | 0.000 |

Family-equal mean main share 0.000; the break-even prevalence in T13 is 0.20, and the earlier 11-family pooled estimate is 6.3% [2.1%, 17.0%].

## Paired arm cost per episode (mean over 50 seeds; lower is better)

| family | episodes | VE5b | VE3 | P3b_ungated | P7s_stop | VE5b - Stop (mean per episode) | episodes VE5b cheaper than Stop |
|---|---|---|---|---|---|---|---|
| t14_bank_uci222 | 17 | 195.5 | 194.8 | 207.3 | 202.4 | -6.9 | 6 / 17 |
| t14_onp_uci332 | 14 | 991.3 | 991.0 | 979.8 | 978.8 | +12.4 | 4 / 14 |
| t14_intel_lab | 13 | 786.4 | 786.4 | 817.0 | 809.7 | -23.3 | 11 / 13 |
| pooled | 44 | | | | | -5.6 | 21 / 44 |

Positive VE5b - Stop means VE5b costs more than stopping at the verdict (the earlier pooled estimate on natural drift was +5.7 per episode).

## Reading

- No reversal under any definition in 44 eligible episodes of the three new families (0 of 44). This agrees with the 11-family estimate (6.3% [2.1%, 17.0%]) and with prevalence below the 0.20 break-even. Three families with zero reversals support the low-prevalence reading but do not by themselves bound the family-level rate tightly, and the earlier interval is not recomputed.
- Pre-registered expectation "VE5b costs more than P7s_stop on natural drift" held in 1 of 3 families (Online News, +12.4) and failed in 2 (Bank -6.9, Intel -23.3), pooled -5.6 per episode. The expectation about the cost difference was wrong in sign for the pooled sample and is reported as such.
- The difference is not from reversal capture: there are no reversals and the rollback count is 0.000 to 0.003 per run in every arm. It comes from the promotion side. VE5b and VE3 buy 62 to 78 labels in Bank and Intel (Stop buys 16 to 41) and promote the challenger earlier when it is clearly better (Intel, Bank), and in Online News they promote in 7% of runs against 38% for Stop, where the challenger's edge is small. So the pooled VE5b-Stop number mixes the promotion rule with the monitoring layer; the earlier +5.7 on the 11 families (T22) is likewise a mixture and neither number isolates the value of rollback monitoring.
- The incumbent in Bank is weak (error 0.259 against 0.110 for the challenger, positive rate 0.117) and in Intel both models are poor (0.646, 0.406); these are the frozen recipe applied without tuning, so the streams are valid but not typical deployment settings.
