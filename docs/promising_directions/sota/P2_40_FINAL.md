# P2-40 final block (fresh worlds 112000-112499, run once; VE5b frozen)

| cell | arm | cost | labels | det promoted | unnecessary rb/world |
|---|---|---|---|---|---|
| center | VE5b | 274.3 | 180.1 | 0.18 | 0.000 |
| center | VE3 | 270.2 | 114.3 | 0.08 | 0.000 |
| center | VE3b | 273.4 | 148.5 | 0.13 | 0.000 |
| center | fr80_q05 | 269.0 | 95.5 | 0.00 | 0.000 |
| center | P7s_native | 291.2 | 177.9 | 0.12 | 0.000 |
| center | P3b_ungated | 292.4 | 199.8 | 0.21 | 0.000 |
| center | P7s_stop | 281.1 | 64.0 | 0.00 | 0.000 |
| center | discern_literal | 269.9 | 82.6 | 0.00 | 0.000 |
| onset=500 | VE5b | 293.2 | 177.3 | 0.28 | 0.000 |
| onset=500 | VE3 | 296.6 | 128.5 | 0.20 | 0.000 |
| onset=500 | VE3b | 297.9 | 164.1 | 0.29 | 0.000 |
| onset=500 | fr80_q05 | 295.5 | 95.4 | 0.00 | 0.000 |
| onset=500 | P7s_native | 289.9 | 186.4 | 0.28 | 0.000 |
| onset=500 | P3b_ungated | 287.1 | 199.8 | 0.31 | 0.000 |
| onset=500 | P7s_stop | 283.0 | 99.9 | 0.00 | 0.000 |
| onset=500 | discern_literal | 296.3 | 87.7 | 0.00 | 0.000 |
| adv=0.4 | VE5b | 258.5 | 160.0 | 0.79 | 0.000 |
| adv=0.4 | VE3 | 280.5 | 119.1 | 0.43 | 0.000 |
| adv=0.4 | VE3b | 276.8 | 141.9 | 0.70 | 0.000 |
| adv=0.4 | fr80_q05 | 286.9 | 95.5 | 0.00 | 0.000 |
| adv=0.4 | P7s_native | 293.2 | 190.6 | 0.73 | 0.000 |
| adv=0.4 | P3b_ungated | 285.6 | 199.8 | 0.83 | 0.000 |
| adv=0.4 | P7s_stop | 299.8 | 63.5 | 0.00 | 0.000 |
| adv=0.4 | discern_literal | 293.4 | 82.6 | 0.00 | 0.000 |
| regime=stable | VE5b | 218.6 | 127.5 | nan | 0.000 |
| regime=stable | VE3 | 215.5 | 96.4 | nan | 0.000 |
| regime=stable | VE3b | 215.9 | 101.0 | nan | 0.000 |
| regime=stable | fr80_q05 | 215.4 | 95.5 | nan | 0.000 |
| regime=stable | P7s_native | 221.4 | 116.7 | nan | 0.000 |
| regime=stable | P3b_ungated | 229.0 | 199.8 | nan | 0.000 |
| regime=stable | P7s_stop | 217.7 | 58.5 | nan | 0.000 |
| regime=stable | discern_literal | 198.5 | 82.6 | nan | 0.000 |
| regime=no_benefit | VE5b | 237.0 | 119.3 | nan | 0.000 |
| regime=no_benefit | VE3 | 237.0 | 119.3 | nan | 0.000 |
| regime=no_benefit | VE3b | 237.0 | 119.3 | nan | 0.000 |
| regime=no_benefit | fr80_q05 | 237.0 | 119.3 | nan | 0.000 |
| regime=no_benefit | P7s_native | 245.0 | 198.0 | nan | 0.000 |
| regime=no_benefit | P3b_ungated | 245.2 | 199.8 | nan | 0.000 |
| regime=no_benefit | P7s_stop | 245.3 | 196.9 | nan | 0.000 |
| regime=no_benefit | discern_literal | 244.7 | 196.7 | nan | 0.000 |

## mean3 (center, onset=500, adv=0.4) and paired difference VE5b - reference

| reference | ref mean3 | VE5b mean3 | diff [95% CI] |
|---|---|---|---|
| VE3 | 282.43 | 275.33 | -7.09 [-8.32,-5.87] |
| VE3b | 282.72 | 275.33 | -7.38 [-8.53,-6.24] |
| fr80_q05 | 283.81 | 275.33 | -8.48 [-9.74,-7.22] |
| P7s_native | 291.43 | 275.33 | -16.10 [-17.95,-14.25] |
| P3b_ungated | 288.39 | 275.33 | -13.06 [-14.92,-11.20] |
| P7s_stop | 287.96 | 275.33 | -12.63 [-14.57,-10.69] |
| discern_literal | 286.57 | 275.33 | -11.23 [-12.77,-9.70] |

## Per-cell paired difference VE5b - VE3 / VE4

- center: VE3 +4.02 [+3.04,+5.01]; VE3b +0.82 [-0.10,+1.74]
- onset=500: VE3 -3.36 [-5.34,-1.37]; VE3b -4.66 [-6.67,-2.65]
- adv=0.4: VE3 -21.95 [-24.42,-19.47]; VE3b -18.31 [-20.68,-15.95]
- regime=stable: VE3 +3.11 [+2.80,+3.41]; VE3b +2.65 [+2.34,+2.96]
- regime=no_benefit: VE3 +0.00 [+0.00,+0.00]; VE3b +0.00 [+0.00,+0.00]

budget violations: 0 ; rows: 20000

## Reading (honest)
- On fresh worlds, run once with the frozen VE5b, mean3 net cost is lowest for VE5b of all eight policies (275.3): -7.1 [-8.3,-5.9] vs VE3, -7.4 vs VE4, -8.5 vs the front reserve, -11.2 vs DISCERN-literal, -12.6 vs stop-at-verdict, -13.1 vs ungated, -16.1 vs P7s native. The gain is concentrated in the strong early reversal cell (adv=0.4: 258.5 vs 276.8 for VE4; detection 0.79 vs 0.70 at 160 vs 142 labels; P7s native 0.73 at 191 labels and ungated 0.83 at 200).
- It is not uniformly better: in the weak-reversal center cell it is +4.0 vs VE3 (180 vs 114 labels spent for 0.18 detection), in the stable world it costs +3.1 vs VE3 (128 vs 96 labels) and +20.1 vs DISCERN-literal (218.6 vs 198.5), and in onset=500 stop-at-verdict (283.0) and ungated (287.1) beat it (293.2). No benefit world: identical to VE3/VE4 (no promotion). False rollbacks 0 in all cells; budget violations 0.
- The mean3 advantage is a statement about the three-cell average with one strong cell; the map (P2-42) shows the preferred policy depends on reversal probability, so the mean3 is not a universal ranking.
- Limits: synthetic binary-regime worlds; single fresh block; VE5b was selected after VE5 failed its dev targets (two iterations on dev; the validation gate was relaxed by 0.9 labels, openly); the real-stream check follows separately.
Raw rows: runs/n40b_final.jsonl.gz, runs/n40b_final_ref.jsonl.gz.
