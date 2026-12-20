# P3-15 long-horizon exhaustion (development seeds 140000-140099, T=10000, onset 5000, adv 0.4, B=200)

Runner `scripts/promising_directions/sota/n54_long_horizon.py`. Late, repeated and recovering reversals at T=2000 are in P3_13_RESULTS.md (VE6 included).

| arm | cost | labels | detection | exhausted before onset |
|---|---|---|---|---|
| O_onset (oracle) | 892.3 | 127.7 | 0.85 | 0.00 |
| VE4 | 1255.6 | 183.6 | 0.33 | 0.00 |
| VE6 | 1277.8 | 174.8 | 0.27 | 0.00 |
| DISCERNmon | 1284.7 | 174.2 | 0.15 | 0.00 |
| VE5b | 1300.9 | 192.0 | 0.00 | 0.67 |

Reading. VE5b exhausts its budget before the reversal in 67% of worlds and detects none. VE6's protected floor reserve (f H labels held back) removes the exhaustion (0.00) and recovers 0.27 detection, which makes it 23.1 cheaper than VE5b here; VE4 is cheaper still (1255.6, detection 0.33). The oracle with known onset is 363 below VE4: at long horizons with B=200 the dominant loss is that the monitor cannot afford to watch 5000 pre-reversal events, a budget limit, which P3-08 and P3-14 predict. VE6 fixes the failure mode of VE5b and does not beat VE4.
