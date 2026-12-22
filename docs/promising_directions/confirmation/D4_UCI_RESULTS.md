# D4 UCI results: natural drift on 13 independent datasets (protocol D4_UCI_PROTOCOL.md; seeds 11000-11049)

Rows 67950; eligible episodes 151. File = unit of inference (mean over episodes and seeds within a file).

## Mean cost per file

| file | episodes | VE5b | VE3 | VE4 | front reserve | P7s native | ungated | stop | DISCERN-literal | VE6 |
|---|---|---|---|---|---|---|---|---|---|---|
| appliances | 1 | 641 | 641 | 641 | 641 | 665 | 664 | 660 | 644 | 641 |
| beijing_Aotizhongxin | 13 | 426 | 426 | 426 | 426 | 432 | 438 | 431 | 426 | 426 |
| beijing_Changping | 15 | 298 | 295 | 296 | 295 | 314 | 319 | 312 | 295 | 295 |
| beijing_Dingling | 15 | 233 | 232 | 232 | 232 | 255 | 261 | 253 | 231 | 232 |
| beijing_Dongsi | 12 | 444 | 441 | 440 | 441 | 430 | 432 | 430 | 440 | 441 |
| beijing_Guanyuan | 13 | 437 | 436 | 436 | 436 | 433 | 437 | 431 | 435 | 436 |
| beijing_Gucheng | 10 | 596 | 595 | 595 | 595 | 590 | 592 | 587 | 581 | 595 |
| beijing_Huairou | 12 | 256 | 253 | 254 | 253 | 270 | 275 | 268 | 252 | 253 |
| beijing_Nongzhanguan | 13 | 388 | 390 | 390 | 390 | 384 | 389 | 382 | 389 | 390 |
| beijing_Shunyi | 14 | 334 | 331 | 332 | 331 | 313 | 318 | 310 | 315 | 331 |
| beijing_Tiantan | 15 | 450 | 448 | 448 | 448 | 453 | 456 | 449 | 448 | 448 |
| beijing_Wanliu | 9 | 383 | 383 | 383 | 383 | 388 | 390 | 388 | 385 | 383 |
| beijing_Wanshouxigong | 9 | 470 | 456 | 457 | 456 | 491 | 483 | 485 | 455 | 457 |
| **mean over files** | | 412.0 | 409.8 | 410.0 | 409.8 | 416.8 | 419.4 | 414.4 | 407.4 | 410.0 |

## Labels, promotion, rollbacks (mean over files)

| arm | labels | promoted | rollbacks before event 1000 per episode | late rollbacks/ep (natural reversal) |
|---|---|---|---|---|
| VE5b | 100.0 | 0.77 | 0.015 | 0.062 |
| VE3 | 74.0 | 0.77 | 0.000 | 0.003 |
| VE4 | 76.5 | 0.77 | 0.000 | 0.024 |
| front reserve | 73.6 | 0.77 | 0.000 | 0.000 |
| P7s native | 106.6 | 0.89 | 0.000 | 0.058 |
| ungated | 179.0 | 0.89 | 0.003 | 0.091 |
| stop | 59.3 | 0.89 | 0.000 | 0.000 |
| DISCERN-literal | 71.8 | 0.79 | 0.000 | 0.000 |
| VE6 | 75.2 | 0.77 | 0.000 | 0.005 |

## Paired VE5b minus reference (negative = VE5b cheaper); bootstrap over files

| reference | mean diff [95% CI] | files VE5b cheaper |
|---|---|---|
| VE3 | +2.18 [+0.68, +4.33] | 2 / 13 |
| VE4 | +2.04 [+0.58, +4.18] | 1 / 13 |
| front reserve | +2.21 [+0.65, +4.39] | 2 / 13 |
| P7s native | -4.79 [-12.27, +2.69] | 8 / 13 |
| ungated | -7.43 [-14.19, -0.09] | 9 / 13 |
| stop | -2.43 [-9.34, +5.38] | 7 / 13 |
| DISCERN-literal | +4.60 [+1.17, +8.45] | 3 / 13 |
| VE6 | +2.06 [+0.56, +4.19] | 2 / 13 |

Episodes with a late rollback by at least one arm (natural reversal): 26 of 151.

## Cheapest arm per file

- appliances: VE5b (641.0); VE5b 641.0
- beijing_Aotizhongxin: DISCERN-literal (425.5); VE5b 425.8
- beijing_Changping: DISCERN-literal (294.6); VE5b 297.6
- beijing_Dingling: DISCERN-literal (231.0); VE5b 232.8
- beijing_Dongsi: stop (429.6); VE5b 444.0
- beijing_Guanyuan: stop (431.1); VE5b 437.4
- beijing_Gucheng: DISCERN-literal (581.3); VE5b 596.0
- beijing_Huairou: DISCERN-literal (252.1); VE5b 255.8
- beijing_Nongzhanguan: stop (382.3); VE5b 388.4
- beijing_Shunyi: stop (309.9); VE5b 334.3
- beijing_Tiantan: front reserve (448.3); VE5b 449.7
- beijing_Wanliu: front reserve (383.2); VE5b 383.3
- beijing_Wanshouxigong: DISCERN-literal (455.0); VE5b 469.9

## Reading
On natural drift VE5b is again dearer than the non-monitoring policies, and VE6 costs the same as VE3 (410.0 against 409.8). The 12 Beijing stations share one city, so 12 of the 13 files are one source family, not 12 confirmations; Appliances has a single eligible episode. Policy-independent prevalence on these files is 13 reversal episodes in 151 (8.6% under the main definition; see T11_PREVALENCE.md), in the range where stop-at-verdict or DISCERN-literal is cheapest.
