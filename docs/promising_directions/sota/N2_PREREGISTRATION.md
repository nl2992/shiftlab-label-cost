# N2 pre-registration: stop-at-verdict and fixed-floor reference arms on the 20 streams

Written and committed BEFORE any N2 run. Part of IJCAI_PROTOCOL.md (Phase 1).

**Arms (all are P7s with one knob; certificate, thresholds, pre-promotion acquisition unchanged):**
- `P7s_stop`: post_mode="stop": no labels once deployed on the challenger (stop-at-verdict).
- `P7s_fix01`, `P7s_fix05`, `P7s_fix10`: post_mode="fixed", post_floor 0.01 / 0.05 / 0.10 (fixed-rate monitoring).
Native P7s and DISCERN-literal etc. come from the frozen C6 run (`sota/runs/c6.jsonl`), not rerun.

**Setting:** exactly C6 (T=2000, B=200, c_q=0.05, c_s=5, alpha=0.05, p_min=0.05, 100 paired seeds with the C6 seed construction, all 307 episodes, dev = even, confirm = odd). Also the C6b swapped-role harm control, same arms.

**Purpose:** reference arms, not selection. No arm is chosen on this run; the reversible-baseline selection for the primary gates uses the validation seed block (IJCAI_PROTOCOL.md). The confirm half is spent, so confirm rows are descriptive only.

**Statistics:** per-episode seed-mean of cost(arm) - cost(native P7s) and vs DISCERN-literal and gated_deployment (negative = arm cheaper); dataset-equal-weight mean, family-clustered bootstrap CI as in C6. Also labels, switches, loss decomposition.

**Pre-stated expectations (to be scored, not tuned):** (i) P7s_stop cheaper than native P7s on net cost without reversals (it buys fewer labels); (ii) higher floors cost more labels and lose net cost absent reversals. Whether either holds will be reported either way. Reversal value of these arms is in the reversal study (B), not here.

**Validity checks:** budget never exceeded (assert), 0 problems from the evaluator, native-arm reproduction check on 5 episodes against c6.jsonl before the full run.
