"""D3: build frozen-model loss streams for nine USP datasets per confirmation/D3_USP_PROTOCOL.md."""
import hashlib, json, os
from pathlib import Path
import numpy as np, pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

ROOT = Path(__file__).resolve().parents[3]
RAW = Path(os.environ.get("CONFIRM_RAW_ROOT", str(ROOT.parent.parent / "data_confirmation_raw"))) / "insects_usp/usp_other"
OUT = ROOT / "docs/promising_directions/results/d2"; T, DELAY, START, MAXEP = 2000, 24, 3000, 20
FILES = ["Airlines", "Electricity", "ForestCoverType", "KDDCUP99", "NOAA", "PokerHand", "Powersupply", "Rialto", "SensorStream"]
rec = {}
for name in FILES:
    nf = len(open(RAW / f"{name}.csv").readline().split(","))
    df = pd.read_csv(RAW / f"{name}.csv", header=None, skipinitialspace=True, names=range(nf + 1)).dropna(axis=1, how="all")  # Powersupply has one row with a trailing comma
    y = pd.factorize(df.iloc[:, -1])[0]; X = df.iloc[:, :-1]
    X = pd.get_dummies(X, dtype=float).fillna(0).to_numpy(dtype=float)
    n = len(y); K = min(MAXEP, (n - START) // T)
    starts = [START + (int(i * (n - START - T) / max(K - 1, 1)) // T) * T for i in range(K)] if K > 1 else [START]
    starts = sorted(set(starts))
    fit = lambda a, b: make_pipeline(StandardScaler(), LogisticRegression(C=1.0, max_iter=2000, random_state=0)).fit(X[a:b], y[a:b])
    f0, f1 = fit(0, 1000), fit(1000, 3000)
    e0 = (f0.predict(X) != y).astype(np.int8); e1 = (f1.predict(X) != y).astype(np.int8)
    l0 = np.stack([e0[s:s + T] for s in starts]); l1 = np.stack([e1[s:s + T] for s in starts])
    path = OUT / f"usp_{name}.npz"; np.savez(path, starts=np.array(starts), l0=l0, l1=l1)
    elig = [i for i in range(len(starts)) if l1[i, :1000].sum() < l0[i, :1000].sum()]
    dis = float((l0[elig] != l1[elig]).mean()) if elig else 0.0
    rec[f"usp_{name}"] = {"delay": DELAY, "rows": int(n), "episodes": len(starts), "starts": starts, "eligible_episodes": elig, "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
                          "mean_err_f0": float(l0.mean()), "mean_err_f1": float(l1.mean()), "disagreement_rate_eligible": dis, "valid": bool(dis >= 0.02 and len(elig) > 0)}
    print(name, n, len(starts), "eligible", len(elig), "err %.3f/%.3f" % (l0.mean(), l1.mean()), "disagree %.3f" % dis, "valid", rec[f"usp_{name}"]["valid"], flush=True)
(ROOT / "docs/promising_directions/confirmation/D3_USP_STREAMS.json").write_text(json.dumps(rec, indent=1) + "\n")
