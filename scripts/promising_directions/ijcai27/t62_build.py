"""T62: build frozen-model loss streams for four new families per docs/promising_directions/ijcai27/T62_PROTOCOL.md (D4 recipe)."""
import gzip, hashlib, io, json, os
from pathlib import Path
import numpy as np, pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

ROOT = Path(__file__).resolve().parents[3]
RAW = Path(os.environ.get("CONFIRM_RAW_ROOT", str(ROOT.parent.parent / "data_confirmation_raw")))
OUT = ROOT / "docs/promising_directions/results/d2"; T, DELAY, START, MAXEP = 2000, 24, 3000, 20


def household():
    df = pd.read_csv(RAW / "v2_household_uci235/x/household_power_consumption.txt", sep=";", na_values="?", low_memory=False).dropna().reset_index(drop=True)
    ts = pd.to_datetime(df["Date"] + " " + df["Time"], format="%d/%m/%Y %H:%M:%S")
    p = df["Global_active_power"].astype(float); y = (p > p.iloc[:1000].median()).astype(int).to_numpy()
    X = pd.concat([df[["Global_reactive_power", "Voltage", "Sub_metering_1", "Sub_metering_2", "Sub_metering_3"]].astype(float), ts.dt.hour.rename("hour"), ts.dt.weekday.rename("wd")], axis=1)
    return X.to_numpy(dtype=float), y


def occupancy():
    fr = []
    for f in ("datatest.txt", "datatraining.txt", "datatest2.txt"):
        d = pd.read_csv(RAW / "v2_occupancy_uci357/x" / f); d.columns = ["idx"] + list(d.columns[1:]) if d.columns[0] != "date" else d.columns
        if "idx" in d.columns: d = d.drop(columns=["idx"]) if "date" in d.columns else d
        fr.append(d)
    df = pd.concat(fr, ignore_index=True); df["ts"] = pd.to_datetime(df["date"]); df = df.sort_values("ts", kind="stable").reset_index(drop=True)
    return df[["Temperature", "Humidity", "Light", "CO2", "HumidityRatio"]].to_numpy(dtype=float), df["Occupancy"].astype(int).to_numpy()


streams = {"household_uci235": household(), "occupancy_uci357": occupancy()}
rec = {}
for name, (X, y) in streams.items():
    n = len(y); K = min(MAXEP, (n - START) // T)
    starts = [START + (int(i * (n - START - T) / max(K - 1, 1)) // T) * T for i in range(K)] if K > 1 else [START]
    starts = sorted(set(starts))
    fit = lambda a, b: make_pipeline(StandardScaler(), LogisticRegression(C=1.0, max_iter=2000, random_state=0)).fit(X[a:b], y[a:b])
    f0, f1 = fit(0, 1000), fit(1000, 3000)
    e0 = (f0.predict(X) != y).astype(np.int8); e1 = (f1.predict(X) != y).astype(np.int8)
    l0 = np.stack([e0[s:s + T] for s in starts]); l1 = np.stack([e1[s:s + T] for s in starts])
    path = OUT / f"t62_{name}.npz"; np.savez(path, starts=np.array(starts), l0=l0, l1=l1)
    elig = [i for i in range(len(starts)) if l1[i, :1000].sum() < l0[i, :1000].sum()]
    dis = float((l0[elig] != l1[elig]).mean()) if elig else 0.0
    rec[f"t62_{name}"] = {"delay": DELAY, "rows": int(n), "episodes": len(starts), "starts": starts, "eligible_episodes": elig, "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
                          "mean_err_f0": float(l0.mean()), "mean_err_f1": float(l1.mean()), "pos_rate": float(y.mean()), "disagreement_rate_eligible": dis, "valid": bool(dis >= 0.02 and len(elig) > 0)}
    print(name, n, len(starts), "eligible", len(elig), "err %.3f/%.3f" % (l0.mean(), l1.mean()), "disagree %.3f" % dis, "valid", rec[f"t62_{name}"]["valid"], flush=True)
(ROOT / "docs/promising_directions/ijcai27/T62_STREAMS.json").write_text(json.dumps(rec, indent=1) + "\n")
