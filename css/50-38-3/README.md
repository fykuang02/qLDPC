# [[50,38,3]] bilayer CSS code

[中文](README.zh-CN.md) · [Collection](../../README.md) · [Proof and enumeration](proof.md) · [Checks and coordinates](evidence/submission.json) · [Submission note](evidence/submission-note.md)

Feng-Yuan Kuang · Huazhong University of Science and Technology · [@fykuang02](https://github.com/fykuang02) · Solver

**Competition record**  The [submitted file](https://github.com/unitaryfoundation/qldpc-challenge/blob/01608b86a74d3f46cad89ada2992ee6b0debbad9/codes/50-38-3.json) matches this archive. PR [#19684](https://github.com/unitaryfoundation/qldpc-challenge/pull/19684) was merged. The [merged file](https://github.com/unitaryfoundation/qldpc-challenge/blob/1f34be5c287cae16bdb8a9fbd95f6af63360b445/codes/50-38-3.json) matches the submission. The [official listing](https://qecchallenge.com/codes/50-38-3.html) shows **g = 0.0267** and r = 4.0. The official index classifies distance three as `exact`. The local bilayer geometric score is **0.026717906**.

**[CI passed](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52950024644).** The [official receipt](evidence/official-receipt.json) records 4,650,000 fast RIS trials with no refutation. The orbit-fold trial count was 0. The verifier classified the entry as advancing the bilayer CSS frontier. The analytic distance proof is independent of trial count. Literature priority remains unverified.

This design encodes 38 logical qubits in 50 physical qubits. The [49-qubit code](../49-37-3/README.md) used 25 sites and two layers. We keep those limits and fill every site. Changing the six-bit labels and their pairing keeps maximum check weight 22 and ideal diameter four.

- For binary CSS codes with $n\le50,k\ge38,d\ge3$, maximum check weight is at least **22**. With this cap, at least **648** logical errors have weight three. This design attains both bounds.
- Attaining both minima forces at least **8,656** logical errors of weight four. This version has 8,977. A decoder preserving all singles can correct at most 3,885 doubles. This version corrects **3,641**.
- The ideal diameter attains the lower bound on 25 double sites of the unit triangular lattice. Among the designs here with minimum triple count and diameter four, this version had the most double recoveries. Global optimality of double recovery, the weight-four count and continuous geometry remains open.

![Bilayer layout and both check matrices](figures/layout.png)

## Choosing the layout

$L_3$ and $L_4$ count physical logical errors up to phase, excluding stabilizers. $B_2$ counts correctable doubles among 11,025 two-qubit Pauli errors under minimum-weight recovery. The bilayer score is $g=kd^2/(nr^4)$ for maximum projected check diameter $r$. Edge counts sum the nearest-neighbor edges across all checks after merging coincident sites in each check. Failure probabilities assume independent depolarization at 1% physical error probability and ideal operations and readout.

| Version | $L_3$ | $L_4$ | $B_2$ | Diameter $r$ | Local $g$ | Edges | Failure |
|---|---:|---:|---:|---:|---:|---:|---:|
| [Initial control](data/initial.json) | 653 | 8,904 | 3,603 | 5.29154442 | 0.008724214 | 305 | 6.47152331% |
| [Symmetric pairing by recovery](data/recovery.json) | 648 | 8,822 | 3,661 | 5.29154442 | 0.008724214 | 346 | 6.43187634% |
| [Symmetric pairing by weight four](data/dense.json) | 648 | 8,816 | 3,626 | 5.29154442 | 0.008724214 | 373 | 6.45580124% |
| [Compact control without exchanges](data/outer.json) | 653 | 9,025 | 3,591 | 4.00003160 | 0.026717906 | 364 | 6.47972614% |
| [Compact with fewer weight-four errors](data/compact.json) | 648 | 8,969 | 3,623 | 4.00003160 | 0.026717906 | 369 | 6.45785194% |
| [Compact with more edges](data/edges.json) | 648 | 8,980 | 3,634 | 4.00003160 | 0.026717906 | 371 | 6.45033269% |
| [Wide without bridges](data/before.json) | 648 | 8,977 | 3,641 | 4.58261190 | 0.015509714 | 374 | 6.44554771% |
| [Compact control with selected checks](data/connected.json) | 648 | 8,977 | 3,641 | 4.00003160 | 0.026717906 | 367 | 6.44554771% |
| [Six decimals](data/precision.json) | 648 | 8,977 | 3,641 | 4.00000052 | 0.026718736 | 369 | 6.44554771% |
| [Selected](data/selected.json) | 648 | 8,977 | 3,641 | 4.00003160 | 0.026717906 | 369 | 6.44554771% |

## Why this version

We first enforce minimum maximum row weight and minimum weight-three count, then require ideal diameter four and nearest-neighbor connectivity on each check. Among these designs we prioritize double recovery. The [symmetric alternative](data/recovery.json) corrects 20 more doubles, with a diameter near 5.29 in the placement we found. The [compact alternative](data/compact.json) has eight fewer weight-four logicals and corrects 18 fewer doubles. The failure probabilities of the initial control and selected version are 6.47152331% and 6.44554771%.

The [wider placement](data/before.json) and [selected version](data/selected.json) use identical matrices. The latter raises geometric score by **72.27%**. All twelve checks connect through nearest neighbors with zero extra routing hops in both designs. The wider placement has no bridges. Of the 369 nearest-neighbor edges in the selected design, one is a bridge whose removal disconnects one projected check. For these fixed matrices, a [separate SAT test](scripts/search/resilient.py) rules out placements with diameter at most four and minimum degree two or more in every projected check on each of the nine patches tried. This conclusion is restricted to those nine ideal point sets.

The six-decimal basis scores about 0.0031% higher but rounding to five places reduces minimum spacing to 0.99999421. The selected design passes spacing tests at every precision from three through ten places. The smallest margin occurs at five. Keep all ten places for routing. A lattice row vector $(i,j)$ gives coordinates

$$10^{-10}\left((i,j)\begin{pmatrix}9497931910&3129036503\\2039140854&9789968569\end{pmatrix}+(346364,1042349)\right).$$

## From labels to placement

The [proof](proof.md) reduces column selection to two-regular graphs on six vertices. Of the 70 labelled graphs, 60 six-cycles give 324 zero-sum triples per side. The ten pairs of triangles give 326 each. Choosing a six-cycle on each side with disjoint index triple families rules out extra YYY errors.

1. [Symmetric matching](scripts/search/pair.py) swaps low and high three bits. Two labellings give 22 pairs plus six fixed points and 23 pairs plus four fixed points. Seeds 503003 through 503006, 503020 through 503022 and 503030 through 503032 tested 6,500 permutations each. Of 1,409,024 commuting matches, 10,010 attained 648.
2. [Patch enumeration](scripts/search/patches.py) used centers with both axial coordinates between zero and one in steps of 1/12. We took the 25 nearest sites and resolved all ties, giving 93 shapes. Sites at squared distance above 16 cannot share checks. If $t$ sites collectively occupy $b$ bits then $2t\le 2^b-1$, and all their common far neighbors must use the remaining bits. Applying this condition at $t=1,2,4,8$ left 14 shapes. A single-side feasibility search gave [initial label assignments](scripts/search/shapes.py) on nine. The selected patch, index 91, has 27 far pairs, 54 nearest-neighbor edges and 18 constrained sites.
3. [Constrained matching](scripts/search/match.py) draws two of 256 legal orders and shuffles the interior of the second. Reversing a Z pair adds the outer product of the two label differences to the commutator. Solving 36 binary equations enumerates settings of 25 reversal bits. Each stream tried two million pairings. Streams 503211 through 503222 on two patches gave 10,240 matches and 56 retained starts. Streams 503230 through 503247 on all nine gave 21,056 matches and 104 starts after filtering by sample.
4. Exchange disjoint pairs of Z columns with equal X differences and zero total XOR of Z differences, or apply the transposed condition. Separate batches of two-, three- and four-pair moves corrected up to 3,617 doubles at ideal diameter four. [Mixing these moves](scripts/search/mixed.py) gave 3,630, 3,638, 3,641 and 3,641 in four rounds with 160, 10, 6 and 4 starts. Their respective limits were 190, 2,000, 12,000 and 28,000 state expansions per start.
5. The selected path began at stream 503244, zero-based sample 584263, orientation word 26322231. The 28 two-pair, 29 three-pair and 11 four-pair moves took $(L_3,L_4,B_2)$ from $(657,8997,3594)$ to $(648,8977,3641)$.

These are counts reaching ideal diameter four before refinement with the selected matrices.

| Initial placement | 510000 | 515000 | 516000 |
|---|---:|---:|---:|
| Random | 2/24 | 3/48 | 6/48 |
| Preplaced, penalty 250 | 24/24 | 48/48 | 48/48 |
| Preplaced, penalty 15,000 | 24/24 | 48/48 | 48/48 |

Seeds 510010, 510105 and 509002 gave the selected placement with 18,000, 23,000 and 31,000 attempted moves respectively and local descent.

## Checks and reproduction

The [weight spectra](data/spectra.json) follow from the stabilizer weight distributions. The [ten recovery tables](data/decoder-tables.json) use syndrome index $H_Xv+64H_Zu$ for $X^uZ^v$, with row zero as the low bit on each side. Ties use support order followed by letter order X, Y, Z. Each syndrome leader times the 4,096 stabilizers gives all successful errors in that syndrome. For successful counts $a_j$ by weight, the failure probability is

$$P_{\rm fail}=1-\sum_{j=0}^{50}a_j(p/3)^j(1-p)^{50-j}.$$

Run the following from this directory with assertions enabled. The first two checks use only the standard library. The replay script rebuilds the ten archived examples. With `--full` it repeats all 40 matching streams, grouped and mixed pair moves, 93 patches and the three layout comparisons for the selected matrices, omitting other exploratory layouts. Tested with Python 3.13.18, NumPy 2.4.6 and Numba 0.68.1. The separate bridge test requires python-sat and the plot requires Matplotlib.

```sh
python -B scripts/check.py
python -B scripts/decoder.py
python -B scripts/search/replay.py
python -B scripts/search/replay.py --full
python -B scripts/search/resilient.py
python -B figures/plot.py
```

The challenge surrogate ran 2.1 million trials per side. Both the [HiGHS certificate](evidence/submission-cert.json) and the [separate SAT result](evidence/sat.json) confirm distance three on each side. GPT-6 in Codex assisted with research, programming and writing.
