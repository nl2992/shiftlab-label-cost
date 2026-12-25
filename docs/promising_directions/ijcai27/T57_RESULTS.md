# T57 results: VE5b component ablations

Preregistration: T57_PREREGISTRATION.md (with amendment). 800 paired worlds per cell; saving is cost of Stop minus cost of the arm; diff is saving minus the saving of full VE5b (paired bootstrap 95% interval).

## strong-common (pi 0.5, p1 0.15)

| arm | saving [CI] | diff vs full [CI] | false rb | detection | labels |
|---|---|---|---|---|---|
| VE5b | 140.9 [131.4, 150.9] | +0.0 [+0.0, +0.0] | 0.000 | 1.00 | 43 |
| VE5b-no_floor | 0.0 [0.0, 0.0] | -140.9 [-150.9, -131.4] | 0.000 | 0.00 | 0 |
| VE5b-no_sr | 39.1 [34.6, 44.1] | -101.8 [-109.7, -94.0] | 0.000 | 0.71 | 22 |
| VE5b-no_ramp_full | 153.4 [142.3, 164.9] | +12.5 [+10.4, +14.7] | 0.000 | 1.00 | 113 |
| VE5b-fixed_bet | 140.6 [131.3, 150.4] | -0.3 [-1.8, +1.3] | 0.000 | 1.00 | 42 |
| VE5b-no_discount | 142.1 [132.7, 152.3] | +1.3 [-0.3, +2.9] | 0.000 | 1.00 | 41 |
| VE5b-prior_strong | 136.0 [126.8, 145.7] | -4.9 [-6.6, -3.2] | 0.000 | 1.00 | 48 |
| VE5b-reserve_0 | 141.1 [131.6, 151.1] | +0.2 [-1.4, +1.9] | 0.000 | 1.00 | 42 |
| VE5b-reserve_100 | 140.8 [131.5, 150.7] | -0.1 [-1.8, +1.8] | 0.000 | 1.00 | 43 |
| VE5b-hmin_0 | 140.5 [131.0, 150.3] | -0.4 [-2.1, +1.2] | 0.000 | 1.00 | 44 |
| VE5b-hmin_400 | 141.5 [132.2, 151.5] | +0.6 [-0.9, +2.2] | 0.000 | 1.00 | 40 |
| VE5b-floor_0.02 | 118.4 [110.5, 127.3] | -22.4 [-25.9, -18.9] | 0.000 | 1.00 | 26 |
| VE5b-floor_0.10 | 147.7 [137.7, 158.2] | +6.8 [+5.3, +8.4] | 0.000 | 1.00 | 63 |

## strong-rare (pi 0.1, p1 0.15)

| arm | saving [CI] | diff vs full [CI] | false rb | detection | labels |
|---|---|---|---|---|---|
| VE5b | 19.1 [13.5, 25.0] | +0.0 [+0.0, +0.0] | 0.000 | 1.00 | 55 |
| VE5b-no_floor | 0.0 [0.0, 0.0] | -19.1 [-25.0, -13.5] | 0.000 | 0.00 | 0 |
| VE5b-no_sr | 3.6 [1.6, 5.8] | -15.4 [-20.2, -11.0] | 0.000 | 0.63 | 25 |
| VE5b-no_ramp_full | 9.8 [3.3, 16.9] | -9.3 [-10.4, -8.0] | 0.000 | 1.00 | 185 |
| VE5b-fixed_bet | 19.6 [14.0, 25.6] | +0.5 [-0.1, +1.1] | 0.000 | 1.00 | 55 |
| VE5b-no_discount | 20.0 [14.4, 26.1] | +0.9 [+0.3, +1.6] | 0.000 | 1.00 | 54 |
| VE5b-prior_strong | 18.3 [13.0, 24.0] | -0.8 [-1.6, -0.1] | 0.000 | 1.00 | 56 |
| VE5b-reserve_0 | 19.4 [13.8, 25.5] | +0.4 [-0.2, +1.0] | 0.000 | 1.00 | 55 |
| VE5b-reserve_100 | 19.8 [14.4, 25.8] | +0.7 [+0.0, +1.3] | 0.000 | 1.00 | 54 |
| VE5b-hmin_0 | 19.5 [13.8, 25.7] | +0.4 [-0.3, +1.2] | 0.000 | 1.00 | 57 |
| VE5b-hmin_400 | 19.9 [14.4, 25.8] | +0.8 [+0.2, +1.5] | 0.000 | 1.00 | 51 |
| VE5b-floor_0.02 | 19.1 [14.2, 24.3] | +0.1 [-1.3, +1.3] | 0.000 | 1.00 | 24 |
| VE5b-floor_0.10 | 17.2 [11.3, 23.7] | -1.8 [-2.6, -1.0] | 0.000 | 1.00 | 92 |

## weak-common (pi 0.5, p1 0.35)

| arm | saving [CI] | diff vs full [CI] | false rb | detection | labels |
|---|---|---|---|---|---|
| VE5b | 35.6 [32.1, 39.1] | +0.0 [+0.0, +0.0] | 0.000 | 0.94 | 79 |
| VE5b-no_floor | 0.0 [0.0, 0.0] | -35.6 [-39.1, -32.1] | 0.000 | 0.00 | 0 |
| VE5b-no_sr | -1.6 [-2.1, -1.1] | -37.2 [-40.7, -33.7] | 0.000 | 0.05 | 25 |
| VE5b-no_ramp_full | 36.6 [32.1, 41.5] | +1.1 [-1.1, +3.3] | 0.000 | 0.92 | 154 |
| VE5b-fixed_bet | 41.3 [37.5, 45.1] | +5.7 [+4.2, +7.3] | 0.000 | 0.98 | 66 |
| VE5b-no_discount | 37.3 [33.5, 40.9] | +1.8 [+0.0, +3.5] | 0.000 | 0.95 | 74 |
| VE5b-prior_strong | 27.7 [24.5, 30.8] | -7.9 [-9.7, -6.1] | 0.000 | 0.86 | 91 |
| VE5b-reserve_0 | 35.2 [31.6, 38.9] | -0.4 [-2.1, +1.4] | 0.000 | 0.92 | 78 |
| VE5b-reserve_100 | 34.1 [30.7, 37.5] | -1.4 [-3.0, +0.1] | 0.000 | 0.92 | 80 |
| VE5b-hmin_0 | 34.9 [31.4, 38.5] | -0.6 [-2.1, +0.9] | 0.000 | 0.94 | 79 |
| VE5b-hmin_400 | 34.2 [30.7, 37.6] | -1.3 [-3.1, +0.4] | 0.000 | 0.91 | 75 |
| VE5b-floor_0.02 | 26.9 [24.0, 29.8] | -8.7 [-10.8, -6.6] | 0.000 | 0.91 | 58 |
| VE5b-floor_0.10 | 37.3 [33.2, 41.3] | +1.7 [+0.0, +3.5] | 0.000 | 0.93 | 99 |

## weak-rare (pi 0.1, p1 0.35)

| arm | saving [CI] | diff vs full [CI] | false rb | detection | labels |
|---|---|---|---|---|---|
| VE5b | 2.0 [0.3, 4.0] | +0.0 [+0.0, +0.0] | 0.000 | 0.92 | 61 |
| VE5b-no_floor | 0.0 [0.0, 0.0] | -2.0 [-4.0, -0.3] | 0.000 | 0.00 | 0 |
| VE5b-no_sr | -2.2 [-2.4, -2.0] | -4.2 [-6.2, -2.5] | 0.000 | 0.09 | 25 |
| VE5b-no_ramp_full | -8.7 [-11.1, -6.0] | -10.7 [-11.8, -9.6] | 0.000 | 0.95 | 190 |
| VE5b-fixed_bet | 3.3 [1.3, 5.5] | +1.3 [+0.6, +2.1] | 0.000 | 0.97 | 60 |
| VE5b-no_discount | 2.6 [0.8, 4.6] | +0.6 [-0.2, +1.5] | 0.000 | 0.97 | 60 |
| VE5b-prior_strong | 0.1 [-1.4, 1.8] | -1.9 [-2.8, -1.0] | 0.000 | 0.83 | 65 |
| VE5b-reserve_0 | 1.6 [-0.1, 3.5] | -0.4 [-1.3, +0.5] | 0.000 | 0.93 | 63 |
| VE5b-reserve_100 | 2.7 [0.9, 4.8] | +0.7 [-0.0, +1.6] | 0.000 | 0.99 | 61 |
| VE5b-hmin_0 | 2.0 [0.2, 4.0] | +0.0 [-0.7, +0.7] | 0.000 | 0.96 | 65 |
| VE5b-hmin_400 | 2.9 [1.1, 4.9] | +0.9 [+0.1, +1.7] | 0.000 | 0.96 | 57 |
| VE5b-floor_0.02 | 3.3 [1.8, 5.0] | +1.2 [+0.1, +2.2] | 0.000 | 0.88 | 30 |
| VE5b-floor_0.10 | -0.8 [-2.9, 1.3] | -2.8 [-3.6, -2.0] | 0.000 | 0.95 | 100 |

Reading. Two components carry the saving in every cell: the label floor (without it no labels are bought and the saving is 0, since the monitor has nothing to detect with) and the Shiryaev-Roberts ramp trigger (removing it cuts the saving by 71 percent in strong-common and detection to 0.05 in weak-common). The remaining components change the saving by a few units in either direction: the ramp's full-rate level (30) trades labels for speed (removing it gives +12.5 in strong-common and -9.3 and -10.7 in the rare cells), a floor of 0.02 or 0.10 helps in some worlds and hurts in others (-22.4 / +6.8 in strong-common), a fixed bet beats the adaptive bet in weak-common (+5.7), and a strong prior costs in three of four worlds. Reserve and minimum horizon are within noise. No component is uniformly better in all four worlds, and no VE5b constant was changed; the false-rollback rate is 0.000 for every arm in every cell. VE5b's constants were set once on development worlds; this table shows what each buys, not that each is optimal.
