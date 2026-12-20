"""D2: build NYC TLC frozen-model loss stream per confirmation/D2_TLC_PROTOCOL.md."""
import hashlib, json
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

ROOT = Path(__file__).resolve().parents[3]
import os as _os
_RAW_ROOT = Path(_os.environ.get("CONFIRM_RAW_ROOT", str(Path(__file__).resolve().parents[3].parent.parent / "data_confirmation_raw")))  # raw data stays outside the repository
RAW = _RAW_ROOT / "nyc_tlc_yellow"
OUT = ROOT / "docs/promising_directions/results/d2"
T, DELAY = 2000, 24
FEATS = ["hour", "wday", "trip_distance", "fare_amount", "passenger_count", "RatecodeID", "VendorID", "PULocationID", "DOLocationID", "dur_min"]
COLS = ["tpep_pickup_datetime", "tpep_dropoff_datetime", "payment_type", "trip_distance", "fare_amount", "tip_amount", "passenger_count", "RatecodeID", "VendorID", "PULocationID", "DOLocationID"]


def load(month):
    df = pd.read_parquet(RAW / f"yellow_tripdata_{month}.parquet", columns=COLS)
    t0 = pd.Timestamp(month + "-01"); t1 = t0 + pd.offsets.MonthBegin(1)
    df = df[(df.payment_type == 1) & (df.tpep_pickup_datetime >= t0) & (df.tpep_pickup_datetime < t1) & (df.tpep_dropoff_datetime < t1) & (df.trip_distance > 0) & (df.fare_amount > 0)].copy()
    df = df.sort_values("tpep_pickup_datetime").reset_index(drop=True)
    df["hour"] = df.tpep_pickup_datetime.dt.hour; df["wday"] = df.tpep_pickup_datetime.dt.weekday
    df["dur_min"] = (df.tpep_dropoff_datetime - df.tpep_pickup_datetime).dt.total_seconds() / 60
    df["y"] = (df.tip_amount >= 0.2 * df.fare_amount).astype(int)
    df[FEATS] = df[FEATS].fillna(-1)
    return df


def sample(df, n, seed=0):
    return df.iloc[np.random.default_rng(seed).choice(len(df), n, replace=False)]


a, b = load("2019-01"), load("2019-07")
tr0 = sample(a, 50000); tr1 = pd.concat([sample(a, 25000), sample(b, 25000)])
f0 = make_pipeline(StandardScaler(), LogisticRegression(C=1.0, max_iter=1000, random_state=0)).fit(tr0[FEATS], tr0.y)  # Amendment 1
f1 = HistGradientBoostingClassifier(max_iter=100, random_state=0).fit(tr1[FEATS], tr1.y)
L0, L1, starts, info = [], [], [], {}
for m in ("2020-01", "2020-07", "2021-01", "2021-07"):
    d = load(m); s = len(d) // T
    for off in (0, s // 2):
        idx = off + s * np.arange(T)
        x = d.iloc[idx]
        L0.append((f0.predict(x[FEATS]) != x.y).to_numpy().astype(np.int8)); L1.append((f1.predict(x[FEATS]) != x.y).to_numpy().astype(np.int8))
        starts.append(int(idx[0])); info.setdefault(m, {"valid_rows": len(d), "stride": s, "pos_rate": float(d.y.mean())})
l0, l1 = np.stack(L0), np.stack(L1)
OUT.mkdir(parents=True, exist_ok=True)
path = OUT / "nyc_tlc.npz"; np.savez(path, starts=np.array(starts), l0=l0, l1=l1)
p = ROOT / "docs/promising_directions/confirmation/D2_STREAMS.json"
rec = json.loads(p.read_text())
rec["nyc_tlc"] = {"delay": DELAY, "sha256": hashlib.sha256(path.read_bytes()).hexdigest(), "protocol": "confirmation/D2_TLC_PROTOCOL.md (+Amendment 1)", "months": info,
                  "mean_err_f0": float(l0.mean()), "mean_err_f1": float(l1.mean()), "per_episode_err_f0": l0.mean(1).round(4).tolist(), "per_episode_err_f1": l1.mean(1).round(4).tolist(),
                  "disagreement_rate": float((l0 != l1).mean())}
p.write_text(json.dumps(rec, indent=1) + "\n")
print(json.dumps(rec["nyc_tlc"], indent=1))
