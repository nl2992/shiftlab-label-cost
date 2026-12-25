# T68 preregistration: onset law estimated from a pilot, corrected delay offset (bounds only; no monitor reruns), written before the run

Uses the stored T67 VE5b savings and intervals (T67_cells.json; nothing is re-simulated for VE5b). Only bounds are recomputed.
1. Corrected offset: M(R) interpolates the suffix sum of excess loss at the fractional index D*rho (the first allowed rollback step) instead of flooring it. Reported: pooled and per-process areas, exceedances (intervals and point estimates), cells with bound <= 0 and payers among them, bands as in T67, number of cells where the timing-aware bound exceeds V*.
2. Pilot onset law: for each cell and process, M(R) is estimated from n_pilot = 10, 30 and 100 fresh reversal-path draws (seeds disjoint from T67), 20 repetitions each; reported: mean pooled area, 5th percentile of the pooled area over repetitions, mean number of intervals above the bound, mean number of payers among cells with bound <= 0, with the true-law (n=1500) value alongside, and the pooled area under the uniform-onset law for the four processes late, temporary, bursty, geometric.
3. Spend term: cells excluded (bound <= 0) by the valid bound without the spend bracket (pi * mean top-quantile of M - c_s, maximised over P) against the full bound; payers among each.
4. Replication of the V*>20 cut: from T67 immediate-onset savings, VE5b pays / is harmful among the 49 configurations with V* > 20 under the T48 value of V* (fixed before T67).
Nothing is tuned.
