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
