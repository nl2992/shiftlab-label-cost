"""T66: build frozen-model loss streams for four new families per docs/promising_directions/ijcai27/T66_PROTOCOL.md (D4 recipe)."""
import gzip, hashlib, io, json, os
from pathlib import Path
import numpy as np, pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

ROOT = Path(__file__).resolve().parents[3]
RAW = Path(os.environ.get("CONFIRM_RAW_ROOT", str(ROOT.parent.parent / "data_confirmation_raw")))
OUT = ROOT / "docs/promising_directions/results/d2"; T, DELAY, START, MAXEP = 2000, 24, 3000, 20


def gas():
    X, y = [], []
    for k in range(1, 11):
        for line in open(RAW / "v2_gas_uci270b/x" / f"batch{k}.dat"):
            head, *feats = line.split()
            y.append(int(head.split(";")[0]) > 3)
            v = np.zeros(128)
            for f in feats:
                i, val = f.split(":"); v[int(i) - 1] = float(val)
            X.append(v)
    return np.array(X), np.array(y, dtype=int)


def dodgers():
    df = pd.read_csv(RAW / "v2_dodgers_uci157/x/Dodgers.data", header=None, names=["ts", "count"])
    df = df[df["count"] >= 0].reset_index(drop=True); ts = pd.to_datetime(df["ts"], format="%m/%d/%Y %H:%M")
    c = df["count"]; y = (c > c.iloc[:1000].median()).astype(int).to_numpy()
    X = pd.concat([ts.dt.hour.rename("hour"), (ts.dt.hour * 60 + ts.dt.minute).rename("mod"), ts.dt.weekday.rename("wd")], axis=1)
    return X.to_numpy(dtype=float), y


streams = {"gas_uci270": gas(), "dodgers_uci157": dodgers()}
rec = {}
for name, (X, y) in streams.items():
    n = len(y); K = min(MAXEP, (n - START) // T)
    starts = [START + (int(i * (n - START - T) / max(K - 1, 1)) // T) * T for i in range(K)] if K > 1 else [START]
    starts = sorted(set(starts))
    fit = lambda a, b: make_pipeline(StandardScaler(), LogisticRegression(C=1.0, max_iter=2000, random_state=0)).fit(X[a:b], y[a:b])
    f0, f1 = fit(0, 1000), fit(1000, 3000)
    e0 = (f0.predict(X) != y).astype(np.int8); e1 = (f1.predict(X) != y).astype(np.int8)
    l0 = np.stack([e0[s:s + T] for s in starts]); l1 = np.stack([e1[s:s + T] for s in starts])
    path = OUT / f"t66_{name}.npz"; np.savez(path, starts=np.array(starts), l0=l0, l1=l1)
    elig = [i for i in range(len(starts)) if l1[i, :1000].sum() < l0[i, :1000].sum()]
    dis = float((l0[elig] != l1[elig]).mean()) if elig else 0.0
    rec[f"t66_{name}"] = {"delay": DELAY, "rows": int(n), "episodes": len(starts), "starts": starts, "eligible_episodes": elig, "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
                          "mean_err_f0": float(l0.mean()), "mean_err_f1": float(l1.mean()), "pos_rate": float(y.mean()), "disagreement_rate_eligible": dis, "valid": bool(dis >= 0.02 and len(elig) > 0)}
    print(name, n, len(starts), "eligible", len(elig), "err %.3f/%.3f" % (l0.mean(), l1.mean()), "disagree %.3f" % dis, "valid", rec[f"t66_{name}"]["valid"], flush=True)
(ROOT / "docs/promising_directions/ijcai27/T66_STREAMS.json").write_text(json.dumps(rec, indent=1) + "\n")
