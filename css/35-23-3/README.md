# [[35,23,3]] bilayer CSS code

[中文](README.zh-CN.md) · [Collection](../../README.md) · [Proof and finite enumeration](proof.md) · [Matrices and coordinates](evidence/submission.json) · [Search note](evidence/submission-note.md)

Feng-Yuan Kuang · Huazhong University of Science and Technology · [@fykuang02](https://github.com/fykuang02) · Solver

**Competition record**  The [submitted file](https://github.com/unitaryfoundation/qldpc-challenge/blob/69bdcd2c03adee30b461e1dead6ac8d856a2cd6d/codes/35-23-3.json) matches this archive. PR [#19330](https://github.com/unitaryfoundation/qldpc-challenge/pull/19330) was merged. The [merged file](https://github.com/unitaryfoundation/qldpc-challenge/blob/e3b0fd6d9c5a0d564d061c494f599f8fde975eb6/codes/35-23-3.json) matches the submission. The [official listing](https://qecchallenge.com/codes/35-23-3.html) shows **g = 0.035** and r = 3.6056. The official index classifies distance three as `exact`. The local bilayer geometric score is **0.034995144**.

**[CI passed](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52692312786).** The [official receipt](evidence/official-receipt.json) records 4,380,000 fast RIS trials and 50,000 orbit-fold trials with no refutation. The verifier classified the entry as advancing the bilayer CSS frontier. The receipt flags sampling depth. The analytic distance proof is independent of trial count. Literature priority remains unverified.

This design encodes 23 logical qubits in 35 physical qubits. Compared with the [34-qubit entry](../34-22-3/README.md), one additional physical qubit gives one more logical qubit at distance three while keeping the check budget at twelve rows of weight thirteen. The [proof](proof.md) establishes three sharp bounds for the selected code.

- Binary CSS codes with at most 35 physical qubits, at least 23 logical qubits and distance at least three require a check of weight at least **13**, allowing degeneracy.
- With this cap, the independent checks require **156** incidences. Their columns consist of all singleton and pair labels on six rows and fourteen triples on each side.
- At least **232** physical weight-three logical Paulis occur up to phase, excluding stabilizers. The selected matrices have two disjoint families of 116 zero-XOR triples.

![Two-layer layout and annotated check matrices](figures/layout.png)

## Selecting the code

Among 330 balanced choices of triple labels, 30 attain the minimum. We used one with eleven three-element orbits and two fixed columns under a simultaneous rotation of two sets of three rows. Four streams of 6,000 permutations yielded 1,099,005 commuting assignments including repeats. Of these, 359,121 reached 232 weight-three logicals. We then maximized the number of correctable doubles $B_2$. The winner corrects **2,541 of 5,355** double errors. Minimizing weight-four logicals $L_4$ instead gave 2,002, at a cost of twelve correctable doubles. Both secondary records apply to this sample. [Full weight spectra](data/spectra.json) count physical representatives up to phase.

## Layout and decoding

Here $r$ is the maximum projected check diameter and $g=kd^2/(nr^4)$ is the local bilayer score. We count nearest-neighbor edges separately for each projected check. Failure probabilities assume independent depolarizing noise with $p=0.01$ and perfect readout.

| Design | $L_3$ | $L_4$ | $B_2$ | $r$ | Local $g$ | Edges | Failure |
|---|---:|---:|---:|---:|---:|---:|---:|
| [Initial](data/initial.json) | 235 | 2,059 | 2,478 | 4.00001800 | 0.023102263 | 164 | 2.80565626% |
| [Connected](data/connected.json) | 235 | 2,059 | 2,478 | 3.60556750 | 0.034995144 | 242 | 2.80565626% |
| [Best recovery](data/recovery.json) | 232 | 2,015 | 2,541 | 3.60556750 | 0.034995144 | 235 | 2.75558428% |
| [Fewest weight-four logicals](data/dense.json) | 232 | 2,002 | 2,529 | 3.60556750 | 0.034995144 | 239 | 2.76512180% |
| [Before refinement](data/before.json) | 232 | 2,015 | 2,541 | 3.60556750 | 0.034995144 | 241 | 2.75558428% |
| [Six decimals](data/precision.json) | 232 | 2,015 | 2,541 | 3.60555175 | 0.034995755 | 257 | 2.75558428% |
| [Selected](data/selected.json) | **232** | 2,015 | **2,541** | 3.60556750 | **0.034995144** | **257** | **2.75558428%** |

We tested 570 placements across three triangular patches followed by 104 placements of the winning matching and 96 refinements. None of the 38 single-layer controls and 24 further trials met diameter four. Four projected checks started disconnected. In the submission, every projected check stays connected after any single edge deletion. The extra routing cost is zero. On 18 unit triangular lattice sites at capacity two, the selected indices attain the diameter bound $\sqrt{13}$ for these checks. The six-decimal basis loses unit spacing at five decimals. The selected coordinates maintain spacing at all precisions from 3 to 10 decimals. Keep ten to reproduce the routing graph. Continuous layout optimality remains open.

## Reproduction

The [seven recovery tables](data/decoder-tables.json) use index $H_Xv+64H_Zu$ for the X and Z masks correcting an error $X^u Z^v$, with row zero in the low bit on each side. Choose a minimum-weight representative, breaking ties by lexicographic support order and then X, Y, Z. Multiplying each recovery by all 4,096 stabilizers gives the successes $a_j$ at weight $j$. For ideal operations and readout the failure probability is

$$P_{\rm fail}=1-\sum_{j=0}^{35}a_j(p/3)^j(1-p)^{35-j}.$$

Run the following commands in this folder with assertions enabled. The first two require only the standard library. The [replay](scripts/search/replay.py) reconstructs all seven archived designs from their seeds and regenerates the selected basis. The optional `--full` run repeats all four matching streams, skipping the other exploratory placements. Tested with Python 3.13.18, NumPy 2.4.6 and Numba 0.68.1. Plotting requires Matplotlib.

```sh
python -B scripts/check.py
python -B scripts/decoder.py
python -B scripts/search/replay.py
python -B scripts/search/replay.py --full
python -B figures/plot.py
```

One million trials on each side found weight-three witnesses. The [HiGHS certificate](evidence/submission-cert.json) and [independent SAT record](evidence/sat.json) exclude lighter logicals. GPT-6 in Codex assisted with research, programming and writing.
