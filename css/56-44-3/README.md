# Bilayer CSS code [[56,44,3]]

[中文](README.zh-CN.md) · [Collection](../../README.md) · [Proofs](proof.md) · [Matrices and coordinates](evidence/submission.json) · [Submission note](evidence/submission-note.md)

Feng-Yuan Kuang · Huazhong University of Science and Technology · [@fykuang02](https://github.com/fykuang02) · Solver

**Competition record**  The [submitted file](https://github.com/unitaryfoundation/qldpc-challenge/blob/694d917777424603ff8c2de00640de71bf246626/codes/56-44-3.json) matches this archive. PR [#19761](https://github.com/unitaryfoundation/qldpc-challenge/pull/19761) was merged. The [merged file](https://github.com/unitaryfoundation/qldpc-challenge/blob/6ff5031e45fba77b8c86f13d0f5e250c170cfa8c/codes/56-44-3.json) matches the submission. The [official listing](https://qecchallenge.com/codes/56-44-3.html) shows **g = 0.0196** and r = 4.359. The official index classifies distance three as `exact`. The local bilayer geometric score is **0.019587285**.

**[CI passed](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/53027472818).** The [official receipt](evidence/official-receipt.json) records 4,758,000 fast RIS trials with no refutation. The orbit-fold trial count was 0. The verifier classified the entry as advancing the bilayer CSS frontier. The analytic distance proof is independent of trial count. Literature priority remains unverified.

This design encodes 44 logical qubits in 56 physical qubits. The [55-qubit code](../55-43-3/README.md) used one of the two layers at its last site. The new code fills both layers at all 28 sites. Rebuilding the columns and their matching lets us keep the same maximum check weight and ideal check diameter.

- For binary CSS codes with $n\le56,k\ge44,d\ge3$ the minimum maximum check weight is **26**. At this cap $L_3$ is at least **910**. The submitted code attains both bounds.
- At both minima we prove $L_4\ge13910$ and $B_2\le3927$. The selected design has **14,185** weight-four logicals and corrects **3,884** doubles while preserving all single corrections. The optima for these two secondary measures remain open.
- The ideal squared diameter is **19**, minimal for the 23 sampled triangular patches. All twelve projected checks are connected by nearest neighbors without bridges. The continuous optimum remains open.

![Bilayer layout and check matrices](figures/layout.png)

## Design comparison

$L_3,L_4$ count physical Pauli errors that act as nontrivial logicals, up to phase. $B_2$ counts the correctable doubles out of 13,860. The local geometry score is $g=kd^2/(nr^4)$ with $r$ the largest projected check diameter. Edge counts sum over checks after merging coincident sites. Failure probabilities use independent 1% depolarizing noise with ideal operations and readout.

| Design | $L_3$ | $L_4$ | $B_2$ | Diameter $r$ | Local $g$ | Edges | Bridges | Failure |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| [Initial control](data/initial.json) | 917 | 14,144 | 3,841 | 5.29158094 | 0.009019145 | 419 | 16 | 8.33953766% |
| [Connected control](data/connected.json) | 917 | 14,144 | 3,841 | 5.19622933 | 0.009699602 | 519 | 0 | 8.33953766% |
| [Symmetric recovery leader](data/recovery.json) | 911 | 14,130 | 3,857 | 5.29158094 | 0.009019145 | 496 | 0 | 8.32924060% |
| [Symmetric low-weight-four control](data/dense.json) | 911 | 14,096 | 3,845 | 5.29158094 | 0.009019145 | 503 | 2 | 8.33696340% |
| [Start of selected path](data/outer.json) | 912 | 14,220 | 3,838 | 4.35896346 | 0.019587285 | 482 | 0 | 8.34146836% |
| [Low-weight-four alternative](data/compact.json) | 910 | 14,125 | 3,870 | 4.35896346 | 0.019587285 | 465 | 1 | 8.32087424% |
| [Before extra exchanges](data/edges.json) | 910 | 14,215 | 3,880 | 4.35896346 | 0.019587285 | 480 | 0 | 8.31443858% |
| [Same checks, free placement](data/before.json) | 910 | 14,185 | 3,884 | 4.58264352 | 0.016034036 | 497 | 0 | 8.31186432% |
| [Six decimals](data/precision.json) | 910 | 14,185 | 3,884 | 4.35889951 | 0.019588435 | 487 | 0 | 8.31186432% |
| [Selected](data/selected.json) | 910 | 14,185 | 3,884 | 4.35896346 | 0.019587285 | 487 | 0 | 8.31186432% |

The [lower weight-four alternative](data/compact.json) has 60 fewer weight-four logicals but corrects 14 fewer doubles. Its best compact layout in twelve trials retained one bridge. Relative to the [design before extra exchanges](data/edges.json), the selected code corrects four more doubles and has 30 fewer weight-four logicals. I prioritized the two proven minima, compact diameter, bridge-free connectivity and double recovery in that order. The exact decoder failure rates at 1% noise for the [start of this path](data/outer.json) and the selected design are 8.34146836% and 8.31186432%.

The [free placement control](data/before.json) uses the same matrices. Compared with this control, preplacing the perimeter reduced the squared lattice diameter from 21 to 19 and raised the geometric score by **22.16%**. Both layouts have zero extra routing hops. All 89 trials including refinements on the selected matrix with the perimeter start met the diameter and bridge criteria. The winning placement used seed 566020 for 21,500 annealing proposals and local descent.

The [six-decimal version](data/precision.json) improves the score by about 0.00587%, but rounding it to five places reduces the minimum spacing to 0.99999421. Our selected coordinates pass unit spacing at three through ten decimals. Retain all ten for routing. For lattice row vector $(i,j)$, the actual coordinates are

$$10^{-10}\left((i,j)\begin{pmatrix}9498000859&3129047733\\2039165603&9790033895\end{pmatrix}+(997805,60124)\right).$$

## Search and checks

1. [The row-weight bound](proof.md) forces all 56 six-bit labels of weights one through four, giving 455 zero-sum triples on each side. Disjoint families remove all mixed weight-three logical errors.
2. [Symmetric matching](scripts/search/pair.py) exchanges the high and low three bits. Ten streams of 1,800 permutations gave 1,835,008 commuting orientations. The lowest weight-three count in this search was 911. The 6,456 orientations at this value recovered up to 3,857 doubles.
3. [Patch screening](scripts/search/patches.py) considers the 28 nearest sites around each sampled center, including ties. Counting disjoint bits excludes squared diameter 16 on every sampled patch. At squared diameter 19, [SAT assignments](scripts/search/assign56.py) for three orderings of the labels were [saved](scripts/search/shapes.json) on two of the sixteen shapes tried.
4. [Constrained matching](scripts/search/match.py) used 18 streams of 1,350,000 samples with seeds 563300 to 563317. Solving 36 binary equations for 28 orientation bits produced 102,016 commuting matchings. We retained 180 starts. [Mixed exchanges](scripts/search/mixed.py) transpose two, three or four disjoint column pairs at once. A common difference on one side and zero XOR of the other differences preserve commutation. Best double counts across five rounds were 3,861, 3,871, 3,874, 3,878 and 3,880.
5. [Further exchanges](scripts/search/expand.py) from four leading states raised double recovery to 3,884. Three more restarts did not improve it. The chosen path starts at seed 563302, zero-based sample 391105 and orientation word 9847659. Its 321 two-pair, 311 three-pair and 24 four-pair moves changed $(L_3,L_4,B_2)$ from $(912,14220,3838)$ to $(910,14185,3884)$.

The [weight enumerators](data/spectra.json) come from the stabilizer spectrum. The [ten decoder tables](data/decoder-tables.json) use syndrome $H_X v+64 H_Z u$ for $X^u Z^v$, with row zero as the low bit on each side. Ties use lexicographic support order followed by X, Y, Z. Multiplying each recovery by all 4,096 stabilizers gives the successful errors. If $a_j$ is their count at weight $j$, then

$$P_{\rm fail}=1-\sum_{j=0}^{56}a_j(p/3)^j(1-p)^{56-j}.$$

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
