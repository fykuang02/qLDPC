# Bilayer CSS code [[53,41,3]]

[中文](README.zh-CN.md) · [Collection](../../README.md) · [Proofs](proof.md) · [Matrices and coordinates](evidence/submission.json) · [Submission note](evidence/submission-note.md)

Feng-Yuan Kuang · Huazhong University of Science and Technology · [@fykuang02](https://github.com/fykuang02) · Solver

**Competition record**  The [submitted file](https://github.com/unitaryfoundation/qldpc-challenge/blob/d79aef73e444892b19407b64bb38812cd10714a5/codes/53-41-3.json) matches this archive. PR [#19731](https://github.com/unitaryfoundation/qldpc-challenge/pull/19731) was merged. The [merged file](https://github.com/unitaryfoundation/qldpc-challenge/blob/11365c3863fd98d786a5610cb34d0977c74e7dea/codes/53-41-3.json) matches the submission. The [official listing](https://qecchallenge.com/codes/53-41-3.html) shows **g = 0.0193** and r = 4.359. The official index classifies distance three as `exact`. The local bilayer geometric score is **0.019284947**.

**[CI passed](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52999582799).** The [official receipt](evidence/official-receipt.json) records 4,704,000 fast RIS trials with no refutation. The orbit-fold trial count was 0. The verifier classified the entry as advancing the bilayer CSS frontier. The analytic distance proof is independent of trial count. Literature priority remains unverified.

This design encodes 41 logical qubits in 53 physical qubits. The [previous code](../52-40-3/README.md) fills 26 sites on two layers. The new one uses 27 sites, one singly occupied. It preserves the maximum check weight and the ideal check diameter after rebuilding both column sets and their pairing.

- For binary CSS codes with $n\le53,k\ge41,d\ge3$ the minimum maximum check weight is **24**. At this cap $L_3$ is at least **770**. The submitted code attains both bounds.
- At both minima we prove $L_4\ge11063$ and $B_2\le3936$. The selected matrix has **11,258** weight-four logicals and corrects **3,816** doubles while preserving all single corrections. These secondary measures remain open.
- The ideal squared diameter is **19**, minimal for the 53 sampled triangular patches. All twelve projected checks are connected by nearest neighbors without bridges. The continuous optimum remains open.

![Bilayer layout and check matrices](figures/layout.png)

## Design comparison

$L_3,L_4$ count physical Pauli errors that act as nontrivial logicals, up to phase. $B_2$ counts the correctable doubles out of 12,402. The local geometry score is $g=kd^2/(nr^4)$ with $r$ the largest projected check diameter. Edge counts sum over checks after merging coincident sites. Failure probabilities use independent 1% depolarizing noise with ideal operations and readout.

| Design | $L_3$ | $L_4$ | $B_2$ | Diameter $r$ | Local $g$ | Edges | Bridges | Failure |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| [Initial control](data/initial.json) | 782 | 11,263 | 3,737 | 5.29157829 | 0.008879931 | 335 | 20 | 7.38165579% |
| [Connected control](data/connected.json) | 782 | 11,263 | 3,737 | 5.29157829 | 0.008879931 | 489 | 0 | 7.38165579% |
| [Symmetric recovery leader](data/recovery.json) | 770 | 11,287 | 3,792 | 5.29157829 | 0.008879931 | 470 | 1 | 7.34517617% |
| [Symmetric low-weight-four control](data/dense.json) | 770 | 11,232 | 3,779 | 5.19622673 | 0.009549885 | 447 | 1 | 7.35379863% |
| [Start of selected path](data/outer.json) | 770 | 11,343 | 3,747 | 4.35896128 | 0.019284947 | 475 | 0 | 7.37502314% |
| [Low-weight-four alternative](data/compact.json) | 770 | 11,219 | 3,790 | 4.35896128 | 0.019284947 | 465 | 0 | 7.34650270% |
| [One-bridge alternative](data/edges.json) | 770 | 11,244 | 3,816 | 4.35896128 | 0.019284947 | 473 | 1 | 7.32925779% |
| [Same checks, free placement](data/before.json) | 770 | 11,258 | 3,816 | 5.19622673 | 0.009549885 | 468 | 0 | 7.32925779% |
| [Six decimals](data/precision.json) | 770 | 11,258 | 3,816 | 4.35889951 | 0.019286040 | 473 | 0 | 7.32925779% |
| [Selected](data/selected.json) | 770 | 11,258 | 3,816 | 4.35896128 | 0.019284947 | 473 | 0 | 7.32925779% |

The [one-bridge version](data/edges.json) has 14 fewer weight-four logicals with the same double recovery. Its best compact layout in this search still had one nearest-neighbor edge whose loss would disconnect a check. The [lower weight-four version](data/compact.json) has 39 fewer weight-four logicals than the selected design and corrects 26 fewer doubles. I prioritized the two proven minima, compact diameter, bridge-free connectivity and double recovery in that order. The exact decoder failure rates at 1% noise for the [start of this path](data/outer.json) and the selected design are 7.37502314% and 7.32925779%.

The [free placement control](data/before.json) uses the same matrices. Compared with this control, preplacing the perimeter reduced the squared lattice diameter from 27 to 19 and raised the geometric score by **101.94%**. Both layouts have zero extra routing hops. All 89 trials including refinements on the selected matrix with the perimeter start met the diameter and bridge criteria. The chosen route used seed 543204 for 21,500 proposals followed by seed 543251 for 28,500 refinement proposals and local descent.

The [six-decimal version](data/precision.json) improves the score by about 0.0057%, but rounding it to five places reduces the minimum spacing to 0.99999421. Our selected coordinates pass unit spacing at three through ten decimals. Retain all ten for routing. For lattice row vector $(i,j)$, the actual coordinates are

$$10^{-10}\left((i,j)\begin{pmatrix}9498012322&3128996955\\2039215310&9790018434\end{pmatrix}+(981178,444901)\right).$$

## Search and checks

1. [Column enumeration](scripts/search/classes.py) gives 15 equivalent sets. Each side has 385 zero-sum triples. Disjoint families remove all mixed weight-three logical errors.
2. [Symmetric matching](scripts/search/pair.py) exchanges the high and low three bits. Ten streams of 1,800 permutations yielded 1,966,080 commuting orientations. Of these 16,570 attained the triple minimum, with up to 3,792 correctable doubles.
3. [Patch screening](scripts/search/patches.py) considers the 27 nearest sites around each sampled center, including ties. Two shape and singleton combinations survived a counting screen at squared diameter 16. [Single-side SAT](scripts/search/anyshape.py) excluded both. At squared diameter 19, the [stored assignments](scripts/search/shapes.json) cover eight shapes and three bit orders.
4. [Constrained matching](scripts/search/match.py) used 24 streams of 900,000 samples with seeds 533300 to 533323. Solving 36 binary equations for 26 orientation bits produced 21,243 commuting matchings. We retained 168 starts. [Mixed exchanges](scripts/search/mixed.py) transpose two, three or four disjoint column pairs at once. A common difference on one side and zero XOR of the other differences preserve commutation. Best double counts across five rounds were 3,793, 3,804, 3,809, 3,815 and 3,816.
5. [Further exchanges](scripts/search/expand.py) from four leading states provided additional choices for the bridge-free layout. The chosen path starts at seed 533321, zero-based sample 109002 and orientation word 65527658. Its 114 two-pair, 83 three-pair and 31 four-pair moves changed $(L_3,L_4,B_2)$ from $(770,11343,3747)$ to $(770,11258,3816)$.

The [weight enumerators](data/spectra.json) come from the stabilizer spectrum. The [ten decoder tables](data/decoder-tables.json) use syndrome $H_X v+64 H_Z u$ for $X^u Z^v$, with row zero as the low bit on each side. Ties use lexicographic support order followed by X, Y, Z. Multiplying each recovery by all 4,096 stabilizers gives the successful errors. If $a_j$ is their count at weight $j$, then

$$P_{\rm fail}=1-\sum_{j=0}^{53}a_j(p/3)^j(1-p)^{53-j}.$$

## Reproduction

Run from this directory with assertions enabled. The first two commands use only the standard library. The default replay rebuilds the ten placements and checks the exchange paths alongside the independent checker. The full run recreates the starting assignments and repeats the single-side exclusions, matching and exchange rounds. Exploratory annealing runs outside the archived paths are omitted. Tested with Python 3.13.18, NumPy 2.4.6 and Numba 0.68.1. Full replay also needs python-sat. Plotting needs Matplotlib.

```sh
python -B scripts/check.py
python -B scripts/decoder.py
python -B scripts/search/replay.py
python -B scripts/search/replay.py --full
python -B figures/plot.py
```

The witnesses survived 2,100,000 trials per side. The [HiGHS certificate](evidence/submission-cert.json) and [SAT result](evidence/sat.json) confirm distance three on both sides. GPT-6 in Codex assisted with research, code and writing.
