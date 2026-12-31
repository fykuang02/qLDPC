# Bilayer CSS code [[52,40,3]]

[中文](README.zh-CN.md) · [Collection](../../README.md) · [Proofs](proof.md) · [Matrices and coordinates](evidence/submission.json) · [Submission note](evidence/submission-note.md)

Feng-Yuan Kuang · Huazhong University of Science and Technology · [@fykuang02](https://github.com/fykuang02) · Solver

**Competition record**  The [submitted file](https://github.com/unitaryfoundation/qldpc-challenge/blob/c83832c24350cb922dbebc06132d592e6814160b/codes/52-40-3.json) matches this archive. PR [#19730](https://github.com/unitaryfoundation/qldpc-challenge/pull/19730) was merged. The [merged file](https://github.com/unitaryfoundation/qldpc-challenge/blob/ec88e8ed4866c35806dffd600d2201904f8a26e8/codes/52-40-3.json) matches the submission. The [official listing](https://qecchallenge.com/codes/52-40-3.html) shows **g = 0.0192** and r = 4.3589. The official index classifies distance three as `exact`. The local bilayer geometric score is **0.019176739**.

**[CI passed](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52990437990).** The [official receipt](evidence/official-receipt.json) records 4,686,000 fast RIS trials with no refutation. The orbit-fold trial count was 0. The verifier classified the entry as advancing the bilayer CSS frontier. The analytic distance proof is independent of trial count. Literature priority remains unverified.

This design encodes 40 logical qubits in 52 physical qubits. It fills the last position on the [51-qubit layout](../51-39-3/README.md) and keeps the same projected check diameter. Appending two nonzero columns would break commutation, so both label sets and the matching were rebuilt.

- For binary CSS codes with $n\le52,k\ge40,d\ge3$, the maximum check weight is at least **24**. At this cap the minimum number of weight-three logical Pauli errors is **720**. This design attains both bounds.
- At both minima, $L_4\ge10179$ and $B_2\le3939$. The selected code has **10,387** weight-four logicals and corrects **3,842** double errors while preserving all single corrections. Optimality on the secondary measures remains open.
- The ideal squared diameter is **19**, minimal for the 68 triangular patches studied. All twelve projected checks are connected by nearest neighbors with no bridges. Global optimality over continuous layouts is open.

![Bilayer layout and check matrices](figures/layout.png)

## Design comparison

$L_3,L_4$ count physical Pauli errors that act as nontrivial logicals, up to phase. $B_2$ counts the correctable doubles out of 11,934. The local geometry score is $g=kd^2/(nr^4)$ with $r$ the largest projected check diameter. Edge counts sum over checks after merging coincident sites. Failure probabilities use independent 1% depolarizing noise with ideal operations and readout.

| Design | $L_3$ | $L_4$ | $B_2$ | Diameter $r$ | Local $g$ | Edges | Failure |
|---|---:|---:|---:|---:|---:|---:|---:|
| [Initial control](data/initial.json) | 726 | 10,382 | 3,754 | 5.19620386 | 0.009496300 | 365 | 7.03367677% |
| [Connected control](data/connected.json) | 726 | 10,382 | 3,754 | 5.00004950 | 0.011076484 | 441 | 7.03367677% |
| [Symmetric recovery leader](data/recovery.json) | 720 | 10,387 | 3,787 | 4.58262106 | 0.015697965 | 484 | 7.01156790% |
| [Symmetric low-weight-four control](data/dense.json) | 720 | 10,373 | 3,771 | 4.58262106 | 0.015697965 | 497 | 7.02228735% |
| [Start of selected path](data/outer.json) | 722 | 10,439 | 3,743 | 4.35894210 | 0.019176739 | 475 | 7.04104639% |
| [Low-weight-four alternative](data/compact.json) | 720 | 10,355 | 3,810 | 4.35894210 | 0.019176739 | 476 | 6.99615869% |
| [Alternate patch](data/edges.json) | 720 | 10,420 | 3,814 | 4.35894210 | 0.019176739 | 482 | 6.99347883% |
| [Same checks, free placement](data/before.json) | 720 | 10,387 | 3,842 | 4.35894210 | 0.019176739 | 479 | 6.97471980% |
| [Six decimals](data/precision.json) | 720 | 10,387 | 3,842 | 4.35889951 | 0.019177488 | 482 | 6.97471980% |
| [Selected](data/selected.json) | 720 | 10,387 | 3,842 | 4.35894210 | 0.019176739 | 482 | 6.97471980% |

The [lower weight-four design](data/compact.json) has 32 fewer weight-four logicals and corrects 32 fewer doubles at the same local score. I prioritized the two proven minima, compact diameter and bridge-free connectivity, then double recovery. The initial control and selected design have exact decoder failure probabilities of 7.03367677% and 6.97471980% at 1% physical noise.

[Free placement](data/before.json) already attained squared diameter 19 on the selected checks. Preplacing the outer sites increased the nearest-edge count from 479 to 482 at the same score. Both have zero extra routing hops. Across the two matrices tied in double recovery and weight-four count, all 125 placement trials including refinements met the diameter and bridge criteria. The selected placement used seed 528139, 21,500 proposals and local descent.

The [six-decimal version](data/precision.json) improves the score by about 0.0039%, but rounding it to five places reduces the minimum spacing to 0.99999421. Our selected coordinates pass unit spacing at three through ten decimals. Retain all ten for routing. For lattice row vector $(i,j)$, the actual coordinates are

$$10^{-10}\left((i,j)\begin{pmatrix}9497904826&3129182630\\2039000763&9790018177\end{pmatrix}+(788380,1867420)\right).$$

## Search and checks

1. [Column enumeration](scripts/search/classes.py) gives 1,170 minimizers in nine classes among 160,309 labeled sets at row cap 24. Disjoint families of 360 triples on each side remove every mixed weight-three logical.
2. [Symmetric matching](scripts/search/pair.py) interchanges the high and low three bits. Ten streams of 3,000 permutations yielded 1,671,168 commuting orientations, 4,370 at the triple minimum. The best double count there was 3,787.
3. [Patch screening](scripts/search/patches.py) considers the 26 nearest triangular sites to each sampled center including all ties. At squared diameter 16, one patch survived a counting test. [Single-side SAT](scripts/search/anyshape.py) excluded it. At squared diameter 19 the [stored assignments](scripts/search/shapes.json) cover eight patches and three minimizing column sets.
4. [Constrained matching](scripts/search/match.py) used 24 streams of 900,000 samples with seeds 523300 through 523323. Solving 36 binary equations for 26 orientation bits gave 20,816 commuting matchings. We retained 168 starts. [Mixed exchanges](scripts/search/mixed.py) transpose two, three or four disjoint pairs simultaneously. A common difference on one side and zero XOR of the other differences preserve commutation. The best double counts per round were 3,799, 3,811, 3,842 and 3,829. Changing the four-pair search budget also changed the paths, so we kept the best across rounds.
5. The chosen path starts at seed 523302, zero-based sample 273356, word 11969436. Its 59 two-pair, 68 three-pair and 10 four-pair steps changed $(L_3,L_4,B_2)$ from $(722,10439,3743)$ to $(720,10387,3842)$.

The [weight enumerators](data/spectra.json) come from the stabilizer spectrum. The [ten decoder tables](data/decoder-tables.json) use syndrome $H_X v+64 H_Z u$ for $X^u Z^v$, with row zero as the low bit on each side. Ties use lexicographic support order followed by X, Y, Z. Multiplying each recovery by all 4,096 stabilizers gives the successful errors. If $a_j$ is their count at weight $j$, then

$$P_{\rm fail}=1-\sum_{j=0}^{52}a_j(p/3)^j(1-p)^{52-j}.$$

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
