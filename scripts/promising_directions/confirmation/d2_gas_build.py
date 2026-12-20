"""D2: build the Gas Sensor frozen-model loss stream per confirmation/D2_GAS_PROTOCOL.md."""
import hashlib, json, sys
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

ROOT = Path(__file__).resolve().parents[3]
import os as _os
_RAW_ROOT = Path(_os.environ.get("CONFIRM_RAW_ROOT", str(Path(__file__).resolve().parents[3].parent.parent / "data_confirmation_raw")))  # raw data stays outside the repository
RAW = _RAW_ROOT / "gas_sensor_uci270/data.csv"
OUT = ROOT / "docs/promising_directions/results/d2"
T, DELAY, STARTS = 2000, 24, (4000, 6000, 8000, 10000)

# file rows look like "gas;conc,1:v1,2:v2,..." (libsvm-style "index:value" cells); parse explicitly
df = pd.read_csv(RAW, dtype=str, header=None, skiprows=1)
df = df.dropna(axis=1, how="all")  # rows end with a trailing comma
y = df[0].str.split(";").str[0].astype(int).to_numpy()
X = np.stack([df[c].str.split(":").str[1].astype(float).to_numpy() for c in df.columns if c != 0], axis=1)
assert X.shape == (13910, 128) and set(np.unique(y)) == {1, 2, 3, 4, 5, 6}
def fit(n):
    return make_pipeline(StandardScaler(), LogisticRegression(C=1.0, max_iter=2000, random_state=0)).fit(X[:n], y[:n])
f0, f1 = fit(1000), fit(4000)
e0 = (f0.predict(X) != y).astype(np.int8); e1 = (f1.predict(X) != y).astype(np.int8)
l0 = np.stack([e0[s:s + T] for s in STARTS]); l1 = np.stack([e1[s:s + T] for s in STARTS])
OUT.mkdir(parents=True, exist_ok=True)
path = OUT / "gas_sensor.npz"
np.savez(path, starts=np.array(STARTS), l0=l0, l1=l1)
rec = {"gas_sensor": {"delay": DELAY, "sha256": hashlib.sha256(path.read_bytes()).hexdigest(), "protocol": "confirmation/D2_GAS_PROTOCOL.md",
                      "mean_err_f0": float(l0.mean()), "mean_err_f1": float(l1.mean()), "per_episode_err_f0": l0.mean(1).tolist(), "per_episode_err_f1": l1.mean(1).tolist(),
                      "disagreement_rate": float((l0 != l1).mean())}}
(ROOT / "docs/promising_directions/confirmation/D2_STREAMS.json").write_text(json.dumps(rec, indent=1) + "\n")
print(json.dumps(rec, indent=1))
