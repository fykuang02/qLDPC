# [[39,27,3]] bilayer CSS code

[中文](README.zh-CN.md) · [Collection](../../README.md) · [Proof and finite enumeration](proof.md) · [Matrices and coordinates](evidence/submission.json) · [Search note](evidence/submission-note.md)

Feng-Yuan Kuang · Huazhong University of Science and Technology · [@fykuang02](https://github.com/fykuang02) · Solver

**Competition record**  The [submitted file](https://github.com/unitaryfoundation/qldpc-challenge/blob/d8c1b0723487b6cd76e767d58d864ede31b2e8fc/codes/39-27-3.json) matches this archive. PR [#19388](https://github.com/unitaryfoundation/qldpc-challenge/pull/19388) was merged. The [merged file](https://github.com/unitaryfoundation/qldpc-challenge/blob/929cb6c2943f4f43db4dc6b1a405ba73992c1966/codes/39-27-3.json) matches the submission. The [official listing](https://qecchallenge.com/codes/39-27-3.html) shows **g = 0.0369** and r = 3.6056. The official index classifies distance three as `exact`. The local bilayer geometric score is **0.036867646**.

**[CI passed](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52731021195).** The [official receipt](evidence/official-receipt.json) records 4,452,000 fast RIS trials and 50,000 orbit-fold trials with no refutation. The verifier classified the entry as advancing the bilayer CSS frontier. The analytic distance proof is independent of trial count. Literature priority remains unverified.

This design encodes 27 logical qubits in 39 physical qubits. Relative to the [38-qubit design](../38-26-3/README.md), one more physical qubit encodes one more logical qubit. The distance stays at three and all twelve checks still weigh fifteen. Despite adding a site, the ideal triangular check diameter remains $\sqrt{13}$.

- For binary CSS codes with $n\le39,\ k\ge27,\ d\ge3$, even allowing degeneracy, the maximum check weight is at least **15**. Under that cap the minimum number of weight-three logicals is **322**. This design attains both bounds. See the [proof](proof.md).
- Among samples meeting both bounds, we maximized correctable doubles $B_2$, breaking ties by fewer weight-four logicals $L_4$. The selected design corrects **2,874 of 6,669** doubles. An alternative has 42 fewer weight-four logicals and corrects 21 fewer doubles. These secondary comparisons are within the sample.

![Two-layer layout and checks](figures/layout.png)

## Labels and matchings

On each side the six rows must use every singleton, every pair and eighteen triple labels. The two omitted triples must be complementary. Deleting labels 7 and 56 leaves thirteen orbits of size three under simultaneous rotation of two groups of three rows. We fixed the last shift at zero using a cyclic permutation of Z rows. Each of four seeds gave 1,800 orbit permutations and we joined two groups of six shifts on their cross parities. Including repetitions and symmetries, 1,013,497 matchings commuted and 272,822 had disjoint zero-sum triple families. The [spectra](data/spectra.json) count physical Pauli representatives up to phase, excluding stabilizers from the logical counts.

## Layout and decoding

$r$ is the maximum projected check diameter. The local bilayer score is $g=kd^2/(nr^4)$. Edge counts sum nearest-neighbor edges over checks after identifying coincident sites within each check. Failure probabilities assume independent depolarization at $p=0.01$ and ideal readout.

| Design | $L_3$ | $L_4$ | $B_2$ | Diameter $r$ | Local $g$ | Edges | Failure |
|---|---:|---:|---:|---:|---:|---:|---:|
| [Initial](data/initial.json) | 325 | 3,222 | 2,796 | 4.58260090 | 0.014128418 | 208 | 3.66252865% |
| [Initial, placed](data/connected.json) | 325 | 3,222 | 2,796 | 3.60557111 | 0.036867646 | 288 | 3.66252865% |
| [Fewest weight-four logicals](data/dense.json) | 322 | 3,156 | 2,853 | 4.00002200 | 0.024338407 | 309 | 3.61901056% |
| [Ordinary start](data/recovery.json) | 322 | 3,198 | 2,874 | 3.60557111 | 0.036867646 | 278 | 3.60297758% |
| [Singleton tip](data/before.json) | 322 | 3,198 | 2,874 | 3.60557111 | 0.036867646 | 281 | 3.60297758% |
| [Six decimals](data/precision.json) | 322 | 3,198 | 2,874 | 3.60555175 | 0.036868438 | 286 | 3.60297758% |
| [Selected](data/selected.json) | 322 | 3,198 | **2,874** | 3.60557111 | **0.036867646** | 286 | 3.60297758% |

### Where to put the twentieth site

None of the first 420 bilayer placements on two triangular patches achieved the diameter target. No single-layer control achieved diameter four in 42 runs. We extended the radius-two hexagon by adding site $(3,-1)$. Only seven pairs are farther apart than $\sqrt{13}$. Three are antipodal corners and the other four involve the new tip. We put a single qubit there, assigned eight qubits sharing no check with it to the four far sites and enforced the opposite-corner exclusions. This produces an initial state at the target diameter.

All three groups used the same 64 seeds, temperature schedule and 18,000 swap attempts per run on the selected matrices. One ordinary start and 59 tip starts reached the target. Increasing the long-pair penalty from 250 to 15,000 gave 64 successes. After 32 refinements per group the maximum projected edge counts were 278, 281 and 279 respectively. Another 64 walks from the top eight layouts raised the best count to **286**, starting from the tip group with penalty 250. Every check remains connected after deleting any one projected edge. Extra routing cost is zero.

The selected twelve checks attain the ideal diameter bound on twenty sites of the unit triangular lattice with capacity two. The [integer check](scripts/search/rigidity.py) rules out 20,349 subsets. Continuous optimality is open. A slightly higher-scoring six-decimal version violates unit spacing at five places. The selected version maintains unit spacing from three through ten decimal places. Keep ten for the routing graphs.

## Reproduction

The [seven recovery tables](data/decoder-tables.json) use index $H_Xv+64H_Zu$ for the X and Z masks correcting an error $X^u Z^v$, with row zero in the low bit on each side. Choose a minimum-weight representative, breaking ties by lexicographic support order and then X, Y, Z. Multiplying each recovery by all 4,096 stabilizers gives the successes $a_j$ at weight $j$. For ideal operations and readout the failure probability is

$$P_{\rm fail}=1-\sum_{j=0}^{39}a_j(p/3)^j(1-p)^{39-j}.$$

Run the following commands in this folder with assertions enabled. The first two require only the standard library. The [replay](scripts/search/replay.py) reconstructs all seven archived designs from their seeds and regenerates the selected basis. The optional `--full` run repeats all four matching streams and the three groups of 64 layout runs and their refinements, skipping other exploratory placements. Tested with Python 3.13.18, NumPy 2.4.6 and Numba 0.68.1. Plotting requires Matplotlib.

```sh
python -B scripts/check.py
python -B scripts/decoder.py
python -B scripts/search/replay.py
python -B scripts/search/replay.py --full
python -B figures/plot.py
```

2,100,000 trials on each side found weight-three witnesses. The [HiGHS certificate](evidence/submission-cert.json) and [independent SAT record](evidence/sat.json) exclude lighter logicals. GPT-6 in Codex assisted with research, programming and writing.
