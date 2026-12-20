# F2: clean-commit reruns (2026-12-15), what was reproduced and what was not

All reruns started from a clean working tree on `research/label-cost-8of10`. Manifest for the main experiment: `RUN_MANIFEST_F2.json` (commit `26dcaac8`, repo-relative SHA-256 for the 20 loss files and the code files, seed block, package versions).

| Artefact | Rerun | Result |
|---|---|---|
| `results/b3_plus/all_streams/results.json` (20 streams, 307 episodes, P0/P3b/P6/P7s) | `f2_clean_rerun.py` | **identical on all 20 streams**; manifest written |
| `results/b3_plus/round5/results.json` (settled/hopeless/stop/matched-budget/pmin variants) | `b3_plus_round5.py --workers 7`, overwriting the committed file | **no git diff after the run**, i.e. reproduced byte for byte |
| `results/b3_plus/ablation/{spam,rialto}__S0__h2000.jsonl` (P3b, P4ref, P7a, P7b, P7s; 17 episodes) | `b3_plus_experiments.py --data-root all_streams/losses --streams spam,rialto --variants P3b,P4ref,P7a,P7b,P7s --config S0` into a scratch directory | **all 85 variant summaries identical**; only the `variant_set_hash` field differs (variant order in my command line), which is metadata |
| Paper tables and macros (`make_all_streams.py`) | regenerated | **no change to any table or macro** (the figure PDFs and PNGs differ at the byte level, which is rendering metadata; not committed) |

## Not reproduced in this pass (stated, not hidden)
- Sensitivity configurations S1 to S4 (`*__S1..S4__h2000.jsonl`) and the `figure_data/*.csv` files: S1 to S4 use alternative pairs and delay multipliers that need the original `alt/` data directory, which is not in this repository; they remain unverified at the raw-data level.
- The `decisive/` and `screening/` records predate the 20-stream scope and were not rerun.
- Old provenance files (`provenance.json`) still carry `git_dirty: true` and placeholder paths; they are historical and are superseded for the reproduced artefacts by this manifest.
