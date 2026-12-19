# Phase II plan (tasks 36-47), queued AFTER the original roadmap items are done

Source: user-supplied plan (2026-12-19). Conditional programme: do not run every task regardless of outcomes; gates are development targets and failures determine which claims are made, not whether to continue. Discipline unchanged: preregister before running, dev -> validation -> fresh final block (a NEW final block, not seeds 105000-105499 or 5000-5099 again; use seeds 112000+ synthetic, 6000+ real), never alter historical benchmarks, no pushing unless the user asks, no force-push.

Exit criteria of the current pipeline (inputs to Task 36): statistical validity (corrected proofs + boundary null); matched detection (>=20% fewer labels within 5pp of comparator detection); strong reversal detection approaching/exceeding 60%; stable deployment >=25% label savings vs ungated; reversal economics (significant net-cost gain vs a detector-matched baseline); independent generalisation (unused families). Current status: validity yes; matched detection not demonstrated; strong-reversal detection 0.36 (synthetic) / 0.16 (real splice); stable savings 51% vs ungated yes; economics yes vs cheap baselines, no vs native/P3b on real splice.

| Task | Work package | Priority | Notes |
|---|---|---|---|
| 36 | Consolidate all results into one registry; diagnose dominant failure mechanism per regime | P0 | metrics: loss, labels, switches, detection, delay (incl. undetected), excess loss, false rollback, remaining budget / pending labels / certificate wealth at onset, net cost; mechanisms: label shortage, acquisition timing, detector, conservative promotion, uneconomic reversal |
| 37 | Information-theoretic lower bound on labels for ANY valid detector | P0 | target form E1[N] KL(P1||P0) >= kl(1-beta, alpha) under adaptive sampling; state assumptions; compare with k*=8 bet-cap bound |
| 38 | Oracle frontier: onset, strength, allocation oracles (same budget and validity) | P0 | diagnostic upper benchmarks; gap VE3-oracle and oracle-limit; tree: <=10% gap theory; 10-25% timing/budget (Task 39); >25% new mechanism |
| 39 | Counterfactual component diagnosis | P0 | oracle acquisition+same detector; stronger detector+same acquisition; larger reserve; zero delay; fresh certificate at onset |
| 40 | VE4 economically adaptive acquisition | P1, only if acquisition timing is dominant | objective: value of detection vs label cost; note N9 VE4=VE3b iteration may precede it: reconcile naming (Phase II method is VE5 if N9 VE4 exists) |
| 41 | Stronger detection (change-point mixture e-processes, multi-window with error allocation, less-stale bets) | P1, only if detector is the bottleneck | same false rollback and budget |
| 42 | Monitoring regime map (phase diagram) | P0 | central config + one-factor sweeps (reversal prob 0-100%, strength .05-.6, horizon 250-2000, budget 50-800, delay 1-100, price .01-.5) then targeted interactions; no full Cartesian product |
| 43 | Robustness to unknown reversal distributions | P1 | uniform/early/late onset, repeated, gradual, misspecified probability, recovery; no per-distribution retuning |
| 44 | Scaling in horizon (500-10000) and budget (fixed absolute vs fixed fraction) | P1 | |
| 45 | Leave-one-family-out evaluation | P1 | parameters chosen from other families, freeze, evaluate held-out; count independent families |
| 46 | Claim-evidence register | P0 | claim, theorem/result, comparator, assumptions, CI, counterexamples, reproducibility artifact; prune P7s history from main narrative |
| 47 | Freeze method and submission audit | P0 | final fresh block; anonymisation; reproducibility |

Recommended order after the original 13: 36, 37, 38, 39, 42, then conditional 40/41, 43, 44, 45, then 46, 47. Only advance a new variant if its gain replicates on validation data.
