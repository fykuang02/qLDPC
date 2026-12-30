# [[34,22,3]] bilayer CSS code

[中文](README.zh-CN.md) · [Collection](../../README.md) · [Proof and finite enumeration](proof.md) · [Matrices and coordinates](evidence/submission.json) · [Search note](evidence/submission-note.md)

Feng-Yuan Kuang · Huazhong University of Science and Technology · [@fykuang02](https://github.com/fykuang02) · Solver

**Competition record**  The [submitted file](https://github.com/unitaryfoundation/qldpc-challenge/blob/c11d497d46b41598c2dc61bb5e3860d36a602750/codes/34-22-3.json) matches this archive. PR [#19326](https://github.com/unitaryfoundation/qldpc-challenge/pull/19326) was merged. The [merged file](https://github.com/unitaryfoundation/qldpc-challenge/blob/9b532f806f9c2fa2f5f9a5909c29cfb1ef15e419/codes/34-22-3.json) matches the submission. The [official listing](https://qecchallenge.com/codes/34-22-3.html) shows **g = 0.0345** and r = 3.6056. The official index classifies distance three as `exact`. The local bilayer geometric score is **0.034458134**.

**[CI passed](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52684321360).** The [official receipt](evidence/official-receipt.json) records 4,362,000 fast RIS trials and 50,000 orbit-fold trials with no refutation. The verifier classified the entry as advancing the bilayer CSS frontier. The receipt flags sampling depth. The analytic distance proof is independent of trial count. Literature priority remains unverified.

This design encodes 22 logical qubits in 34 physical qubits. Compared with our [33-qubit entry](../33-21-3/README.md), one extra physical qubit adds one logical qubit at the same distance and the same minimum count of **196** weight-three logicals. Each of the twelve checks now touches thirteen qubits. The [proof](proof.md) establishes the minimum cap and the full tradeoff between total check weight and weight-three logicals.

![Qubit locations and check matrices](figures/layout.png)

## Selecting the code

Under a check cap of 13, the [seven matrix pairs](data/tradeoffs.json) attain the minimum at each sum of independent check weights. The last one was selected for its lower weight-three count.

| Total check weight | 150 | 151 | 152 | 153 | 154 | 155 | 156 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Weight-three logicals | 214 | 211 | 208 | 205 | 202 | 200 | **196** |

For the last column, we searched four streams of 6,000 permutations of eleven length-three orbits plus a fixed qubit. Of 1,031,706 commuting assignments including repeats, 427,611 reached 196. We then maximized the number of correctable doubles $B_2$ in the sample. The winner corrects **2,569 of 5,049**. The smallest sampled $L_4$ was 1,787 and cost 36 correctable doubles. These secondary records are sample results. [Full weight spectra](data/spectra.json) count physical Paulis up to phase.

## Layout and decoding

Here $r$ is the maximum projected check diameter, $g=kd^2/(nr^4)$ is the local bilayer score and edges count projected nearest-neighbor pairs separately for each check. The failure probabilities use independent depolarizing noise with $p=0.01$ and perfect readout.

| Design | $L_4$ | $B_2$ | $r$ | Local $g$ | Edges | Failure |
|---|---:|---:|---:|---:|---:|---:|
| [Initial placement](data/initial.json) | 1,874 | 2,464 | 4.00001800 | 0.022747752 | 154 | 2.55285710% |
| [Connected](data/connected.json) | 1,874 | 2,464 | 3.60556750 | 0.034458134 | 249 | 2.55285710% |
| [Best recovery](data/recovery.json) | 1,814 | 2,569 | 3.60556750 | 0.034458134 | 252 | 2.46856085% |
| [Fewest weight-four logicals](data/dense.json) | 1,787 | 2,533 | 3.60556750 | 0.034458134 | 236 | 2.49746242% |
| [Before refinement](data/before.json) | 1,814 | 2,569 | 3.60556750 | 0.034458134 | 259 | 2.46856085% |
| [Six decimals](data/precision.json) | 1,814 | 2,569 | 3.60555175 | 0.034458736 | 263 | 2.46856085% |
| [Selected](data/selected.json) | 1,814 | 2,569 | 3.60556750 | **0.034458134** | **263** | **2.46856085%** |

We evaluated 675 placements on three triangular patches, another 156 on the winning matching and 144 refinements. No sampled single-layer run reached diameter four in 45 preliminary and 24 additional controls. Five projected checks started disconnected. In the selected placement each of the twelve stays connected after any single edge deletion and the routing overhead is zero. The ideal grid reaches the diameter bound $\sqrt{13}$ for these checks on 17 doubly occupied unit triangular sites. The six-decimal alternative loses unit spacing at five decimals. The selected basis maintains spacing when rounded to 3 through 10 decimals. Keep all ten to reproduce the graph. Continuous layout optimality remains open.

## Reproduction

The [seven recovery tables](data/decoder-tables.json) use index $H_Xv+64H_Zu$ for the X and Z masks correcting an error $X^u Z^v$, with row zero in the low bit on each side. Choose a minimum-weight representative, breaking ties by lexicographic support order and then X, Y, Z. Multiplying each recovery by all 4,096 stabilizers gives the successes $a_j$ at weight $j$. For ideal operations and readout the failure probability is

$$P_{\rm fail}=1-\sum_{j=0}^{34}a_j(p/3)^j(1-p)^{34-j}.$$

Run the following commands in this folder with assertions enabled. The first two require only the standard library. The optional tradeoff enumeration uses NumPy. The witness generator uses Numba to match the six lighter constructions by joining 36-bit cross parities on shuffled blocks of four qubits and one final pair. The [replay](scripts/search/replay.py) reconstructs all seven archived designs from their seeds and regenerates the selected basis. The optional `--full` run repeats all four matching streams, skipping the other exploratory placements. Tested with Python 3.13.18, NumPy 2.4.6 and Numba 0.68.1. Plotting requires Matplotlib.

```sh
python -B scripts/check.py
python -B scripts/decoder.py
python -B scripts/tradeoffs.py --full
python -B scripts/search/witnesses.py
python -B scripts/search/replay.py
python -B scripts/search/replay.py --full
python -B figures/plot.py
```

One million trials on each side found weight-three witnesses. The [HiGHS certificate](evidence/submission-cert.json) and [independent SAT record](evidence/sat.json) exclude lighter logicals. GPT-6 in Codex assisted with research, programming and writing.
