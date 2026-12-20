# Provenance audit (loop item 0.5)

Audit date 2026-12-14. Branch `research/label-cost-8of10` at `0d2a4ab` plus the claim register.

## Findings

1. **All 17 runs in `results/b3_plus/provenance.json` record `git_dirty: true`.** They span four `git_head` values
   (`0c09daed`, `82702e17`, `11b5e7ba`, `99033cb9`). **None of those commits exist in this repository**: its history starts with an
   import commit (`3930a78`), so the heads cannot be checked out or diffed.
2. **All 17 runs carry the `/<local-path>` placeholder** in `losses_files_sha256` and `b1_record.path`, so the loss-file hashes are not
   machine-checkable from `provenance.json` alone. The per-stream hashes are in `all_streams/manifest.json`, and the frozen loss files are
   hashed in `FREEZE_8OF10.json`.
3. **The recorded `b3_plus_policy_sha256` values (5 distinct) do not match the current `b3_plus_policy.py`** (`ce2933d6...`). The policy file
   changed after those runs (round 5, commit `8aefb17`). The other seven per-directory provenance files (a1b to b3) have no git head recorded
   at all.
4. **Package versions** recorded: numpy 2.5.4, scipy 1.18.1, pandas 3.0.6, scikit-learn 1.9.1. Current `.venv`: numpy 2.5.5, scipy 1.18.1,
   pandas 3.1.2, scikit-learn 1.10.0 (Python 3.12.2).

## Reproduction check (the evidence that matters)

`scripts/promising_directions/repro_all_streams_check.py` re-runs `b3_plus_all_streams.run_stream` with the **current code and the frozen
loss files** and compares the full episode records (P0, P3b, P6, P7s summaries and `same_deployment`) with `all_streams/results.json`.

Result: **all 20 streams (307 episodes) are bit-identical** under the current code and the newer package versions. Full run takes about 7 minutes serially.

## Interpretation

The numerical results are reproducible from current code. The provenance defects are in the record, not in the numbers. That makes the F2 clean
rerun cheap and the right fix: rerun from a clean commit on this branch, store the commit, per-file hashes without placeholders, config hashes,
seed blocks and package versions in a new manifest, and keep this check as the regression test. The old `provenance.json` should be kept
unmodified and described as historical in the paper's reproducibility statement rather than quoted as the final provenance.

Not checked here: `all_streams` is the only experiment re-run. Round-5 (`round5/results.json`), the sensitivity/ablation tables and the figure data have not
been re-run. They go on the F2 list.
