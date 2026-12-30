# [[45,33,3]] bilayer CSS code

[中文](README.zh-CN.md) · [Collection](../../README.md) · [Proof and enumeration](proof.md) · [Checks and coordinates](evidence/submission.json) · [Submission note](evidence/submission-note.md)

Feng-Yuan Kuang · Huazhong University of Science and Technology · [@fykuang02](https://github.com/fykuang02) · Solver

**Competition record**  The [submitted file](https://github.com/unitaryfoundation/qldpc-challenge/blob/0c271f8d078410f28b0c82ffe07ef0a6318b3048/codes/45-33-3.json) matches this archive. PR [#19453](https://github.com/unitaryfoundation/qldpc-challenge/pull/19453) was merged. The [merged file](https://github.com/unitaryfoundation/qldpc-challenge/blob/3dbbba615ac62b06069b1ee24741f5e0e9879526/codes/45-33-3.json) matches the submission. The [official listing](https://qecchallenge.com/codes/45-33-3.html) shows **g = 0.0391** and r = 3.6056. The official index classifies distance three as `exact`. The local bilayer geometric score is **0.039051989**.

**[CI passed](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52798059335).** The [official receipt](evidence/official-receipt.json) records 4,560,000 fast RIS trials with no refutation. The orbit-fold trial count was 0. The verifier classified the entry as advancing the bilayer CSS frontier. The analytic distance proof is independent of trial count. Literature priority remains unverified.

This design encodes 33 logical qubits in 45 physical qubits. All 22 sites of the [44-qubit design](../44-32-3/README.md) were full. Adding a site left some perimeter positions without admissible labels in the inversion-based trials. Assigning the two sides independently and solving for the order within double sites maintained the original ideal diameter.

- Binary CSS codes with $n\le45, k\ge33, d\ge3$ need a maximum check weight of at least **19**. At that cap there must be at least **470** weight-three logical errors. The selected code attains both bounds. The [proof](proof.md) includes degenerate codes.
- For these check matrices on a unit triangular lattice with 22 double sites and one singleton, the minimum maximum check diameter is $\sqrt{13}$. The ten-decimal placement adds a small spacing margin for rounding. Optimality in the continuous plane is open.

![Bilayer layout and both check matrices](figures/layout.png)

## Choosing the layout

$L_3$ and $L_4$ count physical logical errors up to phase, excluding stabilizers. $B_2$ counts correctable doubles among 8,910 two-qubit Pauli errors under minimum-weight recovery. The bilayer score is $g=kd^2/(nr^4)$ for maximum projected check diameter $r$. Edge counts sum the nearest-neighbor edges across all checks after merging coincident sites in each check. Failure probabilities assume independent depolarization at 1% physical error probability and ideal operations and readout.

| Version | $L_3$ | $L_4$ | $B_2$ | Diameter $r$ | Local $g$ | Edges | Failure |
|---|---:|---:|---:|---:|---:|---:|---:|
| [Initial](data/initial.json) | 475 | 5,739 | 3,338 | 4.58261877 | 0.014965424 | 267 | 5.05496933% |
| [Connected at diameter four](data/connected.json) | 470 | 5,728 | 3,398 | 4.00003760 | 0.025780281 | 407 | 5.01184152% |
| [Double recovery](data/recovery.json) | 470 | 5,729 | 3,402 | 4.58261877 | 0.014965424 | 387 | 5.00896634% |
| [Fewest weight-four errors](data/dense.json) | 470 | 5,692 | 3,383 | 4.58261877 | 0.014965424 | 371 | 5.02262347% |
| [Compact before exchanges](data/outer.json) | 470 | 5,766 | 3,361 | 3.60558517 | 0.039051786 | 341 | 5.03843700% |
| [Compact with low weight-four count](data/compact.json) | 470 | 5,701 | 3,379 | 3.60558517 | 0.039051786 | 331 | 5.02549866% |
| [More edges](data/edges.json) | 470 | 5,743 | 3,395 | 3.60558517 | 0.039051786 | 354 | 5.01399791% |
| [First layout of selected matrices](data/before.json) | 470 | 5,728 | 3,398 | 3.60558517 | 0.039051786 | 339 | 5.01184152% |
| [Six decimal places](data/precision.json) | 470 | 5,728 | 3,398 | 3.60555175 | 0.039053234 | 340 | 5.01184152% |
| [Selected](data/selected.json) | **470** | 5,728 | **3,398** | 3.60558048 | **0.039051989** | 340 | 5.01184152% |

I required both count bounds, then prioritized ideal diameter, connectivity after an edge loss and spacing under rounding. Next I compared double recovery and edge count. The selected version corrects 60 more double errors and has 11 fewer weight-four logicals than the initial sample. The recovery alternative gains four doubles at an observed diameter of about 4.583. The compact alternative with 5,701 weight-four errors corrects 19 fewer doubles and has four bridges across the projected checks.

The six-place basis scores slightly higher but fails spacing at five places. The selected coordinates pass at three through ten places. Keep ten for routing.

## Solving for the order within each site

Remove 7 and 56 from all labels of weights one to three, then add six labels of weight four. The [initial search](scripts/search/pair.py) exchanges the high and low three bits to partition the columns into pairs and fixed points. Fourteen seeds with 24,000 permutations each compared free permutations within these groups, preservation of the combined weight-one and weight-two set and preservation of the singletons. Including repeats and symmetries, 1,957,888 matches commute. Of these, 47,384 attain 470.

Take the 22 triangular lattice points nearest $(1/2,0)$ and add a singleton at $(3,0)$. Nineteen pairs of sites are farther than $\sqrt{13}$ apart and cannot share checks. These constraints involve 27 qubits on 14 sites. The [perimeter assignment](scripts/search/shells.py) first selects permitted rows, then finds a bipartite matching of available labels to positions. The singleton has a two-bit label. Draw the two sides independently for the same sites. Randomly pair the remaining 18 columns.

Each double site has a binary choice of Z order. If the X and Z column differences at that site are $u,v$, a reversal adds $uv^\mathsf{T}$ to the commutation matrix. This gives 36 linear equations for [22 orientation variables](scripts/search/match.py). Each seed from 453211 through 453220 generated 96 assignments. Adding 100 to each seed, I used 2,000,000 draws per batch. Of 1,356 commuting matches, 195 had $L_3\le472$ and 32 attained 470. At 470 the best corrected 3,361 doubles.

The exchange stages allow moves between sites while respecting all distant pairs. For [two pairs](scripts/search/exchange.py), require equal differences on each side. For [three pairs](scripts/search/six.py), require a constant difference on one side and zero sum of differences on the other. Both preserve commutation. At 470 weight-three errors the four stages reached 3,394, 3,394, 3,397 and 3,398 correctable doubles.

The selected path starts at seed 453212, zero-based draw 689899 and orientation word 1479008. After 119 two-pair and 119 three-pair moves, $(L_3,L_4,B_2)$ changed from $(471,5770,3345)$ to $(470,5728,3398)$. Fixing the nine core sites of this assignment leaves [one completion](scripts/search/blocks.py) of the five other constrained sites up to within-site order.

| Start | First batch | Second batch | Third batch |
|---|---:|---:|---:|
| Random | 0/24 | 0/48 | 0/48 |
| Preassigned with penalty 250 | 24/24 | 47/48 | 48/48 |
| Preassigned with penalty 15,000 | 24/24 | 48/48 | 48/48 |

Success means that every squared check diameter is at most 13 on the integer lattice. The selected seeds were 480006, 480309 and 479031 with 18,000, 23,000 and 31,000 proposals and local descent. The projected edge count rose from 339 to 340. All checks remain connected after any one edge deletion.

## Checks and reproduction

The [weight spectra](data/spectra.json) follow from the stabilizer weight distributions. The [ten recovery tables](data/decoder-tables.json) use syndrome index $H_Xv+64H_Zu$ for $X^uZ^v$, with row zero as the low bit on each side. Ties use support order followed by letter order X, Y, Z. Each syndrome leader times the 4,096 stabilizers gives all successful errors in that syndrome. For successful counts $a_j$ by weight, the failure probability is

$$P_{\rm fail}=1-\sum_{j=0}^{45}a_j(p/3)^j(1-p)^{45-j}.$$

Run the following from this directory with assertions enabled. The first two checks use only the standard library. The replay script rebuilds the ten archived examples. With `--full` it repeats all 24 matching streams, four stages of grouped exchanges and the three layout comparisons for the selected matrices, omitting other exploratory layouts. Tested with Python 3.13.18, NumPy 2.4.6 and Numba 0.68.1. The plot also needs Matplotlib.

```sh
python -B scripts/check.py
python -B scripts/decoder.py
python -B scripts/search/replay.py
python -B scripts/search/replay.py --full
python -B figures/plot.py
```

The challenge surrogate ran 2.1 million trials per side. Both the [HiGHS certificate](evidence/submission-cert.json) and the [separate SAT result](evidence/sat.json) confirm distance three on each side. GPT-6 in Codex assisted with research, programming and writing.
