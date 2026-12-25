# T68 results: corrected offset, pilot onset law, spend-term value

Preregistration: T68_PREREGISTRATION.md. Bounds only; savings from T67_cells.json.

1. Corrected offset (true law, 1500 draws): pooled area 0.953; intervals above the bound 0; point savings above 9 (above V*: 7); bound <= 0 in 199 cells with 0 payers; cells where the bound exceeds V*: 0.
   per process area: immediate 0.947, geometric 0.931, uniform 0.946, late 0.934, gradual 0.917, temporary nan, multiple nan, markov 0.981, bursty 0.971
   late+temporary+bursty+geometric pooled: true law 0.949, uniform law 0.852, V* 0.852; intervals above the uniform-law bound 1

2. Pilot-estimated onset law (20 repetitions):

| pilot draws | mean pooled area | 5th percentile | mean intervals above | mean payers with bound <= 0 | mean cells excluded |
|---|---|---|---|---|---|
| 10 | 0.859 | 0.834 | 58.8 | 55.2 | 662 |
| 30 | 0.924 | 0.912 | 19.2 | 18.4 | 495 |
| 100 | 0.949 | 0.944 | 3.1 | 3.0 | 331 |

3. Spend term: valid bound without the spend bracket excludes 135 cells (0 payers); the full bound excludes 199 (0 payers).
4. Replication (immediate onset, T67 worlds, the 49 configurations with V*>20 in T48): VE5b pays in 44, harmful in 0.

5. Bands with the corrected offset (cells / pays / harmful), pooled over nine processes:

| band | timing-aware | V* |
|---|---|---|
| <=0 | 199 / 0 / 199 | 77 / 0 / 77 |
| (0,5] | 504 / 12 / 444 | 358 / 9 / 320 |
| (5,20] | 199 / 61 / 104 | 221 / 31 / 156 |
| (20,80] | 155 / 107 / 23 | 237 / 76 / 129 |
| >80 | 95 / 91 / 4 | 259 / 155 / 92 |
