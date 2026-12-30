# [[40,28,3]] bilayer CSS code

[中文](README.zh-CN.md) · [Collection](../../README.md) · [Proof and finite enumeration](proof.md) · [Matrices and coordinates](evidence/submission.json) · [Search note](evidence/submission-note.md)

Feng-Yuan Kuang · Huazhong University of Science and Technology · [@fykuang02](https://github.com/fykuang02) · Solver

**Competition record**  The [submitted file](https://github.com/unitaryfoundation/qldpc-challenge/blob/ccf7a4bdd484d7bdf1e23e52d31a5ad05f94d556/codes/40-28-3.json) matches this archive. PR [#19392](https://github.com/unitaryfoundation/qldpc-challenge/pull/19392) was merged. The [merged file](https://github.com/unitaryfoundation/qldpc-challenge/blob/8ee86ec68fa3d8978afd11361f02f74481d87839/codes/40-28-3.json) matches the submission. The [official listing](https://qecchallenge.com/codes/40-28-3.html) shows **g = 0.0373** and r = 3.6056. The official index classifies distance three as `exact`. The local bilayer geometric score is **0.037277286**.

**[CI passed](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52739083978).** The [official receipt](evidence/official-receipt.json) records 4,470,000 fast RIS trials and 50,000 orbit-fold trials with no refutation. The verifier classified the entry as advancing the bilayer CSS frontier. The analytic distance proof is independent of trial count. Literature priority remains unverified.

This design encodes 28 logical qubits in 40 physical qubits. Filling the last vacancy of the [39-qubit patch](../39-27-3/README.md) adds one logical qubit and retains the ideal triangular check diameter $\sqrt{13}$. Each of the twelve checks now weighs sixteen, up from fifteen.

- For binary CSS codes with $n\le40,\ k\ge28,\ d\ge3$, allowing degeneracy, the maximum check weight is at least **16**. Under that cap the minimum weight-three logical count is **334**. This design attains both bounds. See the [proof](proof.md).
- Among samples meeting both bounds, we prioritized diameter, connectivity and coordinate stability, then the number of correctable doubles $B_2$ and nearest-neighbor edges. The selected version corrects **2,999 of 7,020 doubles**. Another design at the same diameter has 24 fewer weight-four logicals, corrects one fewer double and has 19 fewer edges. Secondary comparisons apply only to the sample.

![Two-layer layout and checks](figures/layout.png)

## Labels and matchings

Of 21,741 feasible single-side label sets, 105 attain the minimum of 167 zero-sum triples. Two simultaneous three-cycles preserve 27 sets, none minimal. We exchanged the low and high three bits instead. Starting with labels of weights one through three, omit 18 and 36 or 6 and 48, then add 54. These two choices leave two and four fixed labels respectively.

Each of 19 seeds gives 55,000 permutations of paired orbits and of fixed labels. Solving binary linear systems for the orbit orientations yields 1,951,232 commuting matches including repetitions and symmetries. Of these, 228,654 have disjoint triple supports. The [spectra](data/spectra.json) count physical Pauli representatives modulo phase and exclude stabilizers from logical counts.

## Layout and decoding

$r$ is the maximum projected check diameter. The local bilayer score is $g=kd^2/(nr^4)$. Edge counts sum nearest-neighbor edges over checks after identifying coincident sites within each check. Failure probabilities assume independent depolarization at $p=0.01$ and ideal readout.

| Design | $L_3$ | $L_4$ | $B_2$ | Diameter $r$ | Local $g$ | Edges | Failure |
|---|---:|---:|---:|---:|---:|---:|---:|
| [Initial](data/initial.json) | 339 | 3,509 | 2,974 | 4.58260090 | 0.014285400 | 199 | 3.81564237% |
| [Lower weight-four count](data/connected.json) | 334 | 3,512 | 2,998 | 3.60557111 | 0.037277286 | 314 | 3.79750220% |
| [Fewest weight-four logicals](data/dense.json) | 334 | 3,493 | 2,999 | 4.35892292 | 0.017451140 | 311 | 3.79674636% |
| [Most doubles corrected](data/recovery.json) | 334 | 3,509 | 3,019 | 4.00002200 | 0.024608834 | 341 | 3.78162955% |
| [High penalty](data/before.json) | 334 | 3,536 | 2,999 | 3.60557111 | 0.037277286 | 329 | 3.79674636% |
| [Six decimals](data/precision.json) | 334 | 3,536 | 2,999 | 3.60555175 | 0.037278087 | 333 | 3.79674636% |
| [Selected](data/selected.json) | 334 | 3,536 | **2,999** | 3.60557111 | **0.037277286** | 333 | 3.79674636% |

### Filling the last vacancy

A radius-two hexagon plus $(3,-1)$ has twenty sites. Seven pairs are farther apart than $\sqrt{13}$. Three are antipodal corners and four involve the tip. We chose two qubits for the tip and eight sharing no check with either of them for the four distant sites, while enforcing the corner exclusions.

With the same 32 seeds and 18,000 swap attempts per run on the selected matrices, two ordinary starts and 31 initialized starts attained the target diameter. Raising the long-pair penalty from 250 to 15,000 gave 32 successes. After 16 refinements per group, maximum edge counts were 324, 326 and 329 respectively. Another 64 walks from the top eight layouts raised the best count to **333**, from an initialized start with penalty 250. Every projected check graph remains connected after any single edge deletion. Extra routing cost is zero.

The twelve checks attain the ideal diameter bound on twenty full sites of the unit triangular lattice. Continuous optimality remains open. A slightly higher-scoring six-decimal alternative violates unit spacing at five places. The selected version maintains unit spacing at three through ten decimal places. Keep ten for the routing graphs.

## Reproduction

The [seven recovery tables](data/decoder-tables.json) use index $H_Xv+64H_Zu$ for the X and Z masks correcting an error $X^u Z^v$, with row zero in the low bit on each side. Choose a minimum-weight representative, breaking ties by lexicographic support order and then X, Y, Z. Multiplying each recovery by all 4,096 stabilizers gives the successes $a_j$ at weight $j$. For ideal operations and readout the failure probability is

$$P_{\rm fail}=1-\sum_{j=0}^{40}a_j(p/3)^j(1-p)^{40-j}.$$

Run the following commands in this folder with assertions enabled. The first two require only the standard library. The [replay](scripts/search/replay.py) reconstructs all seven archived designs from their seeds and regenerates the selected basis. The optional `--full` run repeats all nineteen matching streams and the three groups of 32 layout runs and their refinements, skipping other exploratory placements. Tested with Python 3.13.18, NumPy 2.4.6 and Numba 0.68.1. Plotting requires Matplotlib.

```sh
python -B scripts/check.py
python -B scripts/decoder.py
python -B scripts/search/replay.py
python -B scripts/search/replay.py --full
python -B figures/plot.py
```

2,100,000 trials on each side found weight-three witnesses. The [HiGHS certificate](evidence/submission-cert.json) and [independent SAT record](evidence/sat.json) exclude lighter logicals. GPT-6 in Codex assisted with research, programming and writing.
