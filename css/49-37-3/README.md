# [[49,37,3]] bilayer CSS code

[中文](README.zh-CN.md) · [Collection](../../README.md) · [Proof and enumeration](proof.md) · [Checks and coordinates](evidence/submission.json) · [Submission note](evidence/submission-note.md)

Feng-Yuan Kuang · Huazhong University of Science and Technology · [@fykuang02](https://github.com/fykuang02) · Solver

**Competition record**  The [submitted file](https://github.com/unitaryfoundation/qldpc-challenge/blob/8c0589900eee7da94fbdb9c0ea15326861f9cd10/codes/49-37-3.json) matches this archive. PR [#19503](https://github.com/unitaryfoundation/qldpc-challenge/pull/19503) was merged. The [merged file](https://github.com/unitaryfoundation/qldpc-challenge/blob/8abae96b671eaeff5572a230a9c8f8987800ae4b/codes/49-37-3.json) matches the submission. The [official listing](https://qecchallenge.com/codes/49-37-3.html) shows **g = 0.0265** and r = 4.0. The official index classifies distance three as `exact`. The local bilayer geometric score is **0.026545664**.

**[CI passed](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52847473421).** The [official receipt](evidence/official-receipt.json) records 4,632,000 fast RIS trials with no refutation. The orbit-fold trial count was 0. The verifier classified the entry as advancing the bilayer CSS frontier. The analytic distance proof is independent of trial count. Literature priority remains unverified.

This design encodes 37 logical qubits in 49 physical qubits. The [48-qubit code](../48-36-3/README.md) filled 24 sites. Adding one singly occupied site, changing the label sets and reassigning qubits kept the ideal maximum check diameter at four.

- For binary CSS codes with $n\le49,k\ge37,d\ge3$, maximum check weight is at least **22**. Under this cap at least **598** logical errors have weight three. The selected design attains both bounds.
- At maximum check weight 22 with 598 weight-three logical errors, at least **7,928** logical errors have weight four. This design has 8,165 and corrects **3,688** doubles, the most found here at ideal diameter four.
- The ideal diameter attains the lower bound for 24 double sites and one single site on a unit triangular lattice. Global optimality of double recovery, the weight-four count and continuous planar geometry remains open.

![Bilayer layout and both check matrices](figures/layout.png)

## Choosing the layout

$L_3$ and $L_4$ count physical logical errors up to phase, excluding stabilizers. $B_2$ counts correctable doubles among 10,584 two-qubit Pauli errors under minimum-weight recovery. The bilayer score is $g=kd^2/(nr^4)$ for maximum projected check diameter $r$. Edge counts sum the nearest-neighbor edges across all checks after merging coincident sites in each check. Failure probabilities assume independent depolarization at 1% physical error probability and ideal operations and readout.

| Version | $L_3$ | $L_4$ | $B_2$ | Diameter $r$ | Local $g$ | Edges | Failure |
|---|---:|---:|---:|---:|---:|---:|---:|
| [Initial control](data/initial.json) | 608 | 8,095 | 3,644 | 5.00004200 | 0.010873104 | 330 | 6.11576496% |
| [Symmetric pairing by recovery](data/recovery.json) | 598 | 8,123 | 3,671 | 5.00004200 | 0.010873104 | 403 | 6.09712218% |
| [Symmetric pairing by weight four](data/dense.json) | 598 | 8,093 | 3,650 | 4.58261419 | 0.015409728 | 409 | 6.11162212% |
| [Compact control without exchanges](data/outer.json) | 599 | 8,179 | 3,634 | 4.00003360 | 0.026545664 | 424 | 6.12266970% |
| [Compact with fewer weight-four errors](data/compact.json) | 598 | 8,113 | 3,665 | 4.00003360 | 0.026545664 | 429 | 6.10126502% |
| [Runner-up by recovery](data/edges.json) | 598 | 8,146 | 3,686 | 4.00003360 | 0.026545664 | 434 | 6.08676508% |
| [Wide with selected checks](data/before.json) | 598 | 8,165 | 3,688 | 4.58261419 | 0.015409728 | 432 | 6.08538414% |
| [Compact control with selected checks](data/connected.json) | 598 | 8,165 | 3,688 | 4.00003360 | 0.026545664 | 444 | 6.08538414% |
| [Six decimals](data/precision.json) | 598 | 8,165 | 3,688 | 4.00000052 | 0.026546542 | 445 | 6.08538414% |
| [Selected](data/selected.json) | 598 | 8,165 | 3,688 | 4.00003360 | 0.026545664 | 445 | 6.08538414% |

## Why this version

We first minimize the largest check weight and then the weight-three count. At ideal diameter four we prioritize double recovery, then compare the weight-four count and connectivity. The [compact alternative](data/compact.json) has 52 fewer weight-four errors but corrects 23 fewer doubles. Failure probabilities for the initial control and selected design are 6.11576496% and 6.08538414%. Every nonidentity stabilizer has weight at least 18, so distinct doubles with the same syndrome cannot share a successful correction.

The [wide placement](data/before.json) and [selected design](data/selected.json) use identical checks. The latter improves geometric score by about **72.27%**. All twelve checks connect through nearest-neighbor edges with zero extra routing hops. They have 445 such edges in total and no bridges.

The six-decimal score is about 0.0033% higher, but rounding to five places drops minimum spacing to 0.99999421. The selected coordinates pass spacing tests at three through ten decimals. The smallest margin occurs at five. Keep all ten places for routing. Treating the lattice index $(i,j)$ as a row vector gives the coordinates

$$10^{-10}\left((i,j)\begin{pmatrix}9497917886&3129095051\\2039083138&9789985698\end{pmatrix}+(833964,-1176285)\right).$$

## From labels to placement

The [proof](proof.md) identifies 510 minimizing column sets among 708,845, in five row-permutation orbits. Each selected side has 299 zero-sum triples and 3,478 zero-sum quadruples. The two index triple families are disjoint, ruling out extra YYY errors.

1. [Symmetric matching](scripts/search/pair.py) swaps the low and high three bits to give 23 pairs and three fixed points. Seeds 493003 through 493006, 493020 through 493022 and 493030 through 493032 use 6,500 permutations each, enumerating commuting orientations. Among 1,835,008 matches, 35,368 attained 598, with a best double recovery of 3,671.
2. [Constrained matching](scripts/search/match.py) uses the first two of 1,307 marked patches. Sites at squared distance above 16 cannot share a check. A feasibility search supplied the [initial assignments](scripts/search/shapes.py). For each seed we sample two of 256 admissible orders and shuffle the interior. Reversing a Z pair at one site changes the commutator by the outer product of both label differences. Solving 36 binary equations determines all settings of the 24 orientation bits. Seeds 493211 through 493222 tried two million pairings each, yielding 5,544 commuting matches. The minimum before exchanges was 599.
3. We retained ten matches per stream and simultaneously exchanged pairs with a common difference on one side and zero total XOR of differences on the other. Two rounds each of [two-pair](scripts/search/exchange.py) and [three-pair moves](scripts/search/six.py) gave 3,667, 3,677, 3,677 and 3,686 recovered doubles at 598. Additional two-pair and [four-pair moves](scripts/search/eight.py) did not improve this. [Longer three-pair searches](scripts/search/wide.py) reached 3,688.
4. The selected path starts at stream 493212, zero-based sample 1731303, orientation word 1841292. The 103 two-pair and 164 three-pair moves took $(L_3,L_4,B_2)$ from $(599,8190,3622)$ to $(598,8165,3688)$.

For the selected matrices, these are the counts reaching ideal diameter four before refinement.

| Start | 500000 | 505000 | 506000 |
|---|---:|---:|---:|
| Random | 0/24 | 0/48 | 0/48 |
| Preplaced, penalty 250 | 24/24 | 48/48 | 48/48 |
| Preplaced, penalty 15,000 | 24/24 | 48/48 | 48/48 |

Seeds 500012 and 500205 gave the selected layout with 18,000 and 23,000 attempted moves and local descent.

## Checks and reproduction

The [weight spectra](data/spectra.json) follow from the stabilizer weight distributions. The [ten recovery tables](data/decoder-tables.json) use syndrome index $H_Xv+64H_Zu$ for $X^uZ^v$, with row zero as the low bit on each side. Ties use support order followed by letter order X, Y, Z. Each syndrome leader times the 4,096 stabilizers gives all successful errors in that syndrome. For successful counts $a_j$ by weight, the failure probability is

$$P_{\rm fail}=1-\sum_{j=0}^{48}a_j(p/3)^j(1-p)^{48-j}.$$

Run the following from this directory with assertions enabled. The first two checks use only the standard library. The replay script rebuilds the ten archived examples. With `--full` it repeats all 22 matching streams, seven batches of grouped exchanges, the 1,307 marked shapes and the three layout comparisons for the selected matrices, omitting other exploratory layouts. Tested with Python 3.13.18, NumPy 2.4.6 and Numba 0.68.1. The plot requires Matplotlib.

```sh
python -B scripts/check.py
python -B scripts/decoder.py
python -B scripts/search/replay.py
python -B scripts/search/replay.py --full
python -B figures/plot.py
```

The challenge surrogate ran 2.1 million trials per side. Both the [HiGHS certificate](evidence/submission-cert.json) and the [separate SAT result](evidence/sat.json) confirm distance three on each side. GPT-6 in Codex assisted with research, programming and writing.
