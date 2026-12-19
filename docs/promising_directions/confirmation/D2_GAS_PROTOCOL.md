# D2 protocol: Gas Sensor Array Drift (UCI 270) frozen-model loss stream (written BEFORE any loss is computed)

Data: raw/gas_sensor_uci270/data.csv outside the repo (sha256 in D_DOWNLOAD_MANIFEST.json; CC BY 4.0). Order = file row order (documented as the ten chronological batches; this protocol uses row indices only, so it does not depend on remembered batch sizes).
Task: 6-class gas identification (gas id = integer before ';' in `class`). Loss = 0/1 misclassification.
Frozen models (same learner, different training windows, no refitting after training):
- incumbent f0: StandardScaler + multinomial LogisticRegression(C=1.0, max_iter=2000, random_state=0) trained on rows [0, 1000).
- challenger f1: the same learner trained on rows [0, 4000).
Evaluation stream: rows [4000, 13910) = 9910 events, never used for training. Episodes: non-overlapping windows of T = 2000 starting at 4000, 6000, 8000, 10000 (4 episodes; the final 1910 rows are unused). Delay = 24 (as the other non-seasonal streams; fixed here, not tuned). Per-episode arrays l0, l1 (int8, 0/1), starts, as in the existing loss files.
Not done on purpose: no headroom screening and no choice of training windows after looking at losses; these are the only hyperparameters and they were fixed here. If the challenger is not better than the incumbent on the stream, that is the result.
Outputs: results/d2/gas_sensor.npz (hashed in confirmation/D2_STREAMS.json), the builder script scripts/promising_directions/confirmation/d2_gas_build.py.
Analysis (registered): run the N3/N8 arms (VE3 frozen, fr80_q05, P7s native, P7s stop, DISCERN-literal, P3b ungated) with the C6 settings (B = 200, c_q = 0.05, c_s = 5, alpha = 0.05, 100 paired seeds); report per-episode and per-family numbers with the family as the unit; with 4 episodes from one family the intervals are descriptive.
