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
