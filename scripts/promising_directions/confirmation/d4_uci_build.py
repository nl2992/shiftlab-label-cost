"""D4: build frozen-model loss streams for Beijing stations and Appliances per confirmation/D4_UCI_PROTOCOL.md."""
import hashlib, json, os
from pathlib import Path
import numpy as np, pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

ROOT = Path(__file__).resolve().parents[3]
RAW = Path(os.environ.get("CONFIRM_RAW_ROOT", str(ROOT.parent.parent / "data_confirmation_raw")))
OUT = ROOT / "docs/promising_directions/results/d2"; T, DELAY, START, MAXEP = 2000, 24, 3000, 20
streams = {}
for f in sorted((RAW / "beijing_uci501/x/PRSA_Data_20130301-20170228").glob("PRSA_Data_*.csv")):
    df = pd.read_csv(f).dropna(subset=["PM2.5"]).reset_index(drop=True)
    y = (df["PM2.5"] > 75).astype(int).to_numpy()
    X = pd.concat([df[["PM10", "SO2", "NO2", "CO", "O3", "TEMP", "PRES", "DEWP", "RAIN", "WSPM", "month", "hour"]], pd.get_dummies(df["wd"], dtype=float)], axis=1)
    streams["beijing_" + f.stem.split("_")[2]] = (X.fillna(0).to_numpy(dtype=float), y)
df = pd.read_csv(RAW / "appliances_uci374/x/energydata_complete.csv")
y = (df["Appliances"] > df["Appliances"].iloc[:3000].median()).astype(int).to_numpy()
streams["appliances"] = (df.drop(columns=["date", "Appliances"]).to_numpy(dtype=float), y)
rec = {}
for name, (X, y) in streams.items():
    n = len(y); K = min(MAXEP, (n - START) // T)
    starts = [START + (int(i * (n - START - T) / max(K - 1, 1)) // T) * T for i in range(K)] if K > 1 else [START]
    starts = sorted(set(starts))
    fit = lambda a, b: make_pipeline(StandardScaler(), LogisticRegression(C=1.0, max_iter=2000, random_state=0)).fit(X[a:b], y[a:b])
    f0, f1 = fit(0, 1000), fit(1000, 3000)
    e0 = (f0.predict(X) != y).astype(np.int8); e1 = (f1.predict(X) != y).astype(np.int8)
    l0 = np.stack([e0[s:s + T] for s in starts]); l1 = np.stack([e1[s:s + T] for s in starts])
    path = OUT / f"uci_{name}.npz"; np.savez(path, starts=np.array(starts), l0=l0, l1=l1)
    elig = [i for i in range(len(starts)) if l1[i, :1000].sum() < l0[i, :1000].sum()]
    dis = float((l0[elig] != l1[elig]).mean()) if elig else 0.0
    rec[f"uci_{name}"] = {"delay": DELAY, "rows": int(n), "episodes": len(starts), "starts": starts, "eligible_episodes": elig, "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
                          "mean_err_f0": float(l0.mean()), "mean_err_f1": float(l1.mean()), "disagreement_rate_eligible": dis, "valid": bool(dis >= 0.02 and len(elig) > 0)}
    print(name, n, len(starts), "eligible", len(elig), "err %.3f/%.3f" % (l0.mean(), l1.mean()), "disagree %.3f" % dis, "valid", rec[f"uci_{name}"]["valid"], flush=True)
(ROOT / "docs/promising_directions/confirmation/D4_UCI_STREAMS.json").write_text(json.dumps(rec, indent=1) + "\n")
