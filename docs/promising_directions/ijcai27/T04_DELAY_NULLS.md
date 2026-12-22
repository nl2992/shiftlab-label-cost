# T04 weak and strong null guarantees under delay

## Filtrations
- Full-past filtration F_{t-1}: every event, query decision, outcome of every earlier issued item, whether or not the label has been released.
- Observed-information filtration I_t: what the deployed algorithm knows when it issues item t (released labels, past queries and arrivals). I_t is a subfield of F_{t-1}.
- Strong null: E[d_t | F_{t-1}, disagreement] >= 0. Weak null: E[d_t | I_t, disagreement] >= 0 only.

## What each statement covers
| Statement | Null | Delay | Implemented policies |
|---|---|---|---|
| Single issue-order product valid at level alpha per segment (Theorem 1'(a)) | strong | constant D; release order = issue order | VE3, VE4, VE5b: the bet at ingestion uses labels of earlier-issued items only, which is F_{t-1}-measurable; query coins are fresh randomness |
| Class-wise product over D residue classes at level alpha (Theorem 1'(b)) | weak | constant D, D >= 1, release before issue at tied timestamps | not deployed in VE5b; implemented as a diagnostic variant (P3-02), detects 0.00 against 0.77 at D = 24 |
| Variable delays that reorder releases | neither | not proved | the simulator takes a constant integer delay; variable delay is not implemented in the policies |

## Evidence from the deployed policy (VE3 e-process, D = 24, T = 1500, B = 200, 1,500 episodes per row, promotion by event ~60)
| post-promotion law | promoted | false rollbacks | rate per promoted episode |
|---|---|---|---|
| independent fair signs (strong null, boundary) | 1472 | 9 | 0.006 |
| one fair sign per block of 24 events (weak null only) | 1485 | 202 | 0.136 |
| persistent sign, switch probability 0.1 per event, fair stationary (weak null only) | 1485 | 173 | 0.116 |
The deployed single product exceeds level 0.05 by a factor of 2 to 3 under the weak null. This matches the counterexample of Theorem 1'(b) (64% for a constant-bet product). The guarantee in the paper is therefore stated for the strong null only. Natural streams satisfy neither null exactly; the natural-drift false-rollback counts (NULL_COUNT_LEDGER.md) are descriptive.

## Segment attribution
At promotion the policy clears the pre-promotion queue and the pending labels and starts a fresh e-process. In all 4,442 promoted episodes the earliest ingested post-promotion label was issued exactly D = 24 events after the promotion decision (min issue index minus promotion index = 24). No label issued before the decision time enters the post-promotion certificate. Items issued in the D events before the decision are dropped, which loses evidence but not validity, since the segment starts at a stopping time.

## Open
Whether a block-level construction can keep level alpha under the weak null while recovering power is T05. The correlated-block counterexample is reproduced by tests/promising_directions/test_delay_validity.py.
