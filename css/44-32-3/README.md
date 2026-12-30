# [[44,32,3]] bilayer CSS code

[中文](README.zh-CN.md) · [Collection](../../README.md) · [Proof and enumeration](proof.md) · [Checks and coordinates](evidence/submission.json) · [Submission note](evidence/submission-note.md)

Feng-Yuan Kuang · Huazhong University of Science and Technology · [@fykuang02](https://github.com/fykuang02) · Solver

**Competition record**  The [submitted file](https://github.com/unitaryfoundation/qldpc-challenge/blob/a35970440c9ae1e63fbc773f60890fce6afcf2b9/codes/44-32-3.json) matches this archive. PR [#19431](https://github.com/unitaryfoundation/qldpc-challenge/pull/19431) was merged. The [merged file](https://github.com/unitaryfoundation/qldpc-challenge/blob/48310ae73eb570641729d9f1b74dbee2e7f34b07/codes/44-32-3.json) matches the submission. The [official listing](https://qecchallenge.com/codes/44-32-3.html) shows **g = 0.0387** and r = 3.6056. The official index classifies distance three as `exact`. The local bilayer geometric score is **0.038729245**.

**[CI passed](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52782702455).** The [official receipt](evidence/official-receipt.json) records 4,542,000 fast RIS trials with no refutation. This run used no orbit-fold trials. The verifier classified the entry as advancing the bilayer CSS frontier. The analytic distance proof is independent of trial count. Literature priority remains unverified.

This design encodes 32 logical qubits in 44 physical qubits. Filling the last vacancy of the [43-qubit site pattern](../43-31-3/README.md) gives 22 doubly occupied sites. Assigning the perimeter first and then exchanging columns in groups preserved commutation and improved double-error recovery at the same ideal diameter.

- Binary CSS codes with $n\le44, k\ge32, d\ge3$ need a maximum check weight of at least **18**. At that cap there must be at least **450** weight-three logical errors. The selected code attains both bounds. The [proof](proof.md) includes degenerate codes.
- For these check matrices on a unit triangular lattice with 22 double sites, the minimum maximum check diameter is $\sqrt{13}$. The ten-decimal placement adds a small spacing margin for rounding. Optimality in the continuous plane is open.

![Bilayer layout and both check matrices](figures/layout.png)

## Choosing the layout

$L_3$ and $L_4$ count physical logical errors up to phase, excluding stabilizers. $B_2$ counts correctable doubles among 8,514 two-qubit Pauli errors under minimum-weight recovery. The bilayer score is $g=kd^2/(nr^4)$ for maximum projected check diameter $r$. Edge counts sum the nearest-neighbor edges across all checks after merging coincident sites in each check. Failure probabilities assume independent depolarization at 1% physical error probability and ideal operations and readout.

| Version | $L_3$ | $L_4$ | $B_2$ | Diameter $r$ | Local $g$ | Edges | Failure |
|---|---:|---:|---:|---:|---:|---:|---:|
| [Initial](data/initial.json) | 456 | 5,242 | 3,198 | 4.58261877 | 0.014841742 | 273 | 4.84667191% |
| [Connected at diameter four](data/connected.json) | 450 | 5,259 | 3,255 | 4.00003760 | 0.025567220 | 396 | 4.80528664% |
| [Recovery without the diameter target](data/recovery.json) | 450 | 5,262 | 3,269 | 4.58261877 | 0.014841743 | 355 | 4.79512184% |
| [Fewest weight-four errors](data/dense.json) | 450 | 5,212 | 3,265 | 4.58261877 | 0.014841742 | 352 | 4.79802607% |
| [Outer assignment](data/outer.json) | 450 | 5,278 | 3,252 | 3.60558517 | 0.038729044 | 329 | 4.80746482% |
| [Compact with low weight-four count](data/compact.json) | 450 | 5,227 | 3,238 | 3.60558517 | 0.038729044 | 325 | 4.81762962% |
| [First layout after exchanges](data/before.json) | 450 | 5,260 | 3,276 | 3.60558517 | 0.038729044 | 333 | 4.79003944% |
| [Six decimal places](data/precision.json) | 450 | 5,260 | 3,276 | 3.60555175 | 0.038730480 | 334 | 4.79003944% |
| [Selected](data/selected.json) | **450** | 5,260 | **3,276** | 3.60558048 | **0.038729245** | 334 | 4.79003944% |

I required both lower bounds and connected projected checks. I prioritized ideal diameter and spacing under rounding, then double-error recovery and the number of edges. The selected version corrects 78 more doubles than the initial sample and has 18 more weight-four logicals. The smallest weight-four count in the table is 5,212. The compact alternative at 5,227 corrects 38 fewer doubles than the selected design. The six-place version scores slightly higher but violates spacing at five places. The selected coordinates pass at three through ten places. Keep ten for routing.

## Assigning the perimeter and exchanging columns

Exchanging the high and low three bits splits the columns into fixed points and pairs. The [initial search](scripts/search/pair.py) used free permutations, preservation of the combined weight-one and weight-two set, or preservation of singletons. Fourteen seeds with 40,000 permutations each yielded 1,867,776 commuting matches. Of these, 20,350 reached 450. Counts include repeats and symmetries.

Sites separated by more than $\sqrt{13}$ cannot share a check. Twelve of the 22 sites are subject to these constraints. The [perimeter search](scripts/search/sym.py) paired them by central inversion. For each of 28 seeds I generated 4,096 feasible assignments and ran 1,800,000 draws. Each draw chose the perimeter assignments independently for the two sides, then solved the remaining commutation equations. Of 37,680 commuting matches, 239 reached 450. The best corrected 3,252 doubles.

Swapping two Z columns changes the commutation matrix by the outer product of the X and Z differences across the pair. For [two pairs](scripts/search/exchange.py), equal differences on both sides give cancelling products. For [three pairs](scripts/search/six.py), one side has constant difference and the three differences on the other side sum to zero. The pairs in each move are disjoint. The search kept all distant-site constraints and allowed intermediate states with up to 452 weight-three errors. Among states at 450, the four stages reached 3,262, 3,262, 3,271 and 3,276 correctable doubles.

The selected path started from draw 799588 at seed 443119 with orientation word 475390. The draw index starts at zero. After 51 two-pair and 167 three-pair moves, the weight-four count fell from 5,301 to 5,260 and correctable doubles rose from 3,213 to 3,276. The resulting matrices admit 36 [perimeter assignments](scripts/search/blocks.py). Ordinary starts and preassigned starts with penalties 250 and 15,000 attained the target diameter 1, 24 and 24 times in 24 starts each. Two further groups of 64 starts each gave 1, 64 and 64 in both groups. The selected layout used 18,000 steps at seed 464013 and 23,000 at 464205 followed by local descent. The edge count rose from 333 to 334. Every projected check remains connected after the loss of any single edge.

## Checks and reproduction

The [weight spectra](data/spectra.json) follow from the stabilizer weight distributions. The [nine recovery tables](data/decoder-tables.json) use syndrome index $H_Xv+64H_Zu$ for $X^uZ^v$, with row zero as the low bit on each side. Ties use support order followed by letter order X, Y, Z. Each syndrome leader times the 4,096 stabilizers gives all successful errors in that syndrome. For successful counts $a_j$ by weight, the failure probability is

$$P_{\rm fail}=1-\sum_{j=0}^{44}a_j(p/3)^j(1-p)^{44-j}.$$

Run the following from this directory with assertions enabled. The first two checks use only the standard library. The replay script rebuilds the nine archived examples. With `--full` it repeats all 42 matching streams, four stages of grouped exchanges and the three layout comparisons for the selected matrices, omitting other exploratory layouts. Tested with Python 3.13.18, NumPy 2.4.6 and Numba 0.68.1. The plot also needs Matplotlib.

```sh
python -B scripts/check.py
python -B scripts/decoder.py
python -B scripts/search/replay.py
python -B scripts/search/replay.py --full
python -B figures/plot.py
```

The challenge surrogate ran 2.1 million trials per side. Both the [HiGHS certificate](evidence/submission-cert.json) and the [separate SAT result](evidence/sat.json) confirm distance three on each side. GPT-6 in Codex assisted with research, programming and writing.
