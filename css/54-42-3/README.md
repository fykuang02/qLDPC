# Bilayer CSS code [[54,42,3]]

[中文](README.zh-CN.md) · [Collection](../../README.md) · [Proofs](proof.md) · [Matrices and coordinates](evidence/submission.json) · [Submission note](evidence/submission-note.md)

Feng-Yuan Kuang · Huazhong University of Science and Technology · [@fykuang02](https://github.com/fykuang02) · Solver

**Competition record**  The [submitted file](https://github.com/unitaryfoundation/qldpc-challenge/blob/7d1a3127285691dd6d6f1fa116e8d1ef57a8cbd6/codes/54-42-3.json) matches this archive. PR [#19740](https://github.com/unitaryfoundation/qldpc-challenge/pull/19740) was merged. The [merged file](https://github.com/unitaryfoundation/qldpc-challenge/blob/943f5812da0049c4ef0adf8b047b47f7812bc517/codes/54-42-3.json) matches the submission. The [official listing](https://qecchallenge.com/codes/54-42-3.html) shows **g = 0.0194** and r = 4.3589. The official index classifies distance three as `exact`. The local bilayer geometric score is **0.019389822**.

**[CI passed](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/53008731067).** The [official receipt](evidence/official-receipt.json) records 4,722,000 fast RIS trials with no refutation. The orbit-fold trial count was 0. The verifier classified the entry as advancing the bilayer CSS frontier. The analytic distance proof is independent of trial count. Literature priority remains unverified.

This design encodes 42 logical qubits in 54 physical qubits. We filled the last site of the [53-qubit code](../53-41-3/README.md) on both layers and kept the ideal check diameter. Both column sets and the matching were rebuilt. The maximum check weight rises from 24 to 25, a necessary cost in this parameter range.

- For binary CSS codes with $n\le54,k\ge42,d\ge3$ the minimum maximum check weight is **25**. At this cap $L_3$ is at least **812**. The submitted code attains both bounds.
- At both minima we prove $L_4\ge11905$ and $B_2\le3933$. Using type B on either side raises the first bound to 11,906. The selected matrix has **12,176** weight-four logicals and corrects **3,849** doubles while preserving all single corrections. These secondary measures remain open.
- The ideal squared diameter is **19**, minimal for the 53 sampled triangular patches. All twelve projected checks are connected by nearest neighbors without bridges. The continuous optimum remains open.

![Bilayer layout and check matrices](figures/layout.png)

## Design comparison

$L_3,L_4$ count physical Pauli errors that act as nontrivial logicals, up to phase. $B_2$ counts the correctable doubles out of 12,879. The local geometry score is $g=kd^2/(nr^4)$ with $r$ the largest projected check diameter. Edge counts sum over checks after merging coincident sites. Failure probabilities use independent 1% depolarizing noise with ideal operations and readout.

| Design | $L_3$ | $L_4$ | $B_2$ | Diameter $r$ | Local $g$ | Edges | Bridges | Failure |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| [Initial control](data/initial.json) | 823 | 12,122 | 3,786 | 5.29155448 | 0.008928221 | 377 | 16 | 7.68863408% |
| [Connected control](data/connected.json) | 823 | 12,122 | 3,786 | 5.29155448 | 0.008928221 | 469 | 1 | 7.68863408% |
| [Symmetric recovery leader](data/recovery.json) | 812 | 12,173 | 3,816 | 5.19620335 | 0.009601818 | 473 | 0 | 7.66893508% |
| [Symmetric low-weight-four control](data/dense.json) | 812 | 12,137 | 3,798 | 5.29155448 | 0.008928221 | 459 | 0 | 7.68075448% |
| [Start of selected path](data/outer.json) | 815 | 12,225 | 3,804 | 4.35894166 | 0.019389822 | 473 | 1 | 7.67681468% |
| [Low-weight-four alternative](data/compact.json) | 812 | 12,134 | 3,833 | 4.35894166 | 0.019389822 | 474 | 0 | 7.65777232% |
| [One-bridge alternative](data/edges.json) | 812 | 12,165 | 3,849 | 4.35894166 | 0.019389822 | 476 | 1 | 7.64726619% |
| [Same checks, free placement](data/before.json) | 812 | 12,176 | 3,849 | 4.58262060 | 0.015872394 | 491 | 0 | 7.64726619% |
| [Six decimals](data/precision.json) | 812 | 12,176 | 3,849 | 4.35889951 | 0.019390572 | 481 | 0 | 7.64726619% |
| [Selected](data/selected.json) | 812 | 12,176 | 3,849 | 4.35894166 | 0.019389822 | 481 | 0 | 7.64726619% |

The [one-bridge version](data/edges.json) has 11 fewer weight-four logicals with the same double recovery. Its best compact layout in this search still had one nearest-neighbor edge whose loss would disconnect a check. The [lower weight-four version](data/compact.json) has 42 fewer weight-four logicals than the selected design and corrects 16 fewer doubles. I prioritized the two proven minima, compact diameter, bridge-free connectivity and double recovery in that order. The exact decoder failure rates at 1% noise for the [start of this path](data/outer.json) and the selected design are 7.67681468% and 7.64726619%.

The [free placement control](data/before.json) uses the same matrices. Compared with this control, preplacing the perimeter reduced the squared lattice diameter from 21 to 19 and raised the geometric score by **22.16%**. Both layouts have zero extra routing hops. All 89 trials including refinements on the selected matrix with the perimeter start met the diameter and bridge criteria. The chosen route used seed 548027 for 21,500 proposals followed by seed 548051 for 28,500 refinement proposals and local descent.

The [six-decimal version](data/precision.json) improves the score by about 0.00387%, but rounding it to five places reduces the minimum spacing to 0.99999421. Our selected coordinates pass unit spacing at three through ten decimals. Retain all ten for routing. For lattice row vector $(i,j)$, the actual coordinates are

$$10^{-10}\left((i,j)\begin{pmatrix}9497914970&3129148645\\2039035266&9790009969\end{pmatrix}+(827799,1960791)\right).$$

## Search and checks

1. [Column enumeration](scripts/search/classes.py) gives 925 labeled sets. The minimum of 406 zero-sum triples occurs for 75 sets in two classes of sizes 15 and 60. Both sides here use the larger class. Disjoint families remove all mixed weight-three logical errors.
2. [Symmetric matching](scripts/search/pair.py) exchanges the high and low three bits. Ten streams of 1,800 permutations yielded 2,031,616 commuting orientations. Of these 8,504 attained the triple minimum, with up to 3,816 correctable doubles.
3. [Patch screening](scripts/search/patches.py) considers the 27 nearest sites around each sampled center, including ties. Counting disjoint bits excludes squared diameter 16 on every sampled patch. At squared diameter 19, [SAT assignments](scripts/search/assign54.py) for all three label choices were [saved](scripts/search/shapes.json) on five of the eight shapes tried.
4. [Constrained matching](scripts/search/match.py) used 15 streams of 1,250,000 samples with seeds 543300 to 543314. Solving 36 binary equations for 27 orientation bits produced 37,565 commuting matchings. We retained 150 starts. [Mixed exchanges](scripts/search/mixed.py) transpose two, three or four disjoint column pairs at once. A common difference on one side and zero XOR of the other differences preserve commutation. Best double counts across five rounds were 3,832, 3,843, 3,846, 3,847 and 3,849.
5. [Further exchanges](scripts/search/expand.py) from four leading states provided additional choices for the bridge-free layout. The chosen path starts at seed 543308, zero-based sample 633231 and orientation word 120893170. Its 97 two-pair, 114 three-pair and 13 four-pair moves changed $(L_3,L_4,B_2)$ from $(815,12225,3804)$ to $(812,12176,3849)$.

The [weight enumerators](data/spectra.json) come from the stabilizer spectrum. The [ten decoder tables](data/decoder-tables.json) use syndrome $H_X v+64 H_Z u$ for $X^u Z^v$, with row zero as the low bit on each side. Ties use lexicographic support order followed by X, Y, Z. Multiplying each recovery by all 4,096 stabilizers gives the successful errors. If $a_j$ is their count at weight $j$, then

$$P_{\rm fail}=1-\sum_{j=0}^{54}a_j(p/3)^j(1-p)^{54-j}.$$

## Reproduction

Run from this directory with assertions enabled. The first two commands use only the standard library. The default replay rebuilds the ten placements and checks the exchange paths alongside the independent checker. The full run recreates the starting assignments and repeats patch screening, matching and exchange rounds. Exploratory annealing runs outside the archived paths are omitted. Tested with Python 3.13.18, NumPy 2.4.6 and Numba 0.68.1. Full replay also needs python-sat. Plotting needs Matplotlib.

```sh
python -B scripts/check.py
python -B scripts/decoder.py
python -B scripts/search/replay.py
python -B scripts/search/replay.py --full
python -B figures/plot.py
```

The witnesses survived 2,100,000 trials per side. The [HiGHS certificate](evidence/submission-cert.json) and [SAT result](evidence/sat.json) confirm distance three on both sides. GPT-6 in Codex assisted with research, code and writing.
