# T28 results (ARIS round 2): matched-promotion break-even

Checks: 26500 paired runs; VE5b reproduction mismatches 0; promotion differences between VE5b and Stop-matched 0.

## Matched promotion (VE5b minus Stop-matched)

- Episode weighting: g 13.9, e 5.4, pi* 0.278 (family bootstrap 95% [0.05, 0.94]); prevalence 0.063.
- Equal-family weighting: g 29.0, e 15.6, pi* 0.349.
- Leave-one-family-out: prevalence below pi* in 11 of 11 folds.

| family | n episodes | reversals | mean cost change on reversal episodes | on stable episodes |
|---|---|---|---|---|
| beijing | 150 | 12 | 0.8 | 3.1 |
| insects | 151 | 2 | -142.7 | 1.7 |
| uci_appliances | 1 | 1 | -0.0 | n/a |
| usp_Airlines | 11 | 0 | n/a | 0.9 |
| usp_Electricity | 9 | 2 | -0.0 | 78.0 |
| usp_ForestCoverType | 8 | 0 | n/a | 54.2 |
| usp_NOAA | 2 | 0 | n/a | 0.0 |
| usp_PokerHand | 15 | 1 | -27.3 | 13.4 |
| usp_Powersupply | 9 | 0 | n/a | 1.1 |
| usp_Rialto | 15 | 6 | -4.9 | 2.9 |
| usp_SensorStream | 8 | 0 | n/a | 0.5 |

## End to end (VE5b minus P7s_stop, as in T13)

- Episode weighting: g 32.2, e 8.2, pi* 0.204 (family bootstrap 95% [0.08, 0.89]); prevalence 0.063.
- Equal-family weighting: g 45.9, e 17.8, pi* 0.279.
- Leave-one-family-out: prevalence below pi* in 11 of 11 folds.

| family | n episodes | reversals | mean cost change on reversal episodes | on stable episodes |
|---|---|---|---|---|
| beijing | 150 | 12 | -30.6 | 1.5 |
| insects | 151 | 2 | -175.6 | 6.9 |
| uci_appliances | 1 | 1 | -19.1 | n/a |
| usp_Airlines | 11 | 0 | n/a | 18.0 |
| usp_Electricity | 9 | 2 | -23.6 | 36.6 |
| usp_ForestCoverType | 8 | 0 | n/a | 9.5 |
| usp_NOAA | 2 | 0 | n/a | 0.0 |
| usp_PokerHand | 15 | 1 | -34.2 | 38.8 |
| usp_Powersupply | 9 | 0 | n/a | 7.1 |
| usp_Rialto | 15 | 6 | 7.8 | 65.2 |
| usp_SensorStream | 8 | 0 | n/a | -5.7 |

Reading (preregistered): matched pi* 0.278; leave-one-out folds with prevalence below pi*: 11 of 11. The sentence 'prevalence lies below break-even' stays.

## Post hoc diagnostics (round 3; descriptive, not preregistered)

- Matched leave-one-family-out pi* range: 0.19 to 0.79.
- Reversal episodes with a positive matched saving: 8 of 24; the two largest savings (208.0, 77.3; insects_incremental_abrupt_balanced, insects_incremental_abrupt_balanced) are 86% of the total saving.
- Share of promoted VE5b runs with a rollback on window-stable episodes, by family: beijing 0.04 (5800 runs); insects 0.01 (10200 runs); usp_Airlines 0.00 (100 runs); usp_Electricity 0.30 (350 runs); usp_ForestCoverType 0.43 (350 runs); usp_PokerHand 0.11 (450 runs); usp_Powersupply 0.00 (300 runs); usp_Rialto 0.01 (200 runs); usp_SensorStream 0.00 (250 runs); overall 0.035.
- Source-level matched VE5b minus Stop-matched, equal-family mean [family bootstrap] (fig_natural right panel): usp +16.0 [+1.6, +35.0] (8 families); insects -0.2 [-0.2, -0.2] (1 families); uci +1.5 [+0.0, +2.9] (2 families)
