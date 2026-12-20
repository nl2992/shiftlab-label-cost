# Submission audit (P2-47): anonymisation, reproducibility, tests

## Anonymisation scan (counts only; personal strings are not quoted)
- Files containing an absolute user-home path: scripts 2 (before scrub; 0 after, see below), tests 0, configs 0, docs 6.
- Files containing the author's username or given name: 8 across scripts, tests, docs and configs (docs and logs only after the scrub; no source-code identifiers).
- Institution string in scripts/tests/docs/configs: 0 files.
- Remaining occurrences are in documentation that quotes shell commands or paths (LOOP_8OF10.md, PAPER_DRAFT_IJCAI.md, confirmation/D_DOWNLOAD_MANIFEST.json) and in three historical run logs (reversal/runs/*.log). Historical result and log files are NOT edited (they are evidence); for the anonymous submission the repository should be exported without docs/promising_directions/LOOP_8OF10.md, the run logs and the manifest, or those lines scrubbed on the exported copy only.
- Scrub applied now: the two data-build scripts (confirmation/d2_gas_build.py, d2_tlc_build.py) read the raw-data root from the environment variable CONFIRM_RAW_ROOT with a repository-relative default; no absolute home path remains in scripts or tests.
- Git history: commit author metadata contains the author's name and email; an anonymous artifact must be exported with `git archive` or a fresh single-commit history, not by publishing this branch.

## Reproducibility
- scripts/promising_directions/reproduce_all.sh lists every stage in order (documentation script, relative paths, PY overridable). Run files for all stages are in docs/promising_directions/sota/runs/ (large files archived as .gz, plain copies git-ignored).
- Raw downloaded data (Gas Sensor, NYC TLC) is outside the repository with sha256 values in confirmation/D_DOWNLOAD_MANIFEST.json; Insects and Wild-Time were not obtained (blocked on per-file authorisation).
- SHA-pinned file scripts/promising_directions/b1_certified_switching.py unchanged. Historical benchmark outputs unchanged.
- Seeds: dev 100000-100099, validation 101000+, finals 105000+ (N8), 112000+ (P2-40), 113000+ (P2-47); real seeds 5000+, 6000+, 7000+, 8000+ (P2-45). Each block was used once for its stated purpose (disclosed exceptions: a 14-row command-format probe on seeds 112000-112001, output deleted unread).

## Tests
- Focused files (test_reversal_adaptive, test_oracle_monitors, test_ve5, test_monitoring_baselines): 22 passed.
- Full suite (tests/): 336 passed, 32 skipped, 0 failed (2026-12-20, after the final block).
