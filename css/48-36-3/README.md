# [[48,36,3]] bilayer CSS code

[中文](README.zh-CN.md) · [Collection](../../README.md) · [Proof and enumeration](proof.md) · [Checks and coordinates](evidence/submission.json) · [Submission note](evidence/submission-note.md)

Feng-Yuan Kuang · Huazhong University of Science and Technology · [@fykuang02](https://github.com/fykuang02) · Solver

**Competition record**  The [submitted file](https://github.com/unitaryfoundation/qldpc-challenge/blob/38db17ab6754386008eb5a63fbf593cd11ee99bb/codes/48-36-3.json) matches this archive. PR [#19488](https://github.com/unitaryfoundation/qldpc-challenge/pull/19488) was merged. The [merged file](https://github.com/unitaryfoundation/qldpc-challenge/blob/624c4c3ee3d4ddae7c68ae098d42e4b4293fc814/codes/48-36-3.json) matches the submission. The [official listing](https://qecchallenge.com/codes/48-36-3.html) shows **g = 0.0264** and r = 4.0. The official index classifies distance three as `exact`. The local bilayer geometric score is **0.026366365**.

**[CI passed](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52831874269).** The [official receipt](evidence/official-receipt.json) records 4,614,000 fast RIS trials with no refutation. The orbit-fold trial count was 0. The verifier classified the entry as advancing the bilayer CSS frontier. The analytic distance proof is independent of trial count. Literature priority remains unverified.

This design encodes 36 logical qubits in 48 physical qubits. It fills the last free position of the [47-qubit layout](../47-35-3/README.md) while retaining 24 sites and an ideal maximum check diameter of four. Appending a nonzero column to each old matrix would break commutation. We changed the column sets and their pairing across sites.

- For binary CSS codes with $n\le48,k\ge36,d\ge3$, the maximum check weight is at least **21**. At this cap there are at least **566** weight-three logical errors. The selected design attains both bounds.
- On 24 doubly occupied sites of the unit triangular lattice, the largest check diameter is at least **4**. The selected lattice indices attain four. Every check stays connected after removal of any one nearest-neighbor edge. The decimal coordinates have a small spacing margin.
- The selected design recovers **3,641** double errors, the best observed under these conditions. Global optimality for recovery or continuous placement remains open.

![Bilayer layout and both check matrices](figures/layout.png)

## Choosing the layout

$L_3$ and $L_4$ count physical logical errors up to phase, excluding stabilizers. $B_2$ counts correctable doubles among 10,152 two-qubit Pauli errors under minimum-weight recovery. The bilayer score is $g=kd^2/(nr^4)$ for maximum projected check diameter $r$. Edge counts sum the nearest-neighbor edges across all checks after merging coincident sites in each check. Failure probabilities assume independent depolarization at 1% physical error probability and ideal operations and readout.

| Version | $L_3$ | $L_4$ | $B_2$ | Diameter $r$ | Local $g$ | Edges | Failure |
|---|---:|---:|---:|---:|---:|---:|---:|
| [Initial control](data/initial.json) | 571 | 7,523 | 3,541 | 5.00003900 | 0.010799663 | 314 | 5.86279480% |
| [Symmetric pairing by recovery](data/recovery.json) | 566 | 7,482 | 3,599 | 4.58261144 | 0.015305645 | 422 | 5.82234283% |
| [Symmetric pairing by weight four](data/dense.json) | 566 | 7,446 | 3,567 | 4.58261144 | 0.015305645 | 387 | 5.84466116% |
| [Compact before exchanges](data/outer.json) | 566 | 7,538 | 3,548 | 4.00003120 | 0.026366365 | 437 | 5.85791267% |
| [Compact with fewer weight-four errors](data/compact.json) | 566 | 7,447 | 3,629 | 4.00003120 | 0.026366365 | 439 | 5.80141940% |
| [Runner-up by recovery](data/edges.json) | 566 | 7,472 | 3,636 | 4.00003120 | 0.026366365 | 444 | 5.79653726% |
| [Wide with selected checks](data/before.json) | 566 | 7,475 | 3,641 | 4.58261144 | 0.015305645 | 427 | 5.79305003% |
| [Compact control with selected checks](data/connected.json) | 566 | 7,475 | 3,641 | 4.00003120 | 0.026366365 | 439 | 5.79305003% |
| [Six decimals](data/precision.json) | 566 | 7,475 | 3,641 | 4.00000052 | 0.026367174 | 445 | 5.79305003% |
| [Selected](data/selected.json) | 566 | 7,475 | 3,641 | 4.00003120 | 0.026366365 | 445 | 5.79305003% |

## Why this version

We first minimize the maximum check weight and the weight-three count. At ideal diameter four we prefer more double recoveries, then fewer weight-four errors and better connectivity. The [compact alternative](data/compact.json) has 28 fewer weight-four errors but recovers 12 fewer doubles. Failure probability falls from 5.86279480% in the initial control to 5.79305003% in the selection. Every nonidentity stabilizer weighs at least 17, so two distinct double errors of equal syndrome cannot share a successful recovery.

The [wide layout](data/before.json) and [selection](data/selected.json) use identical checks. The geometric score rises by **72.27%**. Each of the twelve checks is connected by nearest-neighbor links, with zero extra routing hops, 445 edges summed over checks and no bridges.

The six-decimal version scores about 0.0031% higher. Rounding it to five places would lower the minimum separation to 0.99999421. The selection preserves unit spacing at three through ten decimal places, with the smallest margin at five. Use all ten for routing. From a lattice index $(i,j)$ the selected position is

$$10^{-10}\left((i,j)\begin{pmatrix}9497880614&3129189009\\2038983132&9790000398\end{pmatrix}+(257251,-1915935)\right).$$

## From columns to layout

The [proof](proof.md) identifies 90 minimizers among 19,025 allowable sets, all equivalent by row permutation. Each side has 283 zero-XOR triples and 3,196 quadruples. The triple families have no common support, excluding extra YYY errors. The proof also decomposes the weight-four count.

1. [Symmetric pairing](scripts/search/pair.py) swaps the two three-bit halves, partitioning the labels into 22 pairs and four fixed points. Ten streams 483003–483006, 483020–483022 and 483030–483032 tried 8,000 permutations each, enumerating all commuting orientation words. Of 1,179,648 records, 14,012 attained 566. The best recovered 3,599 doubles.
2. [Compact matching](scripts/search/match.py) used two of 70 patches. Sites farther apart than four cannot share any row on either side. A feasibility solver provided the [initial labels](scripts/search/shapes.py). Each stream built 256 valid orders. For each pairing we drew two orders and shuffled the interior positions of the second. Swapping the Z labels at one site changes the commutation matrix by the outer product of the two column differences. Solving 36 binary equations gives the allowed settings of 24 orientation bits. Streams 483211–483220 tried two million pairings each. Of 4,804 matches, one already attained 566.
3. Starting from twelve matches per stream, we swapped disjoint pairs with the same difference on one side and zero total difference on the other. Two rounds of [two-pair moves](scripts/search/exchange.py) and two rounds of [three-pair moves](scripts/search/six.py) reached 3,610, 3,625, 3,633 and 3,641 recoveries. Further two-pair and [four-pair moves](scripts/search/eight.py) gave no improvement.
4. The selected path began at zero-based sample 696731 of stream 483218, orientation word 3368417. Sixty two-pair moves and 104 three-pair moves took $(L_3,L_4,B_2)$ from $(570,7526,3559)$ to $(566,7475,3641)$.

The table compares the fraction of starts reaching ideal diameter four in each batch.

| Start | 490000 | 495000 | 496000 |
|---|---:|---:|---:|
| Random | 3/24 | 10/48 | 10/48 |
| Preplaced with penalty 250 | 24/24 | 48/48 | 48/48 |
| Preplaced with penalty 15,000 | 24/24 | 48/48 | 48/48 |

The selected layout used seeds 496031, 496301 and 489059 for 18,000, 23,000 and 31,000 proposals, with local descent.

## Checks and reproduction

The [weight spectra](data/spectra.json) follow from the stabilizer weight distributions. The [ten recovery tables](data/decoder-tables.json) use syndrome index $H_Xv+64H_Zu$ for $X^uZ^v$, with row zero as the low bit on each side. Ties use support order followed by letter order X, Y, Z. Each syndrome leader times the 4,096 stabilizers gives all successful errors in that syndrome. For successful counts $a_j$ by weight, the failure probability is

$$P_{\rm fail}=1-\sum_{j=0}^{48}a_j(p/3)^j(1-p)^{48-j}.$$

Run the following from this directory with assertions enabled. The first two checks use only the standard library. The replay script rebuilds the ten archived examples. With `--full` it repeats all 20 matching streams, six batches of grouped exchanges, the 70 candidate shapes and the three layout comparisons for the selected matrices, omitting other exploratory layouts. Tested with Python 3.13.18, NumPy 2.4.6 and Numba 0.68.1. The plot requires Matplotlib.

```sh
python -B scripts/check.py
python -B scripts/decoder.py
python -B scripts/search/replay.py
python -B scripts/search/replay.py --full
python -B figures/plot.py
```

The challenge surrogate ran 2.1 million trials per side. Both the [HiGHS certificate](evidence/submission-cert.json) and the [separate SAT result](evidence/sat.json) confirm distance three on each side. GPT-6 in Codex assisted with research, programming and writing.
