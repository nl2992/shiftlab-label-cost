# P7s: spec / implementation / paper reconciliation (loop item 0.3)

Sources compared: `B3_PLUS_METHOD.md`, `scripts/promising_directions/b3_plus_policy.py` (`CertPlus`,
`PlusParams`), `scripts/promising_directions/b3_plus_experiments.py::_plus_params`, and
`paper/b3_plus/main.tex` (Sections on method and Proposition 1). Read at commit `3221558`.
No results were changed. Only documentation was touched.

## Verdict

`B3_PLUS_METHOD.md` specifies **P7** (break-even promotion plus decision-value acquisition). The paper
and the 20-dataset results use **P7s**, a different variant that the spec never defines. The two must not
be treated as interchangeable. The implementation is correct as P7s; the spec was stale.

## What P7s is, from the code

`_plus_params("P7s")` = `PlusParams(variant="P7s", acq_shape="settled", r_max=1.0, r_floor=0.25, settled_floor=0.0)`, other fields default
(`use_hopeless=True`, `settled_stop=False`, `lb_K=10`, `lb_M=31`, `lb_step=0.01`, `lb_offset=150`, `persist_gamma=0.97`).

- **Promotion and rollback.** `econ` is False for P7s (it is only True for P7, P7a, P7c, P7sp), so `ok = True` and a switch fires exactly when
  `logW >= self.thr = log(1/alpha)`. The break-even test `V_hat > 0` is not used. The margin grid threshold `lb_thr = log(K/alpha)` affects
  acquisition only, never a switch.
- **Acquisition.** `pace = rem / (rate * (T - t))`; multiplier `r`:
  deployed on challenger: `settled_floor` (0.0) if SETTLED, else `r_max` (1.0); deployed on incumbent: `r_floor` (0.25) if HOPELESS, else `r_max`.
  SETTLED = `dep == 1 and pst < 0` (recent discounted paired advantage, gamma 0.97, still favours the challenger; `pst` resets to 0 at each switch, so
  SETTLED is false until a released label shows the challenger ahead).
  HOPELESS = `UCB * (T - t) < c_s and pst < 0 and use_hopeless`, evaluated only while on the incumbent.
  Then `q = clip(r * pace, p_min, 1)` and `q = 0` when `rem = 0`. Because `r <= 1`, the gate only attenuates.
- **Bet cap.** `lam <= q/2` with `q` the event's own issued propensity (`cap = q/2`), so each wealth factor is at least 1/2.

## Discrepancies

| # | Spec (`B3_PLUS_METHOD.md`) | Code | Paper | Action |
|---|---|---|---|---|
| 1 | Defines P7, P7a, P7b, P7c only; no P7s or P7sp | `VARIANTS` includes P7s, P7sp; `_plus_params` gives them `acq_shape="settled"` | Method = P7s (settled/hopeless gate) | Added section 6 to the spec (this commit) |
| 2 | `r_max = 2.0` default, boost near the boundary | `PlusParams.r_max = 1.0` ("Phase 1 selected: no boost") | `r_t <= 1`, gate only attenuates | Spec section 4.2 is superseded for P7s; noted in section 6 |
| 3 | Acquisition = exponential decay in `abs(gap)` | `acq_shape` default `"gate_recent"`; P7s uses `"settled"`; `"decay"` retained as the spec shape | Three-state gate (normal / SETTLED / HOPELESS) | Spec updated by reference |
| 4 | Promotion = break-even `V_hat > 0` for P7 | P7s: `econ` False, so plain `logW >= log(1/alpha)` | Paper uses `logW >= log(1/alpha)` | Consistent code/paper; spec needed P7s entry |
| 5 | UCB from "the same margin grid" | Mirrored suffix construction on the non-negative grid (docstring records a deliberate spec deviation) | `UCB_t` = smallest rejected margin, tested at `log(10/alpha)` | Consistent code/paper; spec wording stale |
| 6 | Spec constraint 1: `r_t` is `F_{t-d-1}`-measurable | `pst`/`dep` are updated at release of `s = t - d` after the issue step | Not stated explicitly | Holds by step order (issue, then release); proof in A1 must say so |
| 7 | `settled_floor` / `settled_stop` / `use_hopeless` not mentioned | Present; `settled_stop=True` is the round-5 "no labels while settled" arm (q = 0, lam cap 0) | "buying no labels while settled" described as a comparison | Documented in section 6 |

Items not changed and still to verify against the paper text in later items: the numerical statements the paper cites for the gate
(e.g. SETTLED share of savings), which belong to the claim register (0.4), not to this reconciliation.

## Consequences for the loop

- A0 answer, early: switch validity of P7s rests on `self.thr = log(1/alpha)` only. `lb_thr = log(K/alpha)` gates acquisition. So the
  alpha-spending change for A belongs in `self.thr` (segment-indexed via `self.seg` counts), not in the margin grid.
- `self.seg` is the *start time* of the current segment, not a segment counter. A2 needs a new per-seed counter of completed switches.
- The 0.5 provenance note stands: spec drift is a documentation problem, not a numerical one.
