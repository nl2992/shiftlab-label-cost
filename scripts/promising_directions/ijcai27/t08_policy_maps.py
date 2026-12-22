"""T08: policy structure of the realistic-tier DP (zero delay, unconstrained = B3 at q0 = 0.3): where it buys labels and where it rolls back, as functions of
belief z = P(reversed now), step t and remaining budget r. Checks threshold structure and monotonicity empirically; writes paper/figs/dp_policy_map.pdf and T08_POLICY_MAPS.md."""
import sys
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

sys.path.insert(0, str(Path(__file__).resolve().parent))
import dp_core as d, dp_grid as g  # noqa: E402

ROOT = Path(__file__).resolve().parents[3]
H, B = 500, 120
CELLS = [(0.5, 0.15), (0.5, 0.30), (0.25, 0.30)]
out = ["# T08 policy maps of the realistic-tier DP", "",
       "Zero-delay, unconstrained optimum (equal to B3 at q0 = 0.3), H = 500, B = 120, c_q 0.10, c_s 5, belief grid 801. Actions: 0 continue, 1 buy a label, 2 roll back. Beliefs z on the grid; 'label band' = beliefs with action 1.", ""]
fig, axes = plt.subplots(1, 3, figsize=(7.0, 2.3), sharey=True)
for ax, (pi, p1) in zip(axes, CELLS):
    m = d.Model(H=H, B=B, pi=pi, q0=0.3, q1=1 - p1, cq=0.10, cs=5.0, D=1)
    v, act, Z = g.solve(m, 0.0, 801)
    r = B                                         # full remaining budget
    roll = np.full(H, np.nan); lab_lo = np.full(H, np.nan); lab_hi = np.full(H, np.nan)
    thr_viol = 0; contiguous_viol = 0
    for t in range(H):
        a = act[t, r]
        idx2 = np.flatnonzero(a == 2); idx1 = np.flatnonzero(a == 1)
        if len(idx2):
            roll[t] = Z[idx2[0]]
            if not np.all(a[idx2[0]:] == 2): thr_viol += 1       # rollback region must be an upper set in z
        if len(idx1):
            lab_lo[t], lab_hi[t] = Z[idx1[0]], Z[idx1[-1]]
            if not np.all(a[idx1[0]:idx1[-1] + 1] == 1) and not np.all((a[idx1[0]:idx1[-1] + 1] == 1) | (a[idx1[0]:idx1[-1] + 1] == 2)): contiguous_viol += 1
    ts = np.arange(H)
    ax.fill_between(ts, lab_lo, np.where(np.isnan(roll), lab_hi, np.minimum(roll, lab_hi)), color="#9ecae1", label="buy label")
    ax.plot(ts, roll, color="#d62728", lw=1.2, label="roll back above")
    ax.set_title(f"$\\pi$={pi}, $p_1$={p1}", fontsize=8); ax.set_xlabel("step", fontsize=8); ax.tick_params(labelsize=7); ax.set_ylim(0, 1)
    # monotonicity checks over t (rollback threshold) and over remaining budget r (label band lower edge)
    rt = roll[~np.isnan(roll)]
    mono_t = bool(np.all(np.diff(rt) <= 1e-9)) if len(rt) > 1 else True
    maxup = float(np.max(np.diff(rt))) if len(rt) > 1 else 0.0
    lo_r = []
    for rr in range(1, B + 1, 10):
        a = act[H // 4, rr]; i1 = np.flatnonzero(a == 1); lo_r.append(Z[i1[0]] if len(i1) else np.nan)
    lo_r = np.array(lo_r); okr = ~np.isnan(lo_r)
    mono_r = bool(np.all(np.diff(lo_r[okr]) <= 1e-9)) if okr.sum() > 1 else True
    first_roll = float(roll[0]) if not np.isnan(roll[0]) else float("nan")
    out.append(f"## pi {pi}, p1 {p1} (value {v:.1f})\n")
    out.append(f"- rollback region is an upper set in belief at every step (r = 120): {thr_viol == 0} (violations: {thr_viol}); label band is one contiguous interval below the rollback threshold: {contiguous_viol == 0}")
    out.append(f"- rollback threshold at step 0: {first_roll:.3f}; at step 250: {roll[250]:.3f}; at step 450: {roll[450]:.3f}; non-increasing in t: {mono_t} (largest upward step {maxup:.4f}, grid spacing {Z[1]-Z[0]:.4f})")
    out.append(f"- label band lower edge at step {H // 4} against remaining budget (r = 1, 11, ..., 111): {np.round(lo_r, 3).tolist()}; non-increasing in r (more budget buys at lower belief): {mono_r}")
    pl = [(int(t), round(float(lab_lo[t]), 3), round(float(lab_hi[t]), 3)) for t in (0, 100, 250, 400, 480) if not np.isnan(lab_lo[t])]
    out.append(f"- label band (step, lower, upper) at r = 120: {pl}")
    h = m.hazard
    z_path = 1 - (1 - h) ** np.arange(H)                       # belief of an agent that has bought nothing yet
    first = [t for t in range(H) if not np.isnan(lab_lo[t]) and z_path[t] >= lab_lo[t]]
    out.append(f"- an agent with no labels has belief 1-(1-h)^t from the hazard h = {h:.5f}; it first enters the label band at step {first[0] if first else 'never'}; the DP is therefore idle for about that many steps and then buys labels until the budget or the band is exhausted.\n")
axes[0].set_ylabel("belief $z$ (reversed now)", fontsize=8); axes[0].legend(fontsize=6, loc="upper left")
plt.rcParams.update({"pdf.fonttype": 42}); plt.tight_layout(); fig.savefig(ROOT / "paper/figs/dp_policy_map.pdf"); 
(ROOT / "docs/promising_directions/ijcai27/T08_POLICY_MAPS.md").write_text("\n".join(out) + "\n"); print("\n".join(out))
