# V2 claim-by-claim evidence map (item 7.5, new results only)

Every claim in paper/supplement.tex and the two updated body sentences, with its evidence file and script. All scripts run with `.venv/bin/python scripts/promising_directions/ijcai27/<script>`; raw downloads for T51 are outside the repository with hashes in T51_PROTOCOL.md; derived streams are in docs/promising_directions/results/d2/t51_*.npz (hashes in T51_STREAMS.json).

| claim | evidence | script |
|---|---|---|
| FIFO release keeps level alpha; non-FIFO label-dependent release gives 0.109 | T55_RESULTS.md, V2_THEORY_NOTES.md (proof) | t55_variable_delay.py |
| Smaller nominal alpha under violated conditional null (0.287 to 0.047) | T56_RESULTS.md | t56_dependence.py |
| Class-wise budget B* and power table | T54_RESULTS.md, T54_cells.json | t54_classwise.py |
| VE5b labels about 6 times the Wald bound | T52_RESULTS.md | t52_efficiency.py |
| Closed forms and elasticities of Proposition 5 | T53_RESULTS.md | t53_boundary.py |
| 128-cell benchmark counts, ten processes, price of validity | T48_RESULTS.md, T49_RESULTS.md, T49B_RESULTS.md | t48_benchmark.py, t49_processes.py, t49b_swing.py |
| Ablations | T57_RESULTS.md | t57_ablation.py |
| Structure of the optimal policy | T58_RESULTS.md | t58_structure.py |
| Four new families, 15-family break-even | T51_PROTOCOL.md, T51_RESULTS.md | t51_build.py, t51_run.py, t51_analysis.py |
| Temporal hold-out | T59_RESULTS.md | t59_holdout.py |
| Influence analysis and kinds of underperformance | T50_RESULTS.md | t50_influence.py |

Known gaps (not closed): the body text's earlier numbers (T07, T11, T14, T18, T23, T26 to T47) were audited in earlier rounds and are not re-derived here; the exact delayed DP exists only on tiny instances; the three T14 families have no matched Stop runs; items 7.1 and 7.3 (body reorganisation and rewrite) are not done because the body has no spare page and the owner declined a restructure around a single claim; user-only items (AI-policy statement, reference verification for 2026 entries, second proof review including Proposition 6) remain.
