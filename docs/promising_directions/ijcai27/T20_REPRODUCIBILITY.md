# T20 reproducibility (2026-12-22)

- Online LLM Picker test (`tests/promising_directions/test_sota_online_llm_picker.py`): 13 passed in the project venv (Python 3.12.2, scipy 1.18.1); no failure reproduces. Under the system interpreter (Python 3.15, no pytest or scipy) the suite cannot start, which is the only failure mode found. Cause: missing dependencies outside the venv, not a code defect. Fix: `requirements-lock.txt` pins the tested versions and the README names the venv.
- Full suite in the venv before this task: 363 passed, 32 skipped (20 min).
- Checksums: all 20 loss caches match `configs/promising_directions/real_datasets.json`; 28 ijcai27 result files hashed in `CHECKSUMS.json` (regenerate with `--write` after an intentional change). Frozen models are represented by these frozen loss caches.
- Regeneration from committed outputs: `t06_report`, `t07_report`, `t10_analysis`, `t13_breakeven` and `paper/make_t18_assets.py` rerun with tables identical to the committed ones (regeneration drops the appended Reading sections, which were restored from git).
- Clean-environment run (2026-12-22, downloads approved): new venv from Python 3.12, `pip install -e ".[dev]"` succeeded (numpy 2.5.5, scipy 1.18.1, scikit-learn 1.10.0 as in the lockfile); full `pytest tests`: 364 passed, 32 skipped in 4m41s, exit 0.
