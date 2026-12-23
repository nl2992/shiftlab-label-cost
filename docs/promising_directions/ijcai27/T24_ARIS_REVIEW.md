# T24 ARIS-style cross-model review (2026-12-22)

Method: skills from github.com/wanshuiyin/Auto-claude-code-research-in-sleep (commit 444b81d) read first; the kill-argument attack and a zero-context proof check were run through Codex (read-only, high reasoning). The zero-context claim audit could not run: Codex usage limit until 2026-12-23 00:51. Not run: auto-review-loop (multi-round), citation-audit, experiment-audit.

## Kill-argument (attack memo)
Accusation: Theorem 2(a) assumed the query coin independent of d_t given I_t (observed information) while the proof needs independence given the full past. Counterexample: every purchased label shares an unreleased sign. Verdict: correct. Fixed: the statement now requires independence given the full past, with a worked counterexample (16 signs, D=16, crossing probability 0.348).

## Proof check (Codex table) and action taken
| Item | Codex verdict | Action |
|---|---|---|
| Thm 1 appendix | drops "disagreement" in the conditional expectation | proof rewritten with A_t, C_t |
| Thm 1 restart sentence | false as an episode-wide level | now "new segment, level alpha given its starting history" |
| Thm 2(a) | needs D>=1 and I_t inside the full past; coin condition given full past | statement amended |
| Thm 2(b) | proved | unchanged; nesting remark noted, not added |
| Thm 3 | crossing needs every prefix; caps must hold given full issue history incl. pending; lambda_max>0 | statement and proof amended |
| Thm 4 | proved | unchanged; "purchase decided before label" remark not added |
| Proposition | false when label law is stated per purchase and not given the preceding purchased sequence (pending included); endpoints q0=0, q1=1; triggering label issued after promotion | model sentence amended; 0<q0<=1/2<q1<1 added |
Still open: human proof review; this table is one model's reading.

## Claim audit (run 2026-12-22 by the session model after the Opus and Codex runs hit usage limits)
Checked against source files, about 60 numbers: abstract; Section 5 thresholds (T01_BREAKEVEN); Section 4 false-rollback rates 0.136/0.116/0.006 (T04); ceiling summary 48 cells, 0 violations (T03); Section 7 DP gains 74/77/36/41/16/15/5/0.2-5.3, shares 0.47-0.78, constraint cost 7.6-18.4, rollback threshold 0.986 to 0.92, band edge 0.03-0.05 (T06, T07, T08); Section 8 VE5b/native/Stop costs, -23.3%/-9.7%/+2.0%/+2.5%, weak +7.9 (T10); T23 follow-up (h*, 0.042 [0.026, 0.063], oracle 198.5/204.7/212.2, 0.61/0.35); Section 9 break-even 0.20 [0.07, 0.85], 32 and 8.2, Delta 0.27 (T13). Result: no mismatches found.
Not rechecked: ceiling cell count "at least 0.99 in 40", delay trace 64% and 0.4%, the T11 prevalence interval (checked in T22), Section 9 spliced-vs-natural figures, the 12-step delay-exact counts.
This is a sample audit by the same model family that wrote the text, not an independent zero-context audit; rerun the Opus audit after its limit resets.

## Adversarial review for a positive methods paper (Sonnet reviewer, paper files only, 2026-12-22)
Applied (text and one small computation): pooled 14-family prevalence (T25_POOLED_PREVALENCE.md: 5.7% [1.7%, 12.2%], leave-one-out 4.4-8.1%) in abstract and Section 9; interval overlap with the break-even stated; sign convention stated; "level-alpha monitor" in the abstract; 77 -> 74 in the abstract; "attainable gain" -> "gain of the zero-delay optimum"; C1 narrowed to early and middle; units for the weak/temporary/multiple costs; oracle column and fresh-seed Stop numbers disambiguated; qbar defined; mis-reference and the A1-A6 pointer removed; DISCERN-literal wording; four contributions in the introduction; how natural pairs and reversals are defined.
Not done (each needs a preregistered computation): delay-degraded zero-delay optimum on the T07 worlds; M-class sweep for the weak-null certificate (M in {1,2,4,8,24}); guarantee-value stress test of the calibrated native detector on other stable generators plus an alpha frontier; necessary condition at c_q = 0.10 with a value-of-labels form and a check that no simulated policy exceeds it; budget-paced floor on fresh seeds; one (pi, Delta) regime-map figure; demoting Theorem 1 to a lemma; related work on adaptive-sampling inference and conformal test martingales; DISCERN reference; supplement for assumptions.
Reviewer claims not independently verified by me: its 0.348 and Wald numbers were; the rest taken from its report.

## Follow-up: preregistered computations run (T26, 2026-12-22)
Preregistration committed before any run (T26_PREREGISTRATION.md, commit 67f58c1). Results: T26_A_DELAY_DP.md, T26_B_BOUND.md, T26_RESULTS.md.
- A: zero-delay optimum executed under delay 24 keeps R = 0.66 to 0.91 of its gain (0.82 to 0.91 where the gain exceeds 15); preregistered reading: neither 'nearly robust' (R >= 0.8 in all cells with gain > 5) nor 'delay removes most' (R < 0.5 in none): range reported. VE5b captures 0.58 to 0.88 of the degraded gain in the four cells where it exceeds 15.
- B: no violation of the necessary condition at c_q 0.10 in 9 cells; arms reach 20% to 45% of the bound at p1 = 0.15.
- C: native h = 8 not recalibrated: stable-world unnecessary-rollback shares 0.057 [0.037, 0.084] (A), 0.152 [0.081, 0.250] (B, 79 promoted worlds), 0.048 (D), 0.029 (E), generator C has no promotions; all level-alpha arms 0 (upper bounds <= 0.046). Preregistered reading (lower bound above 0.10): not met, 'no transfer failure shown'. alpha frontier: raising alpha from 0.01 to 0.20 lowers VE5b cost (stable 268 to 195, early 250 to 228) with 0 unnecessary rollbacks; alpha also sets the promotion test level, so this is not a pure rollback effect.
- D: budget-paced floor (post-confirmation): S10 cost -29.1 [-39.2, -19.2] against VE5b, 18.9 below Stop; S01, S03, S04 unchanged (within +-0.2).
- E: regime-map figure paper/figures/fig_regime.pdf (paper/make_t26_regime.py).
- Class-count sweep: already in T05_BLOCKWISE.md (b = 1..24); now cited in Section 4.
Decision (user, 2026-12-22): Theorem 1 and the ceiling theorem keep theorem status; the reviewer's demotion suggestion is not applied. Still not done from the review: adaptive-sampling and conformal-martingale related work; DISCERN reference; supplement.

Related work added 2026-12-22 (three references verified by search before adding: Volkhonskiy et al. COPA 2017 PMLR 60; Zrnic and Candes ICML 2024 PMLR 235; Waudby-Smith and Ramdas JRSSB 2024, doi 10.1093/jrsssb/qkad009; volume and pages of the last not checked). Remaining from the review: supplement for the assumptions.

## Independent Opus claim audit (2026-12-22, zero-context, read-only)
About 150 numeric claims checked, 136 matched. Applied: five DP-table interval digits (T07 capture table); abstract and Section 9 and Conclusion now separate the 11 registered families (6.3% [2.1, 17.0], break-even 0.20) from the post hoc 14-family pool (5.7% [1.7, 12.2]); 'no monitor can pay' for the exclusion screens; empirical two-threshold shape in three cells; class-wise detection numbers labelled as development seeds 140000-140099; certificate-constrained optimum 'never beats' label-free; weak/temporary/multiple wording; native threshold calibration statement; like-for-like price of the guarantee 48.0/52.5/20.0 (certified vs native DE-CuSum); fresh-block seeds named; Limitations on native cheaper only in strong-reversal scenarios and on the stress-test lower bound; Limitations on 14 families; Conclusion range qualified by pi >= 0.25 and p1 <= 0.30. Row 10 (1e-9) kept: the test asserts < 1e-9; test path added.
