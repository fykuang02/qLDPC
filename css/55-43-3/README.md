# Bilayer CSS code [[55,43,3]]

[中文](README.zh-CN.md) · [Collection](../../README.md) · [Proofs](proof.md) · [Matrices and coordinates](evidence/submission.json) · [Submission note](evidence/submission-note.md)

Feng-Yuan Kuang · Huazhong University of Science and Technology · [@fykuang02](https://github.com/fykuang02) · Solver

**Competition record**  The [submitted file](https://github.com/unitaryfoundation/qldpc-challenge/blob/4a49524fbaa2c67f7cf48032dbe39ccfc9b014c4/codes/55-43-3.json) matches this archive. PR [#19759](https://github.com/unitaryfoundation/qldpc-challenge/pull/19759) was merged. The [merged file](https://github.com/unitaryfoundation/qldpc-challenge/blob/0ed66aae9208c915c43bed2490ce76636ccdc5b3/codes/55-43-3.json) matches the submission. The [official listing](https://qecchallenge.com/codes/55-43-3.html) shows **g = 0.0195** and r = 4.359. The official index classifies distance three as `exact`. The local bilayer geometric score is **0.019490158**.

**[CI passed](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/53018466401).** The [official receipt](evidence/official-receipt.json) records 4,740,000 fast RIS trials with no refutation. The orbit-fold trial count was 0. The verifier classified the entry as advancing the bilayer CSS frontier. The analytic distance proof is independent of trial count. Literature priority remains unverified.

This design encodes 43 logical qubits in 55 physical qubits. The [54-qubit code](../54-42-3/README.md) filled 27 sites. This one uses 28 sites, one singly occupied. Rebuilding both sets of columns and their matching lets us keep the ideal check diameter. The maximum check weight must rise from 25 to 26.

- For binary CSS codes with $n\le55,k\ge43,d\ge3$ the minimum maximum check weight is **26**. At this cap $L_3$ is at least **858**. The submitted code attains both bounds.
- At both minima we prove $L_4\ge12879$ and $B_2\le3930$. For the selected E/E pair the first bound rises to 12,885. It has **13,144** weight-four logicals and corrects **3,874** doubles while preserving all single corrections. The optima for these two secondary measures remain open.
- The ideal squared diameter is **19**, minimal for the 23 sampled triangular patches. All twelve projected checks are connected by nearest neighbors without bridges. The continuous optimum remains open.

![Bilayer layout and check matrices](figures/layout.png)

## Design comparison

$L_3,L_4$ count physical Pauli errors that act as nontrivial logicals, up to phase. $B_2$ counts the correctable doubles out of 13,365. The local geometry score is $g=kd^2/(nr^4)$ with $r$ the largest projected check diameter. Edge counts sum over checks after merging coincident sites. Failure probabilities use independent 1% depolarizing noise with ideal operations and readout.

| Design | $L_3$ | $L_4$ | $B_2$ | Diameter $r$ | Local $g$ | Edges | Bridges | Failure |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| [Initial control](data/initial.json) | 864 | 13,112 | 3,830 | 5.29158094 | 0.008974422 | 395 | 17 | 8.00198497% |
| [Connected control](data/connected.json) | 864 | 13,112 | 3,830 | 5.29158094 | 0.008974422 | 487 | 1 | 8.00198497% |
| [Symmetric recovery leader](data/recovery.json) | 858 | 13,128 | 3,855 | 5.29158094 | 0.008974422 | 496 | 1 | 7.98573330% |
| [Symmetric low-weight-four control](data/dense.json) | 858 | 13,092 | 3,838 | 5.29158094 | 0.008974422 | 492 | 0 | 7.99678443% |
| [Start of selected path](data/outer.json) | 860 | 13,209 | 3,830 | 4.35896346 | 0.019490158 | 476 | 0 | 8.00198497% |
| [Low-weight-four alternative](data/compact.json) | 858 | 13,099 | 3,844 | 4.35896346 | 0.019490158 | 482 | 0 | 7.99288403% |
| [Before extra exchanges](data/edges.json) | 858 | 13,150 | 3,872 | 4.35896346 | 0.019490158 | 472 | 0 | 7.97468216% |
| [Same checks, free placement](data/before.json) | 858 | 13,144 | 3,874 | 5.29158094 | 0.008974422 | 495 | 0 | 7.97338203% |
| [Six decimals](data/precision.json) | 858 | 13,144 | 3,874 | 4.35889951 | 0.019491302 | 470 | 0 | 7.97338203% |
| [Selected](data/selected.json) | 858 | 13,144 | 3,874 | 4.35896346 | 0.019490158 | 470 | 0 | 7.97338203% |

The [lower weight-four alternative](data/compact.json) has 45 fewer weight-four logicals and 12 more nearest-neighbor edges, but corrects 30 fewer doubles. Relative to the [design before extra exchanges](data/edges.json), the selected code corrects two more doubles and has six fewer weight-four logicals. I prioritized the two proven minima, compact diameter, bridge-free connectivity and double recovery in that order. The exact decoder failure rates at 1% noise for the [start of this path](data/outer.json) and the selected design are 8.00198497% and 7.97338203%.

The [free placement control](data/before.json) uses the same matrices. Compared with this control, preplacing the perimeter reduced the squared lattice diameter from 28 to 19 and raised the geometric score by **117.17%**. Both layouts have zero extra routing hops. All 89 trials including refinements on the selected matrix with the perimeter start met the diameter and bridge criteria. The winning placement used seed 556001 for 21,500 annealing proposals and local descent.

The [six-decimal version](data/precision.json) improves the score by about 0.00587%, but rounding it to five places reduces the minimum spacing to 0.99999421. Our selected coordinates pass unit spacing at three through ten decimals. Retain all ten for routing. For lattice row vector $(i,j)$, the actual coordinates are

$$10^{-10}\left((i,j)\begin{pmatrix}9498000859&3129047733\\2039165603&9790033895\end{pmatrix}+(997805,60124)\right).$$

## Search and checks

1. [Column enumeration](scripts/search/classes.py) gives 10,406 labeled sets. The minimum of 429 zero-sum triples occurs for 945 sets in nine orbits. Both sides here use the same E-type set. Disjoint families remove all mixed weight-three logical errors.
2. [Symmetric matching](scripts/search/pair.py) exchanges the high and low three bits. Ten streams of 1,800 permutations yielded 3,014,656 commuting orientations. Of these 4,164 attained the triple minimum, with up to 3,855 correctable doubles.
3. [Patch screening](scripts/search/patches.py) considers the 28 nearest sites around each sampled center, including ties. Counting disjoint bits excludes squared diameter 16 for every singleton placement on every sampled patch. At squared diameter 19, [SAT assignments](scripts/search/assign55.py) for all three label choices were [saved](scripts/search/shapes.json) on five of the thirteen shapes tried.
4. [Constrained matching](scripts/search/match.py) used 15 streams of 1,200,000 samples with seeds 553300 to 553314. Solving 36 binary equations for 27 orientation bits produced 35,505 commuting matchings. We retained 150 starts. [Mixed exchanges](scripts/search/mixed.py) transpose two, three or four disjoint column pairs at once. A common difference on one side and zero XOR of the other differences preserve commutation. Best double counts across five rounds were 3,853, 3,865, 3,867, 3,870 and 3,872.
5. [Further exchanges](scripts/search/expand.py) from four leading states raised double recovery to 3,874. Three more restarts did not improve it. The chosen path starts at seed 553302, zero-based sample 169306 and orientation word 4957062. Its 166 two-pair, 158 three-pair and 32 four-pair moves changed $(L_3,L_4,B_2)$ from $(860,13209,3830)$ to $(858,13144,3874)$.

The [weight enumerators](data/spectra.json) come from the stabilizer spectrum. The [ten decoder tables](data/decoder-tables.json) use syndrome $H_X v+64 H_Z u$ for $X^u Z^v$, with row zero as the low bit on each side. Ties use lexicographic support order followed by X, Y, Z. Multiplying each recovery by all 4,096 stabilizers gives the successful errors. If $a_j$ is their count at weight $j$, then

$$P_{\rm fail}=1-\sum_{j=0}^{55}a_j(p/3)^j(1-p)^{55-j}.$$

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
