# [[38,26,3]] bilayer CSS code

[中文](README.zh-CN.md) · [Collection](../../README.md) · [Proof and finite enumeration](proof.md) · [Matrices and coordinates](evidence/submission.json) · [Search note](evidence/submission-note.md)

Feng-Yuan Kuang · Huazhong University of Science and Technology · [@fykuang02](https://github.com/fykuang02) · Solver

**Competition record**  The [submitted file](https://github.com/unitaryfoundation/qldpc-challenge/blob/d5885ed530652fa0450d9cec624e2a7f7c054cf5/codes/38-26-3.json) matches this archive. PR [#19368](https://github.com/unitaryfoundation/qldpc-challenge/pull/19368) was merged. The [merged file](https://github.com/unitaryfoundation/qldpc-challenge/blob/e8d1c3e8b31c9fbcd47839ee7052ba2c4ad8f39a/codes/38-26-3.json) matches the submission. The [official listing](https://qecchallenge.com/codes/38-26-3.html) shows **g = 0.0364** and r = 3.6056. The official index classifies distance three as `exact`. The local bilayer geometric score is **0.036436620**.

**[CI passed](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52719634955).** The [official receipt](evidence/official-receipt.json) records 4,434,000 fast RIS trials and 50,000 orbit-fold trials with no refutation. The verifier classified the entry as advancing the bilayer CSS frontier. The analytic distance proof is independent of trial count. Literature priority remains unverified.

This design encodes 26 logical qubits in 38 physical qubits. Relative to the [37-qubit design](../37-25-3/README.md), one more physical qubit encodes one more logical qubit. The distance stays at three and maximum check weight rises from 14 to 15.

- For binary CSS codes with $n\le38,\ k\ge26,\ d\ge3$, even allowing degeneracy, the maximum check weight is at least **15**. Under that cap the minimum number of weight-three logicals is **280**. This design attains both bounds. See the [proof and enumeration](proof.md).
- Among matches meeting both bounds, we maximized correctable doubles $B_2$, breaking ties by fewer weight-four logicals $L_4$. The selected design corrects **2,895 of 6,327** doubles. An alternative has 25 fewer weight-four logicals and corrects 12 fewer doubles. These secondary comparisons are within the sample.

![Two-layer layout and checks](figures/layout.png)

## Why use the full check budget?

Raising the total weight of six independent rows per side from 87 to 90 lowers the minimum number of zero-sum triples on that side from 149 to 140. Exactly fifteen of 172,230 feasible sets attain 140. They use six singletons, twelve pairs and all twenty triples. The three omitted pairs form a perfect matching.

Simultaneous rotation of two groups of three rows partitions the chosen set into twelve orbits of size three and two fixed columns. For each of four seeds we drew 1,800 orbit permutations and joined two groups of six orbit shifts on their cross parities. Including repetitions and symmetries, 800,190 matchings commuted and 233,304 had disjoint zero-sum triple families. The [spectra](data/spectra.json) count physical Pauli representatives up to phase, excluding stabilizers from the logical counts.

## Layout and decoding

$r$ is the maximum projected check diameter. The local bilayer score is $g=kd^2/(nr^4)$. Edge counts sum nearest-neighbor edges over checks after identifying coincident sites within each check. Failure probabilities assume independent depolarization at $p=0.01$ and ideal readout.

| Design | $L_3$ | $L_4$ | $B_2$ | Diameter $r$ | Local $g$ | Edges | Failure |
|---|---:|---:|---:|---:|---:|---:|---:|
| [Initial](data/initial.json) | 280 | 2,923 | 2,775 | 4.00001720 | 0.024053863 | 222 | 3.39505908% |
| [Initial, placed](data/connected.json) | 280 | 2,923 | 2,775 | 3.60556678 | 0.036436620 | 271 | 3.39505908% |
| [Fewest weight-four logicals](data/dense.json) | 280 | 2,821 | 2,883 | 3.60556678 | 0.036436620 | 286 | 3.31177087% |
| [Corner start](data/before.json) | 280 | 2,846 | 2,895 | 3.60556678 | 0.036436620 | 290 | 3.30251663% |
| [Random start, original spacing](data/recovery.json) | 280 | 2,846 | 2,895 | 3.60556750 | 0.036436591 | 293 | 3.30251663% |
| [Six decimals](data/precision.json) | 280 | 2,846 | 2,895 | 3.60555175 | 0.036437228 | 293 | 3.30251663% |
| [Selected](data/selected.json) | 280 | 2,846 | **2,895** | 3.60556678 | **0.036436620** | 293 | 3.30251663% |

### Do corner starts help?

The screen covered 420 bilayer placements across two triangular patches. None of 42 single-layer controls achieved diameter four. With the selected checks on 19 doubly occupied sites of the unit triangular lattice the optimal diameter is $\sqrt{13}$. Only the radius-two hexagon attains it up to translation. Continuous optimality remains open.

Only the three antipodal corner pairs exceed the diameter target. Nine blocks of two pairs of qubits have no check crossing between the pairs, ignoring an exchange of endpoints. Fourteen selections of three blocks use twelve different qubits. Hexagon symmetry fixes the order of the three axes and the first orientation, leaving $14\times4=56$ assignments.

Both groups used the same 56 seeds, temperature schedule and 18,000 swap attempts per run. Five ordinary starts and 53 corner starts met the diameter target. After 32 refinements per group, the best ordinary start had 293 projected edges and the best corner start had 290. We selected the ordinary start. Every projected check stays connected after deleting any single edge. The extra routing cost is zero. The slightly higher-scoring six-decimal version violates unit spacing when rounded to five places. The selected version maintains unit spacing at all precisions from three through ten decimal places. Preserve ten places for the routing graphs.

## Reproduction

The [seven recovery tables](data/decoder-tables.json) use index $H_Xv+64H_Zu$ for the X and Z masks correcting an error $X^u Z^v$, with row zero in the low bit on each side. Choose a minimum-weight representative, breaking ties by lexicographic support order and then X, Y, Z. Multiplying each recovery by all 4,096 stabilizers gives the successes $a_j$ at weight $j$. For ideal operations and readout the failure probability is

$$P_{\rm fail}=1-\sum_{j=0}^{38}a_j(p/3)^j(1-p)^{38-j}.$$

Run the following commands in this folder with assertions enabled. The first two require only the standard library. The [replay](scripts/search/replay.py) reconstructs all seven archived designs from their seeds and regenerates the selected basis. The optional `--full` run repeats all four matching streams and the 56 versus 56 layout comparison, skipping other exploratory placements. Tested with Python 3.13.18, NumPy 2.4.6 and Numba 0.68.1. Plotting requires Matplotlib.

```sh
python -B scripts/check.py
python -B scripts/decoder.py
python -B scripts/search/replay.py
python -B scripts/search/replay.py --full
python -B figures/plot.py
```

2,100,000 trials on each side found weight-three witnesses. The [HiGHS certificate](evidence/submission-cert.json) and [independent SAT record](evidence/sat.json) exclude lighter logicals. GPT-6 in Codex assisted with research, programming and writing.
