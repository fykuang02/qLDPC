# [[46,34,3]] bilayer CSS code

[中文](README.zh-CN.md) · [Collection](../../README.md) · [Proof and enumeration](proof.md) · [Checks and coordinates](evidence/submission.json) · [Submission note](evidence/submission-note.md)

Feng-Yuan Kuang · Huazhong University of Science and Technology · [@fykuang02](https://github.com/fykuang02) · Solver

**Competition record**  The [submitted file](https://github.com/unitaryfoundation/qldpc-challenge/blob/70839fcab48f255577c342a5349da43a2d0bbebe/codes/46-34-3.json) matches this archive. PR [#19459](https://github.com/unitaryfoundation/qldpc-challenge/pull/19459) was merged. The [merged file](https://github.com/unitaryfoundation/qldpc-challenge/blob/22c4c56a21ba816e65dde3ab4f26cb05434cc304/codes/46-34-3.json) matches the submission. The [official listing](https://qecchallenge.com/codes/46-34-3.html) shows **g = 0.0394** and r = 3.6056. The official index classifies distance three as `exact`. The local bilayer geometric score is **0.039360685**.

**[CI passed](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52809925906).** The [official receipt](evidence/official-receipt.json) records 4,578,000 fast RIS trials with no refutation. The orbit-fold trial count was 0. The verifier classified the entry as advancing the bilayer CSS frontier. The analytic distance proof is independent of trial count. Literature priority remains unverified.

This design encodes 34 logical qubits in 46 physical qubits. The [45-qubit layout](../45-33-3/README.md) has one singly occupied site. Filling it makes the exclusion constraints between distant sites harder to satisfy. We redesigned the patch and the column assignment together. The ideal diameter stays the same, and every projected check remains connected after deleting any one nearest-neighbor edge.

- Every binary CSS code with $n\le46, k\ge34, d\ge3$ has maximum check weight at least **20**. With this cap there are at least **492** weight-three logical errors. The selected code reaches both bounds. The [proof](proof.md) includes degenerate codes.
- With 23 double sites on the unit triangular lattice the minimum check diameter is $\sqrt{13}$. The selected lattice indices attain it. We increased the spacing slightly to allow coordinate rounding. Optimality over continuous placements remains open.

![Bilayer layout and both check matrices](figures/layout.png)

## Choosing the layout

$L_3$ and $L_4$ count physical logical errors up to phase, excluding stabilizers. $B_2$ counts correctable doubles among 9,315 two-qubit Pauli errors under minimum-weight recovery. The bilayer score is $g=kd^2/(nr^4)$ for maximum projected check diameter $r$. Edge counts sum the nearest-neighbor edges across all checks after merging coincident sites in each check. Failure probabilities assume independent depolarization at 1% physical error probability and ideal operations and readout.

| Version | $L_3$ | $L_4$ | $B_2$ | Diameter $r$ | Local $g$ | Edges | Failure |
|---|---:|---:|---:|---:|---:|---:|---:|
| [Initial](data/initial.json) | 496 | 6,283 | 3,462 | 5.00004700 | 0.010643078 | 269 | 5.28000187% |
| [Wider layout, most doubles](data/connected.json) | 492 | 6,335 | 3,528 | 4.35893992 | 0.018426382 | 410 | 5.23303569% |
| [Paired control, most doubles](data/recovery.json) | 492 | 6,276 | 3,521 | 5.00004700 | 0.010643078 | 398 | 5.23801695% |
| [Fewest weight-four errors](data/dense.json) | 492 | 6,238 | 3,502 | 4.58261877 | 0.015083727 | 397 | 5.25153752% |
| [Compact match before exchanges](data/outer.json) | 492 | 6,356 | 3,474 | 3.60558517 | 0.039360496 | 344 | 5.27146256% |
| [Compact, fewer weight-four errors](data/compact.json) | 492 | 6,298 | 3,484 | 3.60558517 | 0.039360496 | 340 | 5.26434648% |
| [Compact, most doubles](data/edges.json) | 492 | 6,335 | 3,528 | 3.60558517 | 0.039360496 | 349 | 5.23303569% |
| [Selected matrices, first layout](data/before.json) | 492 | 6,330 | 3,525 | 4.58261877 | 0.015083727 | 319 | 5.23517052% |
| [Six decimal places](data/precision.json) | 492 | 6,330 | 3,525 | 3.60555175 | 0.039361955 | 344 | 5.23517052% |
| [Selected](data/selected.json) | **492** | 6,330 | 3,525 | 3.60558084 | **0.039360685** | 344 | 5.23517052% |

Among designs attaining both algebraic bounds, we prioritized diameter, connectivity after edge deletion, spacing after rounding and then double recovery. The compact design with the highest recovery count had one bridge. For each of the 21 screened shapes, imposing minimum degree two in every projected check ruled out both leading pairings. The selected code sacrifices three correctable doubles to eliminate all bridges. Another compact alternative has 32 fewer weight-four errors but corrects 41 fewer doubles and has three bridges.

The six-place basis scores slightly higher but fails spacing at five places. The selected coordinates pass at every precision from three to ten places. Retain all ten to reproduce routing.

## From lattice constraints to commuting checks

The [control](scripts/search/pair.py) uses a label set invariant under exchanging the two three-bit halves. It permutes 22 pairs and two fixed labels separately. Ten seeds each tested 16,000 permutations, varying whether pairs of weight at most two or just pairs of weight one stayed in their own groups. Including repeats and symmetries, 143,896 of 2,588,672 matches reached the lower bound of 492.

No columns at sites more than $\sqrt{13}$ apart may share a row. The [geometric enumeration](scripts/search/lens.py) returned 283 configurations and [symmetry reduction](scripts/search/lattice.py) left 93. In any complete bipartite subgraph of distant pairs with at least two vertices per side, opposite sides must use complementary triples of bits. Screening by this condition left 21 shapes. We chose two and used [random exchanges](scripts/search/shells.py) from [fixed feasible assignments](scripts/search/shapes.py). The chosen shape has 15 constrained sites and eight interior sites.

Reversing the Z order at a site adds $uv^\mathsf{T}$ to the cross parity matrix, where $u,v$ are the differences of the two X and Z labels. This gives [36 linear equations in 23 binary variables](scripts/search/match.py). For seeds 463211 through 463220 generate 256 assignments each, add 100 to the seed and make 2,000,000 draws. Of 19,008 commuting matches only one attained 492 directly. It recovered 3,474 doubles.

Keep up to 30 matches per seed with $L_3\le498$, yielding 134 starts. [Two transpositions](scripts/search/exchange.py) preserve commutation when both pairs have the same differences on both sides. [Three transpositions](scripts/search/six.py) work when the differences agree on one side and sum to zero on the other. We also imposed all distance exclusions. At 492 weight-three logicals the five stages attained 3,517, 3,522, 3,528, 3,528 and 3,528 correctable doubles.

The selected path starts at seed 463214, draw 1720121 from zero, orientation word 5009790. After 86 two-pair and 40 three-pair moves, $(L_3,L_4,B_2)$ went from $(497,6334,3456)$ to $(492,6330,3525)$.

| Start | First batch | Second batch | Third batch |
|---|---:|---:|---:|
| Random | 0/24 | 0/48 | 0/48 |
| Preassigned, penalty 250 | 24/24 | 48/48 | 48/48 |
| Preassigned, penalty 15,000 | 24/24 | 48/48 | 48/48 |

The table counts runs attaining squared check diameter at most 13 on lattice indices. Seeds 481002 and 481204 used 18,000 and 23,000 proposals respectively, with local descent. Relative to the first layout of the same matrices, nearest-neighbor edges increased from 319 to 344 and bridges fell from eight to zero.

## Checks and reproduction

The [weight spectra](data/spectra.json) follow from the stabilizer weight distributions. The [ten recovery tables](data/decoder-tables.json) use syndrome index $H_Xv+64H_Zu$ for $X^uZ^v$, with row zero as the low bit on each side. Ties use support order followed by letter order X, Y, Z. Each syndrome leader times the 4,096 stabilizers gives all successful errors in that syndrome. For successful counts $a_j$ by weight, the failure probability is

$$P_{\rm fail}=1-\sum_{j=0}^{46}a_j(p/3)^j(1-p)^{46-j}.$$

Run the following from this directory with assertions enabled. The first two checks use only the standard library. The replay script rebuilds the ten archived examples. With `--full` it repeats all 20 matching streams, five stages of grouped exchanges, the degree test on 21 shapes and the three layout comparisons for the selected matrices, omitting other exploratory layouts. Tested with Python 3.13.18, NumPy 2.4.6 and Numba 0.68.1. Full replay also requires python-sat. The plot requires Matplotlib.

```sh
python -B scripts/check.py
python -B scripts/decoder.py
python -B scripts/search/replay.py
python -B scripts/search/replay.py --full
python -B figures/plot.py
```

The challenge surrogate ran 2.1 million trials per side. Both the [HiGHS certificate](evidence/submission-cert.json) and the [separate SAT result](evidence/sat.json) confirm distance three on each side. GPT-6 in Codex assisted with research, programming and writing.
