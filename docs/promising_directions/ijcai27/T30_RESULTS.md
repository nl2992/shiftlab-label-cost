# T30 results (ARIS round 4 todos 3, 4, 5)

## A. Paired family bootstrap of pi* - prevalence (matched promotion, 11 families, 4000 resamples)

Discarded resamples (no reversal or no stable episode): 3. Resamples with no saving (g <= 0, e > 0: VE5b never pays; counted as break-even above prevalence): 138.
5th percentile of pi* - prevalence: 0.028; median 0.231; share of resamples with pi* > prevalence: 0.995.
Reading (preregistered): the directional claim stays

## B. Rollback timing on window-stable ForestCoverType and Electricity episodes (VE5b rerun, seeds 10000-10049)

Promoted runs 700 of 750; runs with a rollback 257; rollbacks 257; inside events 1000-1999: 0 (0.00).
Median post-rollback challenger loss share over the next 300 events: 0.373 (n 257); share of rollbacks with loss share > 0.5: 0.08.

| dataset | episode | promoted runs | runs with rollback | median rollback index | median post-rollback loss share |
|---|---|---|---|---|---|
| usp_Electricity | 0 | 50 | 7 | 163.0 | 0.08 |
| usp_Electricity | 1 | 50 | 0 | - | - |
| usp_Electricity | 2 | 50 | 0 | - | - |
| usp_Electricity | 3 | 50 | 23 | 320.0 | 0.25 |
| usp_Electricity | 4 | 50 | 24 | 836.0 | 0.49 |
| usp_Electricity | 17 | 50 | 48 | 187.0 | 0.45 |
| usp_Electricity | 18 | 50 | 3 | 146.0 | 0.42 |
| usp_ForestCoverType | 0 | 50 | 0 | - | - |
| usp_ForestCoverType | 5 | 50 | 0 | - | - |
| usp_ForestCoverType | 6 | 0 | 0 | - | - |
| usp_ForestCoverType | 7 | 50 | 5 | 175.0 | 0.29 |
| usp_ForestCoverType | 8 | 50 | 47 | 403.0 | 0.37 |
| usp_ForestCoverType | 9 | 50 | 50 | 193.5 | 0.41 |
| usp_ForestCoverType | 10 | 50 | 50 | 383.5 | 0.27 |
| usp_ForestCoverType | 19 | 50 | 0 | - | - |

Reading (preregistered): responses to underperformance; the word 'unnecessary' is dropped for these rollbacks

## C. Measured reversal span (main-definition reversal episodes, events 1000-1999)

Episodes 24. Span (onset to the maximum of the cumulative excess): mean 727, median 776 events. Remaining span 1000 - onset: mean 848.
Proposition 5 threshold at pi 0.063, c_q 0.05, q0 0.5: at the mean measured span 0.211; at the median span 0.204; at the mean remaining span 0.195; observed Delta 0.27.
Reading (preregistered): the observed strength clears the any-monitor bound at the measured span

## Post hoc additions (round 5 review; descriptive)

- Challenger loss share on disagreements from promotion to rollback: median 0.476 (n 257), share above 0.5: 0.41; median promotion-to-rollback 185 events.
- Measured disagreement rate of the 24 reversal episodes (window 1000-1999): median 0.253, mean 0.310, range 0.10-1.00; the t01 threshold at the median is 0.209.
