# Claim-to-evidence register (loop item 0.4)

Re-derived 2026-12-14 from the frozen raw files (see `FREEZE_8OF10.json`), not from the paper's macros.
Aggregation used by the paper: each stream's value is the mean over its episodes of the per-episode mean over 100 paired query seeds;
streams are weighted equally. Sources: `results/b3_plus/all_streams/results.json`, `results/b3_plus/round5/results.json`.

| Claim | Paper macro | Re-derived | Status |
|---|---|---|---|
| Streams / episodes | 20 / 307 | 20 / 307 | match |
| Matching deployment summaries | 275 / 307 episodes; 10 streams fully matching | 275; 10 | match |
| Mean label saving, P7s vs P3b | 37% | 37.0% | match |
| Median label saving | 30% | 29.9% | match |
| Max label saving | 75% | 74.7% | match |
| Mean / median net-cost reduction vs P3b | 1.43% / 0.95% | 1.428% / 0.953% | match |
| Streams with lower net cost | 19 of 20 | 19; 0 equal; 1 dearer | match |
| Worst dearer stream | 0.22 | elec_MT_041, +0.215 cost units (+0.094%) | match, but the unit is absolute cost units, not percent: check the paper's wording |
| P6 cheaper than P7s | 5 streams | air_Tiantan, air_Shunyi, elec_MT_011, elec_MT_043, elec_MT_027 | match |
| Certificate premium, ungated (P3b minus stop-at-verdict) | 4.50 | 4.50 | match |
| Premium under the gate | 1.05 | 1.05 | match |
| Premium removed by the gate | mean 74%, median 78% | 74% / 78% | match |
| Buying no labels while settled is cheaper than P7s | all 20 | 20 of 20 | match |
| Stop-at-verdict net-cost reduction vs P3b | 1.83% mean, 1.19% median, 49% fewer labels | 1.83 / 1.19 / 49 | match |
| Settled-only variant | 1.42% mean | 1.42% | match |

## Findings for the loop

1. No headline number is wrong. Every figure checked reproduces from the raw records.
2. The 37% saving is a mean over streams with equal weight. Pooling the 307 episodes equally gives **31.4%**. The paper discloses the
   stream weighting, but any text that says "37% of labels" without that qualifier should carry it, and the paper must not read the 307 episodes as
   independent (F5).
3. The plan's "buying no labels while settled is cheaper on all 20 datasets" is correct and is the most important qualification: the
   gated policy is dominated on net cost by stopping at the verdict in every stream, in the unreversed real streams. This is exactly why
   workstream B (reversal economics) decides whether the paper has a positive economic claim.
4. The 0.22 "dearer" figure is in cost units; the percentage is 0.094%. Check wording in the paper (F5).
5. Not yet verified here: the 19/20 count of "NBeatNever"/"NIncBeatNever", the low-power count (2), and the CI columns, which need the bootstrap script.
   Left as open sub-items for F5.
