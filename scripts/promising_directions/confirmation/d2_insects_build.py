"""D2: build the Insects frozen-model natural-drift loss streams per confirmation/D2_INSECTS_PROTOCOL.md."""
import hashlib, json, os
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

ROOT = Path(__file__).resolve().parents[3]
RAW = Path(os.environ.get("CONFIRM_RAW_ROOT", str(ROOT.parent.parent / "data_confirmation_raw"))) / "insects_usp/insects"
OUT = ROOT / "docs/promising_directions/results/d2"; OUT.mkdir(parents=True, exist_ok=True)
T, DELAY, START, MAXEP = 2000, 24, 3000, 20
rec = {}
for f in sorted(RAW.glob("INSECTS *.csv")):
    name = "insects_" + f.stem.replace("INSECTS ", "").replace("-", "_")
    A = pd.read_csv(f, header=None).to_numpy(dtype=float)
    X, y = A[:, :-1], A[:, -1].astype(int)
    fit = lambda a, b: make_pipeline(StandardScaler(), LogisticRegression(C=1.0, max_iter=2000, random_state=0)).fit(X[a:b], y[a:b])
    f0, f1 = fit(0, 1000), fit(1000, 3000)
    e0 = (f0.predict(X) != y).astype(np.int8); e1 = (f1.predict(X) != y).astype(np.int8)
    n_ep = min(MAXEP, (len(y) - START) // T)
    starts = [START + i * T for i in range(n_ep)]
    l0 = np.stack([e0[s:s + T] for s in starts]); l1 = np.stack([e1[s:s + T] for s in starts])
    path = OUT / f"{name}.npz"; np.savez(path, starts=np.array(starts), l0=l0, l1=l1)
    elig = [i for i in range(n_ep) if l1[i, :1000].sum() < l0[i, :1000].sum()]
    rec[name] = {"delay": DELAY, "rows": int(len(y)), "episodes": n_ep, "eligible_episodes": elig, "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
                 "mean_err_f0": float(l0.mean()), "mean_err_f1": float(l1.mean()), "disagreement_rate": float((l0 != l1).mean()),
                 "disagreement_rate_eligible": float((l0[elig] != l1[elig]).mean()) if elig else 0.0}
    print(name, {k: rec[name][k] for k in ("rows", "episodes", "mean_err_f0", "mean_err_f1", "disagreement_rate", "disagreement_rate_eligible")}, "eligible", len(elig), flush=True)
(ROOT / "docs/promising_directions/confirmation/D2_INSECTS_STREAMS.json").write_text(json.dumps(rec, indent=1) + "\n")
