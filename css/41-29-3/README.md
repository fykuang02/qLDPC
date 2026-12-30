# [[41,29,3]] bilayer CSS code

[中文](README.zh-CN.md) · [Collection](../../README.md) · [Proof and finite enumeration](proof.md) · [Matrices and coordinates](evidence/submission.json) · [Search note](evidence/submission-note.md)

Feng-Yuan Kuang · Huazhong University of Science and Technology · [@fykuang02](https://github.com/fykuang02) · Solver

**Competition record**  The [submitted file](https://github.com/unitaryfoundation/qldpc-challenge/blob/e359af3ce9ca5eee9f1815932cfeef67c2332fa2/codes/41-29-3.json) matches this archive. PR [#19398](https://github.com/unitaryfoundation/qldpc-challenge/pull/19398) was merged. The [merged file](https://github.com/unitaryfoundation/qldpc-challenge/blob/6ed2d5396b08f2b073f0f97bed6e2493f4c869b2/codes/41-29-3.json) matches the submission. The [official listing](https://qecchallenge.com/codes/41-29-3.html) shows **g = 0.0377** and r = 3.6056. The official index classifies distance three as `exact`. The local bilayer geometric score is **0.037666583**.

**[CI passed](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52748837008).** The [official receipt](evidence/official-receipt.json) records 4,488,000 fast RIS trials and 50,000 orbit-fold trials with no refutation. The verifier classified the entry as advancing the bilayer CSS frontier. The analytic distance proof is independent of trial count. Literature priority remains unverified.

This design encodes 29 logical qubits in 41 physical qubits. Relative to the [40-qubit code](../40-28-3/README.md), it adds one physical and one logical qubit. Moving from twenty to twenty-one bilayer sites preserves the ideal triangular check diameter $\sqrt{13}$. Each of the twelve checks weighs sixteen.

- For binary CSS codes with $n\le41,\ k\ge29,\ d\ge3$, allowing degeneracy, the maximum check weight is at least **16**. Under that cap the minimum weight-three logical count is **370**. This design attains both bounds. See the [proof](proof.md).
- Among samples meeting both bounds, we prioritized diameter, connectivity and coordinate stability, then correctable doubles $B_2$ and nearest-neighbor edges. The selected version corrects **3,021 of 7,380 doubles**. The recovery alternative corrects 30 more at a larger measured diameter. Secondary comparisons apply only to the sample.

![Two-layer layout and checks](figures/layout.png)

## Two ways to pair the columns

Both sides must use all six-bit labels of weights one through three. We sought commuting matchings with disjoint families of 185 zero-sum triples. The counts include repetitions and symmetries.

| Row permutation | Orbits | Seeds | Draws per seed | Commuting | Attain 370 |
|---|---|---:|---:|---:|---:|
| Simultaneous three-cycles | 13 triples, 2 fixed | 11 | 1,200 | 1,557,087 | 351,715 |
| Exchange the two halves | 19 pairs, 3 fixed | 3 | 55,000 | 342,016 | 15,076 |

In the cyclic search we fixed labels 7 and 56 and used global rotation to fix the last shift at zero. X rows zero and three against all six Z rows determine every cross parity. We joined two groups of $3^6$ shift assignments by parity. In the exchange search we permuted the paired orbits and fixed labels separately, then solved binary linear systems for compatible orientations. The [spectra](data/spectra.json) count physical Pauli representatives modulo phase and exclude stabilizers from the logical counts.

## Layout and decoding

$r$ is the maximum projected check diameter. The local bilayer score is $g=kd^2/(nr^4)$. Edge counts sum nearest-neighbor edges over checks after identifying coincident sites within each check. Failure probabilities assume independent depolarization at $p=0.01$ and ideal readout.

| Design | $L_3$ | $L_4$ | $B_2$ | Diameter $r$ | Local $g$ | Edges | Failure |
|---|---:|---:|---:|---:|---:|---:|---:|
| [Initial](data/initial.json) | 373 | 3,998 | 2,931 | 4.58261190 | 0.014434586 | 184 | 4.14069790% |
| [Pair exchange](data/connected.json) | 370 | 3,967 | 3,011 | 3.60557976 | 0.037666583 | 280 | 4.08083534% |
| [Fewest weight-four logicals](data/dense.json) | 370 | 3,902 | 3,009 | 4.35893338 | 0.017633386 | 282 | 4.08233190% |
| [Most doubles corrected](data/recovery.json) | 370 | 3,920 | 3,051 | 4.00003160 | 0.024865830 | 312 | 4.05090405% |
| [First 12 assignments](data/before.json) | 370 | 3,935 | 3,021 | 3.60557976 | 0.037666583 | 296 | 4.07335252% |
| [Six decimals](data/precision.json) | 370 | 3,935 | 3,021 | 3.60555175 | 0.037667753 | 304 | 4.07335252% |
| [Selected](data/selected.json) | 370 | 3,935 | **3,021** | 3.60557976 | **0.037666583** | 304 | 4.07335252% |

### The twenty-first site

We extended the radius-two hexagon by a double site at $(3,-1)$ and compared seven singleton positions. With the singleton at $(1,2)$, both outer sites have four neighbors farther away than $\sqrt{13}$, including two in common. A [backtracking search](scripts/search/blocks.py) assigned the qubits on the eleven distant pairs of sites without sharing checks, then filled the remaining slots at random.

Each group used 48 starts with 18,000 swap attempts per start on the selected matrices. Ordinary starts missed the target diameter in both rounds. The first twelve partial assignments gave 45 successes. A set of 630 partial assignments with new seeds gave 47. Increasing the long-pair penalty from 250 to 15,000 gave 48 successes in both rounds. We refined 24 layouts per successful group and ran 64 walks from the top eight in each round. The best edge count rose from 296 to **304**. Every projected check graph remains connected after any single edge deletion. Extra routing cost is zero.

The twelve checks attain the ideal diameter bound on 21 unit triangular lattice sites of capacity two. Continuous optimality remains open. A slightly higher-scoring six-decimal alternative violates unit spacing at five places. The selected version maintains unit spacing at three through ten decimal places. Keep ten for the routing graphs.

## Reproduction

The [seven recovery tables](data/decoder-tables.json) use index $H_Xv+64H_Zu$ for the X and Z masks correcting an error $X^u Z^v$, with row zero in the low bit on each side. Choose a minimum-weight representative, breaking ties by lexicographic support order and then X, Y, Z. Multiplying each recovery by all 4,096 stabilizers gives the successes $a_j$ at weight $j$. For ideal operations and readout the failure probability is

$$P_{\rm fail}=1-\sum_{j=0}^{41}a_j(p/3)^j(1-p)^{41-j}.$$

Run the following commands in this folder with assertions enabled. The first two require only the standard library. The [replay](scripts/search/replay.py) reconstructs all seven archived designs from their seeds and regenerates the selected basis. The optional `--full` run repeats all fourteen matching streams and two rounds of three groups of 48 layout runs and their refinements, skipping other exploratory placements. Tested with Python 3.13.18, NumPy 2.4.6 and Numba 0.68.1. Plotting requires Matplotlib.

```sh
python -B scripts/check.py
python -B scripts/decoder.py
python -B scripts/search/replay.py
python -B scripts/search/replay.py --full
python -B figures/plot.py
```

2,100,000 trials on each side found weight-three witnesses. The [HiGHS certificate](evidence/submission-cert.json) and [independent SAT record](evidence/sat.json) exclude lighter logicals. GPT-6 in Codex assisted with research, programming and writing.
