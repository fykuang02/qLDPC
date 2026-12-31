# Bilayer CSS code [[51,39,3]]

[中文](README.zh-CN.md) · [Collection](../../README.md) · [Proofs](proof.md) · [Matrices and coordinates](evidence/submission.json) · [Submission note](evidence/submission-note.md)

Feng-Yuan Kuang · Huazhong University of Science and Technology · [@fykuang02](https://github.com/fykuang02) · Solver

**Competition record**  The [submitted file](https://github.com/unitaryfoundation/qldpc-challenge/blob/2193878cd2f5648011032149d3ee3ecfb8263701/codes/51-39-3.json) matches this archive. PR [#19716](https://github.com/unitaryfoundation/qldpc-challenge/pull/19716) was merged. The [merged file](https://github.com/unitaryfoundation/qldpc-challenge/blob/0644d07e21f6f336234e0e88742b3060b674c391/codes/51-39-3.json) matches the submission. The [official listing](https://qecchallenge.com/codes/51-39-3.html) shows **g = 0.0191** and r = 4.3589. The official index classifies distance three as `exact`. The local bilayer geometric score is **0.019063935**.

**[CI passed](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52971617021).** The [official receipt](evidence/official-receipt.json) records 4,668,000 fast RIS trials with no refutation. The orbit-fold trial count was 0. The verifier classified the entry as advancing the bilayer CSS frontier. The analytic distance proof is independent of trial count. Literature priority remains unverified.

This design encodes 39 logical qubits in 51 physical qubits. The [50-qubit code](../50-38-3/README.md) already occupies 25 sites twice each. This code adds a singly occupied site and rebuilds both label sets and their pairing. It keeps the same six independent checks per side.

- In binary CSS codes with $n\le51,k\ge39,d\ge3$, maximum check weight is at least **23**. At this cap the minimum number of weight-three logical Pauli errors is **682**. The submitted design attains both bounds.
- Under both minima we prove $L_4\ge9341$ and $B_2\le3930$. The selected matrix has **9,584** weight-four logicals and corrects **3,766** double errors while preserving every single correction. Optimality on either of these secondary measures remains open.
- The ideal squared check diameter is **19**, the smallest possible on the 68 triangular patches tested with this occupancy pattern. All twelve projected checks are connected by nearest neighbors without bridges. This does not establish continuous layout optimality.

![Bilayer layout and check matrices](figures/layout.png)

## Design comparison

$L_3,L_4$ count physical Pauli errors that act as nontrivial logicals, up to phase. $B_2$ counts the correctable doubles out of 11,475. The local geometry score is $g=kd^2/(nr^4)$ with $r$ the largest projected check diameter. Edge counts sum over checks after merging coincident sites. Failure probabilities use independent 1% depolarizing noise with ideal operations and readout.

| Design | $L_3$ | $L_4$ | $B_2$ | Diameter $r$ | Local $g$ | Edges | Failure |
|---|---:|---:|---:|---:|---:|---:|---:|
| [Initial control](data/initial.json) | 684 | 9,623 | 3,696 | 5.19620386 | 0.009440440 | 338 | 6.73887271% |
| [Connected control](data/connected.json) | 684 | 9,623 | 3,696 | 4.58262106 | 0.015605625 | 451 | 6.73887271% |
| [Recovery priority](data/recovery.json) | 682 | 9,582 | 3,784 | 4.58262106 | 0.015605625 | 446 | 6.67932022% |
| [Low-weight-four symmetric match](data/dense.json) | 682 | 9,577 | 3,708 | 4.58262106 | 0.015605625 | 448 | 6.73075192% |
| [Start of selected path](data/outer.json) | 685 | 9,607 | 3,700 | 4.35894210 | 0.019063935 | 462 | 6.73616578% |
| [Low-weight-four compact alternative](data/compact.json) | 682 | 9,557 | 3,743 | 4.35894166 | 0.019063942 | 438 | 6.70706627% |
| [More nearest edges](data/edges.json) | 682 | 9,601 | 3,765 | 4.35894210 | 0.019063935 | 471 | 6.69217814% |
| [Wider layout, same checks](data/before.json) | 682 | 9,584 | 3,766 | 4.58262106 | 0.015605625 | 467 | 6.69150141% |
| [Six decimals](data/precision.json) | 682 | 9,584 | 3,766 | 4.35889951 | 0.019064680 | 454 | 6.69150141% |
| [Selected](data/selected.json) | 682 | 9,584 | 3,766 | 4.35894210 | 0.019063935 | 454 | 6.69150141% |

The [recovery alternative](data/recovery.json) corrects 18 more double errors than the selected matrix, but its best archived diameter is about 4.58. At ideal squared diameter 19, [another candidate](data/compact.json) has 27 fewer weight-four logicals and corrects 23 fewer doubles. The [high-edge design](data/edges.json) adds 17 nearest-neighbor edges and gives up one double correction. I prioritized the two proven minima, the compact diameter and bridge-free connectivity, then double recovery. The exact failure probabilities for the initial control and selected design are 6.73887271% and 6.69150141%.

The [wider layout](data/before.json) and selected design have identical checks. Reducing the ideal squared diameter from 21 to 19 improves geometry by **22.16%**. Both have zero extra routing hops. Of 64 preplaced starts and three further refinements, all achieved the target diameter without bridges. The selected placement used seed 518043, 21,500 proposed moves and local descent.

The [six-decimal version](data/precision.json) improves the score by about 0.0039%, but rounding it to five places reduces the minimum spacing to 0.99999421. Our selected coordinates pass unit spacing at three through ten decimals. Retain all ten for routing. For lattice row vector $(i,j)$, the actual coordinates are

$$10^{-10}\left((i,j)\begin{pmatrix}9497904826&3129182630\\2039000763&9790018177\end{pmatrix}+(788380,1867420)\right).$$

## Search and checks

1. [Column enumeration](scripts/search/classes.py) finds 450 minimizing sets in three classes among 8,317 sets at row cap 23. Disjoint families of 341 triples per side remove all mixed weight-three logical errors.
2. [Symmetric matching](scripts/search/pair.py) uses the involution interchanging the high and low three bits. Ten streams of 6,500 permutations give 1,835,008 commuting orientations, 1,636 at the minimum triple count. The best double count rises from 3,720 to 3,784 after pair exchanges with no diameter constraint.
3. [Patch screening](scripts/search/patches.py) enumerates tied choices among the 26 nearest sites to a grid of centers. For squared diameter 16, 91 shape and singleton choices survive a counting test. [Single-side SAT](scripts/search/anyshape.py) excludes all 91. At squared diameter 19 the [stored assignments](scripts/search/shapes.json) cover eight placement choices and the three column classes.
4. [Constrained matching](scripts/search/match.py) tests 24 streams of 900,000 samples with seeds 513300 through 513323. For each sample, solve 36 binary equations for 25 orientation bits. We found 10,763 commuting matchings and retained 168 starts. [Mixed exchanges](scripts/search/mixed.py) transpose two, three or four disjoint column pairs simultaneously. A common difference on one side and zero XOR of the other differences preserve commutation. The best double counts across five rounds were 3,740, 3,752, 3,757, 3,765 and 3,766.
5. The selected path starts at seed 513321, zero-based sample 538118, word 9407119. The 126 two-pair, 155 three-pair and 32 four-pair steps changed $(L_3,L_4,B_2)$ from $(685,9607,3700)$ to $(682,9584,3766)$. The independent weight-four decomposition gives $8196+842+479+67=9584$.

The [weight enumerators](data/spectra.json) come from the stabilizer spectrum. The [ten decoder tables](data/decoder-tables.json) use syndrome $H_X v+64 H_Z u$ for $X^u Z^v$, with row zero as the low bit on each side. Ties use lexicographic support order followed by X, Y, Z. Multiplying each recovery by all 4,096 stabilizers gives the successful errors. If $a_j$ is their count at weight $j$, then

$$P_{\rm fail}=1-\sum_{j=0}^{51}a_j(p/3)^j(1-p)^{51-j}.$$

## Reproduction

Run from this directory with assertions enabled. The first two commands use only the standard library. The default replay rebuilds the ten placements and checks the exchange paths alongside the independent checker. The full run repeats the single-side exclusions, matching and exchange rounds from the stored starting assignments. Exploratory annealing runs outside the archived paths are omitted. Tested with Python 3.13.18, NumPy 2.4.6 and Numba 0.68.1. Full replay also needs python-sat. Plotting needs Matplotlib.

```sh
python -B scripts/check.py
python -B scripts/decoder.py
python -B scripts/search/replay.py
python -B scripts/search/replay.py --full
python -B figures/plot.py
```

The witnesses survived 2,100,000 trials per side. The [HiGHS certificate](evidence/submission-cert.json) and [SAT result](evidence/sat.json) confirm distance three on both sides. GPT-6 in Codex assisted with research, code and writing.
