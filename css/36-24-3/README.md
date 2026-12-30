# [[36,24,3]] bilayer CSS code

[中文](README.zh-CN.md) · [Collection](../../README.md) · [Proof and finite enumeration](proof.md) · [Matrices and coordinates](evidence/submission.json) · [Search note](evidence/submission-note.md)

Feng-Yuan Kuang · Huazhong University of Science and Technology · [@fykuang02](https://github.com/fykuang02) · Solver

**Competition record**  The [submitted file](https://github.com/unitaryfoundation/qldpc-challenge/blob/22245af1dfbe5ce27ac4f85a4164af9981b56ef6/codes/36-24-3.json) matches this archive. PR [#19334](https://github.com/unitaryfoundation/qldpc-challenge/pull/19334) was merged. The [merged file](https://github.com/unitaryfoundation/qldpc-challenge/blob/902b8f41cf020e0093580a6fa1c427eed9b24c93/codes/36-24-3.json) matches the submission. The [official listing](https://qecchallenge.com/codes/36-24-3.html) shows **g = 0.0355** and r = 3.6056. The official index classifies distance three as `exact`. The local bilayer geometric score is **0.035502320**.

**[CI passed](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52699950406).** The [official receipt](evidence/official-receipt.json) records 4,398,000 fast RIS trials and 50,000 orbit-fold trials with no refutation. The verifier classified the entry as advancing the bilayer CSS frontier. The receipt flags sampling depth. The analytic distance proof is independent of trial count. Literature priority remains unverified.

This design encodes 24 logical qubits in 36 physical qubits at rate **2/3**. Compared with our [35-qubit entry](../35-23-3/README.md), it adds one physical and one logical qubit at distance three. The maximum check weight rises from 13 to 14. The [proof](proof.md) establishes the minimum check cap and the exact tradeoff between total check weight and weight-three logicals.

![Qubit locations and check matrices](figures/layout.png)

## Selecting the code

Under a check cap of 14, the [seven matrix pairs](data/tradeoffs.json) attain the minimum at each sum of independent check weights. The last one was selected for its lower weight-three count.

| Total check weight | 162 | 163 | 164 | 165 | 166 | 167 | 168 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Weight-three logicals | 254 | 252 | 249 | 247 | 244 | 242 | **240** |

At total weight 168 we used twelve column orbits of length three. Four streams of 1,800 permutations produced 717,570 commuting assignments including repeats. Of these, 172,770 reached 240 weight-three logicals with disjoint families of 120 triples per side. We then maximized the number of correctable doubles $B_2$. The winner corrects **2,713 of 5,670**. The lowest sampled $L_4$ was 2,214 and cost 22 correctable doubles. The secondary records apply to the sample. [Full weight spectra](data/spectra.json) count physical Paulis up to phase.

## Layout and decoding

Here $r$ is the maximum projected check diameter, $g=kd^2/(nr^4)$ is the local bilayer score and edges count projected nearest-neighbor pairs separately for each check. The failure probabilities use independent depolarizing noise with $p=0.01$ and perfect readout.

| Design | $L_4$ | $B_2$ | $r$ | Local $g$ | Edges | Failure |
|---|---:|---:|---:|---:|---:|---:|
| [Initial placement](data/initial.json) | 2,298 | 2,619 | 4.00001800 | 0.023437078 | 181 | 2.96321478% |
| [Connected](data/connected.json) | 2,298 | 2,619 | 3.60556750 | 0.035502320 | 250 | 2.96321478% |
| [Best recovery](data/recovery.json) | 2,247 | 2,713 | 3.60556750 | 0.035502320 | 265 | 2.88925132% |
| [Fewest weight-four logicals](data/dense.json) | 2,214 | 2,691 | 3.60556750 | 0.035502320 | 252 | 2.90656192% |
| [Before refinement](data/before.json) | 2,247 | 2,713 | 3.60556750 | 0.035502320 | 274 | 2.88925132% |
| [Six decimals](data/precision.json) | 2,247 | 2,713 | 3.60555175 | 0.035502940 | 276 | 2.88925132% |
| [Selected](data/selected.json) | 2,247 | 2,713 | 3.60556750 | **0.035502320** | **276** | **2.88925132%** |

We compared 585 placements on three triangular patches. We then tested another 104 placements and 96 refinements of the best recovery matching and 24 additional placements of the lowest-$L_4$ alternative. None of the 39 preliminary or 24 additional single-layer runs reached diameter four. Five projected checks started disconnected. Every selected check stays connected after any single edge deletion and incurs zero extra routing cost. For these checks on 18 doubly occupied unit triangular sites the ideal grid attains the diameter bound $\sqrt{13}$. The six-decimal alternative loses unit spacing at five decimals. The selected basis maintains spacing from three through ten decimals. Keep ten to reproduce the graph. Continuous layout optimality remains open.

## Reproduction

The [seven recovery tables](data/decoder-tables.json) use index $H_Xv+64H_Zu$ for the X and Z masks correcting an error $X^u Z^v$, with row zero in the low bit on each side. Choose a minimum-weight representative, breaking ties by lexicographic support order and then X, Y, Z. Multiplying each recovery by all 4,096 stabilizers gives the successes $a_j$ at weight $j$. For ideal operations and readout the failure probability is

$$P_{\rm fail}=1-\sum_{j=0}^{36}a_j(p/3)^j(1-p)^{36-j}.$$

Run the following commands in this folder with assertions enabled. The first two require only the standard library. The optional tradeoff enumeration uses NumPy. The witness generator uses Numba to join the cross parities for four blocks of four shuffled qubits against the five remaining blocks. The [replay](scripts/search/replay.py) reconstructs all seven archived designs from their seeds and regenerates the selected basis. The optional `--full` run repeats all four matching streams, skipping the other exploratory placements. Tested with Python 3.13.18, NumPy 2.4.6 and Numba 0.68.1. Plotting requires Matplotlib.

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
