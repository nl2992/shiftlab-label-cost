#!/bin/sh
# Documentation script: the commands that produced each reported result, in order. Run from the repository root.
# Heavy stages take minutes to hours; raw rows are written to docs/promising_directions/sota/runs/ (large files are archived as .gz).
# Raw downloaded data (Gas Sensor, NYC TLC) lives outside the repository; see docs/promising_directions/confirmation/D_DOWNLOAD_MANIFEST.json.
set -e
PY=${PY:-.venv/bin/python}
S=scripts/promising_directions/sota
R=docs/promising_directions/sota/runs
# --- N8 (VE3): validation, freeze and final block are described in sota/N8_*.md; run files runs/n8_*.jsonl
$PY $S/n5_run.py --seeds 105000:105500 --cells center,onset=500,adv=0.4,regime=stable,regime=no_benefit --out $R/n8_final.jsonl
# --- N15 null check (5,000 worlds each): sota/N15_NULL_PREREGISTRATION.md
# --- N6b/N9 real spliced streams (VE3, VE4)
$PY $S/n6b_run.py --out $R/n6b.jsonl
$PY $S/n9_dev_run.py --out $R/n9_confirm.jsonl --parity 1 --seeds 5000:5100
# --- P2-36/37 registry and bounds
$PY $S/p2_36_registry.py
$PY $S/p2_37_bounds.py
# --- P2-38/39 oracle diagnostics
$PY $S/n38_run.py --seeds 100000:100100 --cells center,onset=500,adv=0.4,regime=stable --arms VE3t,O_onset,O_strength --out $R/n38_dev.jsonl
# --- P2-42 regime map (dev and validation)
$PY $S/n42_run.py --seeds 100000:100100 --out $R/n42_dev.jsonl
$PY $S/n42_run.py --seeds 101000:101200 --out $R/n42_val.jsonl
$PY $S/n42_analysis.py $R/n42_dev.jsonl > /dev/null
# --- P2-40 VE5b: dev, validation, final, real
$PY $S/n38_run.py --seeds 100000:100100 --cells center,onset=500,adv=0.4,regime=stable --arms VE5b --out $R/n40b_dev.jsonl
$PY $S/n38_run.py --seeds 101000:101500 --cells center,onset=500,adv=0.4,regime=stable,regime=no_benefit --arms VE5b,VE3t --out $R/n40b_val.jsonl
$PY $S/n38_run.py --seeds 112000:112500 --cells center,onset=500,adv=0.4,regime=stable,regime=no_benefit --arms VE5b --out $R/n40b_final.jsonl
$PY $S/n5_run.py --seeds 112000:112500 --cells center,onset=500,adv=0.4,regime=stable,regime=no_benefit --arms VE3,VE3b,fr80_q05,P7s_native,P3b_ungated,P7s_stop,discern_literal --out $R/n40b_final_ref.jsonl
$PY $S/n40_real_run.py --out $R/n40_real.jsonl --parity 1 --seeds 6000:6100
# --- P2-43 unknown reversal distributions, P2-44 scaling, P2-45 leave-one-family-out
$PY $S/n43_run.py --seeds 100000:100100 --out $R/n43_dev.jsonl
$PY $S/n43_run.py --seeds 101000:101300 --out $R/n43_val.jsonl
$PY $S/n44_run.py --seeds 100000:100100 --out $R/n44_dev.jsonl
$PY $S/n45_run.py --mode sel --out $R/n45_sel.jsonl
$PY $S/n45_select.py
$PY $S/n45_run.py --mode eval --choices docs/promising_directions/sota/P2_45_FOLD_CHOICES.json --out $R/n45_eval.jsonl
# --- P2-47 final fresh block (run once)
$PY $S/n38_run.py --seeds 113000:113500 --cells center,onset=500,adv=0.4,regime=stable,regime=no_benefit --arms VE5b --out $R/n47_final.jsonl
$PY $S/n5_run.py --seeds 113000:113500 --cells center,onset=500,adv=0.4,regime=stable,regime=no_benefit --arms VE3,VE3b,fr80_q05,P7s_native,P3b_ungated,P7s_stop,discern_literal --out $R/n47_final_ref.jsonl
$PY $S/n43_run.py --seeds 113000:113300 --out $R/n47_scen.jsonl
$PY $S/n40_real_run.py --out $R/n47_real.jsonl --parity 1 --seeds 7000:7100
# --- analyses
$PY $S/n47_final_analysis.py > docs/promising_directions/sota/P2_47_final_tables.md
$PY $S/n47_scen_analysis.py > docs/promising_directions/sota/P2_47_scen_tables.md
$PY $S/n47_real_analysis.py $R/n47_real.jsonl > docs/promising_directions/sota/P2_47_real_tables.md
# --- tests
$PY -m pytest -q tests/promising_directions
