# T78 results: replication of T77 (32 cells per family)

256 cells; VE5b pays in 62, harmful in 139; cells with n_rev < 2: 10.

- ucb: area 0.917; intervals above 1; reserve (> 20) in 162 cells, paying 62, harmful 50; mean saving of the rule 8.96
- plugin: area 0.957; intervals above 4; reserve (> 20) in 91 cells, paying 57, harmful 15; mean saving of the rule 10.69
- oracle: area 0.865; intervals above 0; reserve (> 20) in 139 cells, paying 55, harmful 55; mean saving of the rule 5.81
- blind: area 0.854; intervals above 4; reserve (> 20) in 147 cells, paying 58, harmful 59; mean saving of the rule 7.57
- blind_hat: area 0.854; intervals above 4; reserve (> 20) in 140 cells, paying 58, harmful 54; mean saving of the rule 8.43
- ucb_on: area 0.804; intervals above 2; reserve (> 20) in 190 cells, paying 62, harmful 81; mean saving of the rule 6.77
- ucb_st: area 0.822; intervals above 3; reserve (> 20) in 164 cells, paying 61, harmful 61; mean saving of the rule 8.13
- ucb_mis: area 0.646; intervals above 15; reserve (> 20) in 201 cells, paying 59, harmful 101; mean saving of the rule 5.71
- plugin_on: area 0.846; intervals above 10; reserve (> 20) in 127 cells, paying 55, harmful 45; mean saving of the rule 8.53
- plugin_st: area 0.874; intervals above 6; reserve (> 20) in 93 cells, paying 54, harmful 25; mean saving of the rule 9.76
- plugin_mis: area 0.718; intervals above 29; reserve (> 20) in 114 cells, paying 44, harmful 50; mean saving of the rule 6.23
- always: mean saving 4.19; best per-cell choice 11.99

## Decision-value contrasts (mean saving per cell; family-bootstrap 95 percent interval)

- PRIMARY plug-in minus blind (estimated prevalence): +2.27 [+0.90, +3.71]
- plug-in minus blind (true prevalence): +3.13 [+0.85, +6.53]
- upper-bound minus blind (estimated): +0.53 [-0.46, +1.43]
- plug-in minus always: +6.50 [+2.21, +11.82]
- upper-bound minus always: +4.76 [+1.62, +8.75]
- blind (estimated) minus always: +4.23 [+0.82, +8.53]

## Primary contrast with one family dropped

- without beijing: +2.59 [+1.17, +4.00]
- without insects: +2.48 [+0.99, +3.97]
- without usp_Airlines: +2.05 [+0.63, +3.66]
- without usp_Electricity: +1.82 [+0.69, +3.14]
- without usp_ForestCoverType: +1.94 [+0.66, +3.48]
- without usp_PokerHand: +2.18 [+0.72, +3.81]
- without usp_Powersupply: +2.53 [+0.99, +3.99]
- without usp_Rialto: +2.56 [+1.11, +4.06]

## Area paired differences (plug-in minus blind, estimated prevalence)

- +0.104 [+0.036, +0.205]

## Mismatch: decision-value contrast with the blind comparator

- plugin_on: +0.10 [-0.25, +0.48]
- plugin_st: +1.34 [+0.06, +2.90]
- plugin_mis: -2.19 [-3.58, -0.99]
- ucb_on: -1.65 [-3.61, -0.11]
- ucb_st: -0.29 [-2.74, +1.61]
- ucb_mis: -2.71 [-5.76, -0.37]
