# P2-45 leave-one-family-out held-out result (prereg P2_45_PREREGISTRATION.md)

Held-out: odd-indexed eligible episodes, new seeds 8000-8049. LOFO = VE5 with constants chosen from the other families (P2_45_FOLD_CHOICES.json); VE5b = frozen (0.3, 3.0). Independent families: 7 (air_beijing, air_quality_co, bike_hour, elec, metro, openml_ldpa, rialto); 19 streams. Families other than air_beijing and elec are single streams, so the family-level inference rests on few units.

## spliced: per-family mean cost (stream-equal weight inside a family)

| family | LOFO | VE5b | VE3 | VE3b | fr80_q05 | P7s_native |
|---|---|---|---|---|---|---|
| air_beijing | 275.0 | 275.2 | 272.2 | 272.6 | 272.0 | 274.2 |
| air_quality_co | 499.9 | 498.3 | 518.4 | 514.4 | 518.4 | 517.5 |
| bike_hour | 332.7 | 333.6 | 389.7 | 364.4 | 398.4 | 365.4 |
| elec | 291.3 | 290.5 | 302.8 | 298.7 | 305.3 | 300.3 |
| metro | 192.5 | 194.2 | 397.9 | 320.3 | 444.3 | 252.0 |
| openml_ldpa | 528.1 | 529.8 | 588.9 | 572.0 | 595.3 | 587.7 |
| rialto | 171.6 | 171.1 | 181.1 | 179.2 | 181.1 | 184.8 |
| **mean over families** | 327.3 | 327.5 | 378.7 | 360.2 | 387.8 | 354.5 |

| arm | labels | detection | false rb/episode |
|---|---|---|---|
| LOFO | 101.3 | 0.356 | 0.012 |
| VE5b | 101.8 | 0.358 | 0.012 |
| VE3 | 82.4 | 0.104 | 0.000 |
| VE3b | 88.4 | 0.241 | 0.001 |
| fr80_q05 | 77.7 | 0.000 | 0.000 |
| P7s_native | 127.4 | 0.298 | 0.001 |

LOFO minus reference (cluster bootstrap over FAMILIES; stream-level in brackets, pseudo-replicated):

| ref | families: mean diff [95% CI] | streams: mean diff [95% CI] |
|---|---|---|
| VE5b | -0.21 [-1.39, +0.75] | +0.22 [-1.27, +1.30] |
| VE3 | -51.71 [-117.08, -11.08] | -23.18 [-100.99, -5.81] |
| VE3b | -33.15 [-72.73, -8.61] | -14.74 [-62.84, -3.67] |
| fr80_q05 | -60.88 [-143.94, -12.28] | -27.55 [-112.60, -6.23] |
| P7s_native | -27.29 [-48.13, -11.48] | -13.65 [-45.58, -5.37] |

## control: per-family mean cost (stream-equal weight inside a family)

| family | LOFO | VE5b | VE3 | VE3b | fr80_q05 | P7s_native |
|---|---|---|---|---|---|---|
| air_beijing | 278.4 | 278.5 | 277.5 | 277.7 | 277.5 | 278.2 |
| air_quality_co | 455.6 | 455.6 | 455.5 | 455.4 | 455.4 | 463.7 |
| bike_hour | 284.1 | 284.4 | 281.9 | 282.1 | 281.8 | 298.1 |
| elec | 269.6 | 269.6 | 268.8 | 268.9 | 268.8 | 277.2 |
| metro | 126.1 | 126.0 | 125.6 | 125.5 | 125.5 | 143.2 |
| openml_ldpa | 482.4 | 482.8 | 480.9 | 480.9 | 480.8 | 482.6 |
| rialto | 124.7 | 124.8 | 124.5 | 124.4 | 124.4 | 133.1 |
| **mean over families** | 288.7 | 288.8 | 287.8 | 287.8 | 287.7 | 296.6 |

| arm | labels | detection | false rb/episode |
|---|---|---|---|
| LOFO | 92.5 | 0.000 | 0.014 |
| VE5b | 92.5 | 0.000 | 0.014 |
| VE3 | 78.3 | 0.000 | 0.000 |
| VE3b | 79.6 | 0.000 | 0.002 |
| fr80_q05 | 77.2 | 0.000 | 0.000 |
| P7s_native | 99.8 | 0.000 | 0.002 |

LOFO minus reference (cluster bootstrap over FAMILIES; stream-level in brackets, pseudo-replicated):

| ref | families: mean diff [95% CI] | streams: mean diff [95% CI] |
|---|---|---|
| VE5b | -0.09 [-0.29, +0.02] | -0.04 [-0.21, +0.03] |
| VE3 | +0.89 [+0.37, +1.76] | +0.84 [+0.42, +1.56] |
| VE3b | +0.86 [+0.40, +1.62] | +0.75 [+0.38, +1.49] |
| fr80_q05 | +0.97 [+0.43, +1.87] | +0.89 [+0.46, +1.72] |
| P7s_native | -8.14 [-14.80, +0.54] | -6.08 [-13.79, +0.41] |

## Reading (honest)
- Leave-one-family-out selection does not change the result. The grid choice was weakly determined (selection criterion spread about 2 of roughly 260; P2_45_SELECTION.md), and held-out LOFO and the frozen VE5b are statistically indistinguishable (spliced -0.21 [-1.39, +0.75] over families; control -0.09 [-0.29, +0.02]). The frozen constants therefore were not overfit to any one family in the sense tested here: a choice made without the held-out family performs the same.
- The frozen VE5b held-out performance is consistent with the P2-40 real check (spliced mean 327.3 here over families vs 300.9 there over streams; the families average differs from the stream average, the ordering is the same: VE5b below VE4 (360.2), native (354.5), VE3 (378.7), front reserve (387.8); false rollbacks 0.012 spliced and 0.014 control per episode).
- Gains are concentrated in a few families (metro 194 vs 320 for VE4; bike_hour, openml_ldpa); in air_beijing the front reserve and VE3 are slightly cheaper (272 vs 275). In controls VE5b costs about 0.9 more than VE3/front reserve.
- Limits: 7 families with eligible episodes (spam has none), five of them single streams, so the family-level interval rests on few units; the held-out half of episodes was already used for N9/P2-40 confirmation with other seeds (episode reuse, disclosed in the prereg); the splice is synthetic. The grid is small, so this tests robustness to constant choice within the grid, not to arbitrary re-design.
Raw rows: runs/n45_sel.jsonl.gz, runs/n45_eval.jsonl.gz.
