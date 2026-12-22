"""T14: build frozen-model loss streams for three new natural-drift families per docs/promising_directions/ijcai27/T14_PROTOCOL.md (D4 recipe)."""
import gzip, hashlib, json, os
from pathlib import Path
import numpy as np, pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

ROOT = Path(__file__).resolve().parents[3]
RAW = Path(os.environ.get("CONFIRM_RAW_ROOT", str(ROOT.parent.parent / "data_confirmation_raw")))
OUT = ROOT / "docs/promising_directions/results/d2"; T, DELAY, START, MAXEP = 2000, 24, 3000, 20


def bank():
    df = pd.read_csv(RAW / "t14_bank_uci222/data.csv")
    y = (df["y"] == "yes").astype(int).to_numpy()
    cat = ["job", "marital", "education", "default", "housing", "loan", "contact", "poutcome", "month"]
    num = ["age", "balance", "day_of_week", "duration", "campaign", "pdays", "previous"]
    X = pd.concat([df[num], pd.get_dummies(df[cat].fillna("NA"), dtype=float)], axis=1)
    return X.to_numpy(dtype=float), y


def onp():
    df = pd.read_csv(RAW / "t14_onp_uci332/data.csv"); df.columns = [c.strip() for c in df.columns]
    df = df.iloc[np.argsort(-df["timedelta"].to_numpy(), kind="stable")].reset_index(drop=True)
    y = (df["shares"] >= 1400).astype(int).to_numpy()
    X = df.drop(columns=["url", "timedelta", "shares"]).select_dtypes("number")
    return X.fillna(0).to_numpy(dtype=float), y


def intel():
    df = pd.read_csv(RAW / "t14_intel_lab/data.txt.gz", sep=" ", header=None, names=["date", "time", "epoch", "moteid", "temp", "hum", "light", "volt"], na_values=[""], low_memory=False)
    for c in ["epoch", "moteid", "temp", "hum", "light", "volt"]:
        df[c] = pd.to_numeric(df[c], errors="coerce")
    df = df.dropna()
    df = df[(df.temp >= 0) & (df.temp <= 50) & (df.hum >= 0) & (df.hum <= 100)]
    ts = pd.to_datetime(df["date"] + " " + df["time"], errors="coerce")
    df = df.assign(ts=ts).dropna(subset=["ts"]).sort_values("ts", kind="stable").reset_index(drop=True)
    y = (df.temp > df.temp.iloc[:3000].median()).astype(int).to_numpy()
    X = np.column_stack([df.hum, df.light, df.volt, df.moteid, df.ts.dt.hour])
    return X.astype(float), y


streams = {"bank_uci222": bank(), "onp_uci332": onp(), "intel_lab": intel()}
rec = {}
for name, (X, y) in streams.items():
    n = len(y); K = min(MAXEP, (n - START) // T)
    starts = [START + (int(i * (n - START - T) / max(K - 1, 1)) // T) * T for i in range(K)] if K > 1 else [START]
    starts = sorted(set(starts))
    fit = lambda a, b: make_pipeline(StandardScaler(), LogisticRegression(C=1.0, max_iter=2000, random_state=0)).fit(X[a:b], y[a:b])
    f0, f1 = fit(0, 1000), fit(1000, 3000)
    e0 = (f0.predict(X) != y).astype(np.int8); e1 = (f1.predict(X) != y).astype(np.int8)
    l0 = np.stack([e0[s:s + T] for s in starts]); l1 = np.stack([e1[s:s + T] for s in starts])
    path = OUT / f"t14_{name}.npz"; np.savez(path, starts=np.array(starts), l0=l0, l1=l1)
    elig = [i for i in range(len(starts)) if l1[i, :1000].sum() < l0[i, :1000].sum()]
    dis = float((l0[elig] != l1[elig]).mean()) if elig else 0.0
    rec[f"t14_{name}"] = {"delay": DELAY, "rows": int(n), "episodes": len(starts), "starts": starts, "eligible_episodes": elig, "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
                          "mean_err_f0": float(l0.mean()), "mean_err_f1": float(l1.mean()), "pos_rate": float(y.mean()), "disagreement_rate_eligible": dis, "valid": bool(dis >= 0.02 and len(elig) > 0)}
    print(name, n, len(starts), "eligible", len(elig), "err %.3f/%.3f" % (l0.mean(), l1.mean()), "disagree %.3f" % dis, "valid", rec[f"t14_{name}"]["valid"], flush=True)
(ROOT / "docs/promising_directions/ijcai27/T14_STREAMS.json").write_text(json.dumps(rec, indent=1) + "\n")
