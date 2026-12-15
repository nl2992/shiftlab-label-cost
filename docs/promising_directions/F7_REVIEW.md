# F7: adversarial review (paper read; code-review skill pass still to do)

Scope of this pass: a line-by-line read of the paper's Problem, Method, Validity, Related Work, Limitations and Conclusion against the A1 write-up, the C6/C6b/B results and the audit. No subagents. Not a substitute for an independent human review.

## Checked and found sound
- Wealth factors lie in [1/2, 3/2] (x >= -1/q, lambda <= q/2). Supermartingale step needs q predictable and budget exhaustion only shrinks E[Qz/q]; verified algebraically.
- A segment start is a stopping time (decision at t uses events through t-d, which is G_t measurable); events issued before a switch are discarded, so the next segment starts clean. Matches A1 step 2.
- Replay caveat is in the paper (fixed losses, random query seeds): the proposition concerns the stochastic-loss model; the experiments measure cost, not type-I error.
- No author names, repository URLs, local paths or PDF metadata in main.tex, references.bib, tables or the compiled PDF.
- Macros re-derive from raw records (F5); the reversal numbers and the published-rules table are machine-checked (F6c).

## Findings fixed in this pass
1. **Overclaim:** abstract, introduction and conclusion said the query floor "keeps a reversal detectable" and that "monitoring continues". Measured detection is weaker than Ungated on all five streams and a constant 0.05 floor detects at most 4% at the moderate cell. Now qualified ("in principle", with the cross-reference).
2. **Dangling cross-reference:** Related Work called the union bound "behind our global-allocation schedule (Section Limitations)", but the paper contains no such schedule and Limitations says episode-level control is not claimed. Reworded: standard argument, not the default, not claimed as new.
3. **Stale limitation:** "rollback value not shown" now points to the semi-synthetic section.

## Open points (not fixed here)
- The headline cost gain over Ungated is small (1.43% stream-weighted, 1.05% pooled; label spend is at most 10 of 104 to 483 cost units). The paper says so; reviewers will still ask whether it matters. The claim cannot be made larger.
- The theorem for per-segment thresholds gives no episode-level guarantee; A1 covers the Basel/harmonic schedules, which cost power on rollback (A3/A4 results). The paper does not include A1 or its simulation.
- Evidence streams are 7 families, shared with a companion study, and nothing is held out (D2/D3 blocked).
- DISCERN is the adapted printed algorithm, not author code; competitor claims rest on that.
- Related-work statements about SOLD, PROMOTE and Evidence-Gated Research rest on abstracts.
- Delay-override sensitivity never run.
- The code-review pass over the branch diff (scripts and tests) has not been done.
