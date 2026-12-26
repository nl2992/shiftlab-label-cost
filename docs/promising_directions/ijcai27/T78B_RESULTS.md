# T78b (post hoc): onset split, mean-onset baseline, cut sweep

Decision-value contrast plug-in minus blind (estimated prevalence), cut 20, by onset:
- immediate (85 cells, paying 41): -0.43 [-1.27, +0.04]
- uniform (86 cells, paying 21): +1.29 [-0.57, +3.74]
- late (85 cells, paying 0): +5.96 [+2.09, +10.58]
- without late cells: +0.43 [-0.36, +1.23]
- late cells' share of the total gain: 0.87

Closed-form mean-onset baseline pi_hat (rho (2 q1 - 1)(T - D - onset) - c_s), onset 0 / 500 / 800:
- rule mean saving 11.12, plug-in 10.69, blind 8.43, blind plus never-under-late 10.68
- areas: simple 0.961, plug-in 0.957, blind 0.854
- plug-in minus simple: -0.42 [-0.92, -0.01]
- simple minus blind: +2.69 [+1.10, +4.45]

Cut sweep, plug-in minus blind (estimated prevalence):
- cut 10: +2.61 [+0.47, +5.86]
- cut 20: +2.27 [+0.90, +3.65]
- cut 30: +1.91 [+0.86, +3.01]
- cut 40: +1.11 [+0.33, +2.11]
- cut 60: +0.01 [-1.30, +1.37]
- cut 80: -0.18 [-0.76, +0.44]

Counts at cut 20 (reserved / paying / harmful; mean saving):
- blind_hat: 140 / 58 / 54; 8.43
- plugin: 91 / 57 / 15; 10.69
- simple: 85 / 58 / 11; 11.12
- always: 256 / 62 / 139; 4.19
