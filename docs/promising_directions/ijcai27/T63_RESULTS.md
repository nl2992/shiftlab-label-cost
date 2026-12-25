# T63 results: a bound frozen on earlier episodes against held-out matched savings

Preregistration: T63_PREREGISTRATION.md. Pooled development q1 for families without a reversal: 0.656. Excluded (fewer than 4 episodes): [('uci_appliances', 1), ('usp_NOAA', 2)].

| family | dev/hold episodes | pi_hat | rho_hat | q0_hat | q1_hat | V* (frozen) | gross term | realised hold-out saving | dev saving |
|---|---|---|---|---|---|---|---|---|---|
| beijing | 75/75 | 0.086 | 0.187 | 0.20 | 0.67 | 3.00 | 3.51 | -3.5 | -2.4 |
| bike_uci275 | 3/3 | 0.125 | 0.085 | 0.29 | 0.66 | 1.08 | 1.72 | -1.6 | -0.3 |
| insects | 75/76 | 0.033 | 0.298 | 0.29 | 0.68 | 1.71 | 2.30 | -1.5 | +2.0 |
| metro_uci492 | 7/7 | 0.188 | 0.301 | 0.45 | 0.65 | 8.79 | 11.09 | -5.7 | -2.6 |
| steel_uci851 | 3/3 | 0.625 | 0.236 | 0.43 | 0.70 | 36.86 | 38.32 | -0.9 | +2.3 |
| tetouan_uci849 | 9/9 | 0.050 | 0.133 | 0.22 | 0.66 | 0.79 | 1.22 | -2.8 | -4.5 |
| usp_Airlines | 5/6 | 0.083 | 0.456 | 0.43 | 0.66 | 6.10 | 7.97 | -1.7 | +0.0 |
| usp_Electricity | 4/5 | 0.100 | 0.440 | 0.16 | 0.66 | 8.68 | 9.21 | -42.5 | -83.4 |
| usp_ForestCoverType | 4/4 | 0.100 | 0.435 | 0.29 | 0.66 | 8.20 | 9.11 | -98.0 | -10.3 |
| usp_PokerHand | 7/8 | 0.188 | 0.356 | 0.36 | 0.67 | 13.30 | 14.63 | -8.2 | -13.5 |
| usp_Powersupply | 4/5 | 0.100 | 0.150 | 0.38 | 0.66 | 1.76 | 2.82 | -1.4 | -0.8 |
| usp_Rialto | 7/8 | 0.562 | 0.354 | 0.39 | 0.61 | 26.21 | 28.35 | -2.7 | +3.5 |
| usp_SensorStream | 4/4 | 0.100 | 0.205 | 0.07 | 0.66 | 3.70 | 4.04 | -0.0 | -1.0 |

Spearman(V*, realised hold-out saving) = -0.225, one-sided permutation p = 0.769 over 13 families.

Spearman(gross term, realised hold-out saving) = -0.225, one-sided permutation p = 0.769 over 13 families.

Spearman(development mean saving, realised hold-out saving) = +0.731, one-sided permutation p = 0.004 over 13 families.

Families whose realised hold-out saving exceeds the frozen V*: 0 of 13.

Reading. The frozen bound is consistent with every held-out family (realised saving exceeds it in 0 of 13) but it does not rank them: Spearman -0.23 (permutation p 0.77), identical to the gross term, because the 13 audited families sit in a narrow range where the bound is below 15 cost units for 11 of them and the realised savings are small and mostly negative. The development mean saving of VE5b itself predicts the hold-out mean (Spearman +0.73, p 0.004), which says the families differ persistently in how much monitoring costs or saves, and that the bound built from five summary quantities does not capture that difference on natural drift. The screen's ranking evidence therefore rests on the simulated configurations, where the range of the bound is wide (0 to over 900), and is not carried over to natural streams by this test.
