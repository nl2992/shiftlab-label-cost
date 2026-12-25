# T67 results: the timing-aware bound (Proposition 9) on fresh seeds

Preregistration: T67_PREREGISTRATION.md. 128 cells, 300 worlds per cell and process, VE5b.

| process | AUC V_new | AUC V_old | AUC first term (timing-aware) | intervals above V_new | above V_old | VE5b pays | cells V_new<=0 | paying among them |
|---|---|---|---|---|---|---|---|---|
| immediate | 0.947 | 0.947 | 0.941 | 0 | 0 | 61 | 9 | 0 |
| geometric | 0.935 | 0.932 | 0.931 | 0 | 0 | 50 | 9 | 0 |
| uniform | 0.945 | 0.949 | 0.941 | 0 | 0 | 48 | 9 | 0 |
| late | 0.934 | 0.930 | 0.932 | 0 | 0 | 10 | 33 | 0 |
| gradual | 0.915 | 0.915 | 0.911 | 0 | 0 | 38 | 13 | 0 |
| temporary | nan | nan | nan | 0 | 0 | 0 | 34 | 0 |
| multiple | nan | nan | nan | 0 | 0 | 0 | 42 | 0 |
| markov | 0.983 | 0.886 | 0.981 | 0 | 0 | 54 | 5 | 0 |
| bursty | 0.971 | 0.949 | 0.971 | 0 | 0 | 10 | 41 | 0 |

Pooled over processes: AUC V_new 0.953, V_old 0.856, timing-aware first term 0.953.

| band | V_new: cells / pays / harmful | V_old: cells / pays / harmful |
|---|---|---|
| <=0 | 195 / 0 / 195 | 77 / 0 / 77 |
| (0,5] | 506 / 12 / 445 | 358 / 9 / 320 |
| (5,20] | 204 / 62 / 107 | 221 / 31 / 156 |
| (20,80] | 151 / 105 / 23 | 237 / 76 / 129 |
| >80 | 96 / 92 / 4 | 259 / 155 / 92 |

Misestimated onset law (bound computed with the uniform-onset law instead of the true one): AUC true law vs uniform law

- late: 0.934 vs 0.929
- temporary: nan vs nan
- bursty: 0.971 vs 0.952
- geometric: 0.935 vs 0.929

Blind-rollback comparator (immediate onset, stored T48 cells with V*>20, n = 49): blind rollback pays in 22, VE5b point saving exceeds it in 38.
