# [[37,25,3]] bilayer CSS code

[中文](README.zh-CN.md) · [Collection](../../README.md) · [Proof and finite enumeration](proof.md) · [Matrices and coordinates](evidence/submission.json) · [Search note](evidence/submission-note.md)

Feng-Yuan Kuang · Huazhong University of Science and Technology · [@fykuang02](https://github.com/fykuang02) · Solver

**Competition record**  The [submitted file](https://github.com/unitaryfoundation/qldpc-challenge/blob/90ac9873f48f3beaae2c24045e95d9731252fb3f/codes/37-25-3.json) matches this archive. PR [#19355](https://github.com/unitaryfoundation/qldpc-challenge/pull/19355) was merged. The [merged file](https://github.com/unitaryfoundation/qldpc-challenge/blob/28a53fee9357c37f2ab79248e90bc84c86133843/codes/37-25-3.json) matches the submission. The [official listing](https://qecchallenge.com/codes/37-25-3.html) shows **g = 0.036** and r = 3.6056. The official index classifies distance three as `exact`. The local bilayer geometric score is **0.035982081**.

**[CI passed](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52709866503).** The [official receipt](evidence/official-receipt.json) records 4,416,000 fast RIS trials and 50,000 orbit-fold trials with no refutation. The verifier classified the entry as advancing the bilayer CSS frontier. The receipt flags sampling depth. The analytic distance proof is independent of trial count. Literature priority remains unverified.

This design encodes 25 logical qubits in 37 physical qubits. Compared with the [36-qubit entry](../36-24-3/README.md), one additional physical qubit gives one additional logical qubit at distance three, keeping twelve checks of weight fourteen. The [proof](proof.md) establishes three sharp bounds for the selected code.

- Binary CSS codes with at most 37 physical qubits, at least 25 logical qubits and distance at least three require a check of weight at least **14**, allowing degeneracy.
- With this cap, the independent checks require **168** incidences. Their columns consist of all singleton and pair labels on six rows and sixteen triples on each side.
- At least **274** physical weight-three logical Paulis occur up to phase, excluding stabilizers. The selected matrices have two disjoint families of 137 zero-XOR triples.

![Two-layer layout and annotated check matrices](figures/layout.png)

## Selecting the code

Among 75 balanced sets of labels, 30 attain the minimum. We used one with twelve three-element orbits and a fixed column under simultaneous rotation of two groups of three rows. Four streams of 1,800 permutations yielded 869,529 commuting assignments including repeats. Of these, 252,246 reached 274 weight-three logicals. We maximized the number of correctable doubles $B_2$ and broke ties by minimizing the weight-four count $L_4$. The winner corrects **2,704 of 5,994**. An alternative has nine fewer weight-four logicals and fifteen more projected edges at the cost of three correctable doubles. These secondary records are sample results. [Full weight spectra](data/spectra.json) count physical representatives up to phase.

## Layout and decoding

Here $r$ is the maximum projected check diameter and $g=kd^2/(nr^4)$ is the local bilayer score. We count nearest-neighbor edges separately for each projected check. Failure probabilities assume independent depolarizing noise with $p=0.01$ and perfect readout.

| Design | $L_3$ | $L_4$ | $B_2$ | $r$ | Local $g$ | Edges | Failure |
|---|---:|---:|---:|---:|---:|---:|---:|
| [Initial](data/initial.json) | 280 | 2,581 | 2,626 | 4.00001800 | 0.023753795 | 197 | 3.23172447% |
| [Connected](data/connected.json) | 280 | 2,581 | 2,626 | 3.60556750 | 0.035982081 | 244 | 3.23172447% |
| [Ordinary start](data/recovery.json) | 274 | 2,545 | 2,704 | 3.60556750 | 0.035982081 | 262 | 3.17096428% |
| [Fewest weight-four logicals](data/dense.json) | 274 | 2,536 | 2,701 | 3.60556750 | 0.035982081 | 280 | 3.17330121% |
| [Corner start](data/before.json) | 274 | 2,545 | 2,704 | 3.60556750 | 0.035982081 | 253 | 3.17096428% |
| [Six decimals](data/precision.json) | 274 | 2,545 | 2,704 | 3.60555175 | 0.035982710 | 265 | 3.17096428% |
| [Selected](data/selected.json) | **274** | 2,545 | **2,704** | 3.60556750 | **0.035982081** | **265** | **3.17096428%** |

### Assign the six corners first

On the 19-site triangular hexagon only the three pairs of opposite corners are farther apart than $\sqrt{13}$. If qubits at opposite ends share no check, every check meets the target diameter. We left the single vacancy at a corner and assigned compatible blocks to each opposite pair. We then filled the other sites randomly and refined by swaps and three-cycles.

For the selected matching, 5 of 91 ordinary runs and 66 of 72 corner-initialized runs met the target. The runs used different step counts and annealing temperatures. The best refined edge counts were 262 and 265 respectively. In both designs all twelve projected checks remain connected after any single edge deletion. The extra routing cost is zero.

The preliminary comparison included 420 bilayer placements. None of the 42 preliminary or 24 additional single-layer controls met diameter four. For the fixed checks on 19 unit triangular sites at capacity two, the selected indices attain the ideal diameter bound $\sqrt{13}$. The six-decimal basis loses unit spacing at five decimals. The selected coordinates maintain spacing at all precisions from 3 through 10 decimals. Keep ten to reproduce the routing graph. Continuous layout optimality remains open.

## Reproduction

The [seven recovery tables](data/decoder-tables.json) use index $H_Xv+64H_Zu$ for the X and Z masks correcting an error $X^u Z^v$, with row zero in the low bit on each side. Choose a minimum-weight representative, breaking ties by lexicographic support order and then X, Y, Z. Multiplying each recovery by all 4,096 stabilizers gives the successes $a_j$ at weight $j$. For ideal operations and readout the failure probability is

$$P_{\rm fail}=1-\sum_{j=0}^{37}a_j(p/3)^j(1-p)^{37-j}.$$

Run the following commands in this folder with assertions enabled. The first two require only the standard library. The [replay](scripts/search/replay.py) reconstructs all seven archived designs from their seeds and regenerates the selected basis. The optional `--full` run repeats all four matching streams and the 91 versus 72 layout comparison, skipping other exploratory placements. Tested with Python 3.13.18, NumPy 2.4.6 and Numba 0.68.1. Plotting requires Matplotlib.

```sh
python -B scripts/check.py
python -B scripts/decoder.py
python -B scripts/search/replay.py
python -B scripts/search/replay.py --full
python -B figures/plot.py
```

One million trials on each side found weight-three witnesses. The [HiGHS certificate](evidence/submission-cert.json) and [independent SAT record](evidence/sat.json) exclude lighter logicals. GPT-6 in Codex assisted with research, programming and writing.
