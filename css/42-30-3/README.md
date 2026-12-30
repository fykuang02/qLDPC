# [[42,30,3]] bilayer CSS code

[中文](README.zh-CN.md) · [Collection](../../README.md) · [Proof and finite enumeration](proof.md) · [Matrices and coordinates](evidence/submission.json) · [Search note](evidence/submission-note.md)

Feng-Yuan Kuang · Huazhong University of Science and Technology · [@fykuang02](https://github.com/fykuang02) · Solver

**Competition record**  The [submitted file](https://github.com/unitaryfoundation/qldpc-challenge/blob/ff92bd94875495fad7a8a8a5c1933b59f117cf80/codes/42-30-3-b.json) matches this archive. PR [#19412](https://github.com/unitaryfoundation/qldpc-challenge/pull/19412) was merged. The [merged file](https://github.com/unitaryfoundation/qldpc-challenge/blob/81e50de3999b12c4bb9eced6b5849a3d85947158/codes/42-30-3-b.json) matches the submission. The [official listing](https://qecchallenge.com/codes/42-30-3-b.html) shows **g = 0.038** and r = 3.6056. The official index classifies distance three as `exact`. The local bilayer geometric score is **0.038038047**.

**[CI passed](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52761830808).** The [official receipt](evidence/official-receipt.json) records 4,506,000 fast RIS trials and 50,000 orbit-fold trials with no refutation. The verifier classified the entry as advancing the bilayer CSS frontier. The analytic distance proof is independent of trial count. Literature priority remains unverified.

This design encodes 30 logical qubits in 42 physical qubits. Relative to the [41-qubit code](../41-29-3/README.md), filling the last vacancy preserves the ideal triangular check diameter $\sqrt{13}$ and raises the check weight from sixteen to seventeen. The [existing QEC Challenge code by @mathysrennela](https://github.com/unitaryfoundation/qldpc-challenge/blob/6ed2d5396b08f2b073f0f97bed6e2493f4c869b2/codes/42-30-3.json) has maximum check weight 21 and no layout. This directory documents an independent construction under `42-30-3-b.json`.

- For binary CSS codes with $n\le42,\ k\ge30,\ d\ge3$, allowing degeneracy, the maximum check weight is at least **17**. Under that cap the minimum weight-three logical count is **388**. This design attains both bounds. See the [proof](proof.md).
- Among samples meeting both bounds, we prioritized diameter, connectivity and coordinate stability, then correctable doubles $B_2$ and nearest-neighbor edges. The selected version corrects **3,113 of 7,749 doubles**. A compact alternative has 29 fewer weight-four logicals and six more edges but corrects two fewer doubles. The best recovery sample corrects 40 more at a larger diameter. Secondary comparisons apply only to the sample.

![Two-layer layout and checks](figures/layout.png)

## Pairing the two label sets

Among 1,237 feasible sets per side, 45 attain the minimum of 194 zero-sum triples. The simultaneous three-cycles from the previous study preserve four feasible sets, none minimal. We exchanged the low and high three bits. Start with all labels of weights one through three, omit 9 and insert either 15 and 57 or 27 and 45. The two cases have two and four fixed points respectively.

We permuted the paired orbits and fixed labels separately and solved binary linear systems for orbit orientations. Fourteen seeds with 40,000 draws each produced 1,964,032 commuting matches counting symmetry and repetition. Of these, 120,662 had disjoint triple supports. The [spectra](data/spectra.json) count physical Pauli representatives modulo phase, excluding stabilizers from logical counts.

## Layout and decoding

$r$ is the maximum projected check diameter. The local bilayer score is $g=kd^2/(nr^4)$. Edge counts sum nearest-neighbor edges over checks after identifying coincident sites within each check. Failure probabilities assume independent depolarization at $p=0.01$ and ideal readout.

| Design | $L_3$ | $L_4$ | $B_2$ | Diameter $r$ | Local $g$ | Edges | Failure |
|---|---:|---:|---:|---:|---:|---:|---:|
| [Initial](data/initial.json) | 390 | 4,336 | 3,108 | 4.58261190 | 0.014576799 | 225 | 4.30589492% |
| [Compact alternative](data/connected.json) | 388 | 4,328 | 3,111 | 3.60557976 | 0.038037682 | 319 | 4.30367253% |
| [Fewest weight-four logicals](data/dense.json) | 388 | 4,283 | 3,125 | 4.35893338 | 0.017807114 | 324 | 4.29330134% |
| [Most doubles corrected](data/recovery.json) | 388 | 4,288 | 3,153 | 4.35893338 | 0.017807114 | 312 | 4.27255896% |
| [First placement round](data/before.json) | 388 | 4,357 | 3,113 | 3.60557111 | 0.038038047 | 304 | 4.30219093% |
| [Six decimals](data/precision.json) | 388 | 4,357 | 3,113 | 3.60555175 | 0.038038864 | 313 | 4.30219093% |
| [Selected](data/selected.json) | 388 | 4,357 | **3,113** | 3.60557111 | **0.038038047** | 313 | 4.30219093% |

### Occupying all 21 sites twice

We compared seven extensions of a hexagon and one patch centered between two sites. The first 594 distinct Z lists screened produced no qualifying assignment. A wider search gave a solution on the radius-two hexagon with two opposite sites at $(3,-1)$ and $(-3,1)$. Each has five distant neighbors including the other. None of the twelve pairs of sites farther apart than $\sqrt{13}$ can share a check. We [assigned the constrained sites first](scripts/search/blocks.py), then filled the rest at random.

Each start used 18,000 swap attempts. In 32 trials per group, ordinary starts missed the target diameter. With the first twelve partial assignments both initialized groups achieved it every time, using penalties of 250 and 15,000 respectively. With 768 partial assignments and 48 trials per group the counts were 1, 48 and 48. In the second round we cycled through up to eight leading placements in each successful group for 24 refinements and ran 64 walks from the best eight results overall. The single successful ordinary start ultimately gave **313 edges**, up from 304 in the first round. All twelve projected checks stay connected after deleting any single edge. Extra routing cost is zero.

We also tested a patch centered on a triangle centroid. The archived alternatives maximizing double recovery and minimizing weight-four logicals both reached ideal diameter $\sqrt{19}$. The selected checks attain the diameter bound on 21 unit triangular lattice sites of capacity two. Continuous optimality remains open. A slightly higher-scoring six-decimal alternative violates unit spacing at five places. The selected version maintains unit spacing at three through ten decimal places. Keep ten for the routing graphs.

## Reproduction

The [seven recovery tables](data/decoder-tables.json) use index $H_Xv+64H_Zu$ for the X and Z masks correcting an error $X^u Z^v$, with row zero in the low bit on each side. Choose a minimum-weight representative, breaking ties by lexicographic support order and then X, Y, Z. Multiplying each recovery by all 4,096 stabilizers gives the successes $a_j$ at weight $j$. For ideal operations and readout the failure probability is

$$P_{\rm fail}=1-\sum_{j=0}^{42}a_j(p/3)^j(1-p)^{42-j}.$$

Run the following commands in this folder with assertions enabled. The first two require only the standard library. The [replay](scripts/search/replay.py) reconstructs all seven archived designs from their seeds and regenerates the selected basis. The optional `--full` run repeats all fourteen matching streams and two rounds of three groups of 32 and 48 layout runs and their refinements, skipping other exploratory placements. Tested with Python 3.13.18, NumPy 2.4.6 and Numba 0.68.1. Plotting requires Matplotlib.

```sh
python -B scripts/check.py
python -B scripts/decoder.py
python -B scripts/search/replay.py
python -B scripts/search/replay.py --full
python -B figures/plot.py
```

2,100,000 trials on each side found weight-three witnesses. The [HiGHS certificate](evidence/submission-cert.json) and [independent SAT record](evidence/sat.json) exclude lighter logicals. GPT-6 in Codex assisted with research, programming and writing.
