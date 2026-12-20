# P2-45 selection (even-indexed eligible episodes, seeds 0-19; criterion = mean over families of (spliced + control)/2 net cost; lower is better)

Families: air_beijing, air_quality_co, bike_hour, elec, metro, openml_ldpa, rialto, spam

All-family criterion: 0.2_2.0=265.59, 0.2_3.0=263.73, 0.2_5.0=265.26, 0.3_2.0=264.15, 0.3_3.0=264.69, 0.3_5.0=264.83, 0.4_2.0=265.43, 0.4_3.0=263.89, 0.4_5.0=265.15

| held-out family | chosen (p1_ref, start) | criterion of chosen | criterion of frozen (0.3,3.0) | spread (max-min over grid) | differs from frozen |
|---|---|---|---|---|---|
| air_beijing | (0.2, 3.0) | 257.79 | 258.87 | 1.96 | yes |
| air_quality_co | (0.2, 3.0) | 272.97 | 274.04 | 2.13 | yes |
| bike_hour | (0.2, 3.0) | 261.33 | 262.48 | 2.26 | yes |
| elec | (0.4, 3.0) | 257.72 | 258.53 | 1.89 | yes |
| metro | (0.2, 3.0) | 278.27 | 279.09 | 1.76 | yes |
| openml_ldpa | (0.2, 3.0) | 231.39 | 232.67 | 2.28 | yes |
| rialto | (0.2, 3.0) | 289.07 | 290.09 | 1.99 | yes |
| spam | (0.3, 2.0) | 260.96 | 261.77 | 1.87 | yes |
