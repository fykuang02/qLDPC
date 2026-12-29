# [[22,10,4]] CSS code on one layer

[中文](README.zh-CN.md) · [Collection](../../README.md) · [Proof](proof.md) · [Matrices and coordinates](evidence/submission.json) · [Search note](evidence/submission-note.md)

Feng-Yuan Kuang · Huazhong University of Science and Technology · [@fykuang02](https://github.com/fykuang02) · Solver

**Competition record**  PR [#19038](https://github.com/unitaryfoundation/qldpc-challenge/pull/19038) was merged. The [merged file](https://github.com/unitaryfoundation/qldpc-challenge/blob/b3a985867ead65fabafe51b6f7b5afd191d2c7c5/codes/22-10-4.json) and the [submitted file](https://github.com/unitaryfoundation/qldpc-challenge/blob/a20ce0e3f22e05741a81ec87cb384ba26f00caff/codes/22-10-4.json) match this archive. The [official listing](https://qecchallenge.com/codes/22-10-4.html) shows **g = 0.172** and r = 3.6056. The local single-layer geometric score is **0.172135467**.

**[CI passed](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52562170017).** The [receipt](evidence/official-receipt.json) records 4,146,000 fast RIS trials with no refutation. The verifier found no exact or WL match and classified the entry as advancing the single-layer CSS frontier in the weight-nine-and-above division.

This code stores ten logical qubits in 22 physical qubits at distance four. The [20-qubit distance-four design](../20-8-4/README.md) encodes eight. Both use six checks of each type. Moving to 22 qubits raises the smallest possible maximum check weight from eight to ten. The [22-qubit distance-three design](../22-12-3/README.md) encodes twelve.

![The 22 physical sites and the X and Z check matrices](figures/layout.png)

## Three sharp bounds

For **binary CSS codes** with $n\le 22$, $k\ge 10$ and $d\ge 4$, including degenerate codes, our [proof](proof.md) forces $n=22$, $k=10$ and two ranks of six. The selected design attains three lower bounds simultaneously.

| Quantity | Lower bound | How the design attains it |
|---|---:|---|
| Maximum check weight | 10 | Three checks of weight eight and three of weight ten on each side |
| Total check weight | 108 | 54 nonzero entries in each check matrix |
| Physical weight-four logical Paulis | 504 | 252 pure X, 252 pure Z, no mixed operators |

We count physical representatives separately, ignoring phase and excluding stabilizers. A common zero-sum four-set of the two column lists contributes an additional YYYY logical. Eliminating the nine common sets of our first completion lowered the weight-four count from 513 to 504. The [MILP certificate](evidence/submission-cert.json) and [independent SAT result](evidence/sat.json) give exact distance four on both sides. The recorded upper-bound witnesses act on sites 10, 11, 17, 18 for X and 12, 15, 18, 21 for Z, indexed from zero.

## Choosing the checks and layout

We sampled 10,000 partial pairings, split the remaining twelve columns into two groups of six and matched their contributions to the commutation constraints, and found ten disjoint pairs of four-set families among 133,551 completions counted with multiplicity. Two rounds of swaps preserving commutation expanded the sample to 483 distinct Z orders. Of these, 102 had the lowest observed weight-five count of **642**. This is an observation within this search. The proof establishes optimality for the three quantities above.

All five archived designs have connected checks, zero extra tree hops and the same local geometric score to nine decimals. Each bridge is an edge whose removal disconnects the nearest-neighbor graph of that check. We count edges separately in each graph. We prioritized the weight-four minimum, then weight five among those designs, then connectivity and diameter, then total check weight and bridges.

| Design | Weight four | Weight five | Total weight | Bridges / edges | Correctable doubles | Failure at $p=0.01$ |
|---|---:|---:|---:|---:|---:|---:|
| [First completion](data/initial.json) | 513 | 624 | 116 | 37 / 149 | 1,654 | 0.51260577% |
| [Disjoint four-sets](data/paired.json) | 504 | 642 | 114 | 50 / 134 | 1,679 | 0.48992298% |
| [Moderate weight penalty](data/balanced.json) | 504 | 642 | 112 | 38 / 142 | 1,679 | 0.48992603% |
| [Fewest bridges](data/bridges.json) | 504 | 642 | 120 | 22 / 173 | 1,679 | 0.48990468% |
| **[Selected](data/selected.json)** | **504** | **642** | **108** | **41 / 129** | **1,679** | **0.48991078%** |

For the selected placement, exchanging sites 6 and 18 reduced the bridge count from 43 to 41 at fixed total weight. The alternative with 22 bridges has a slightly lower failure probability at $p=0.01$ and uses 12 more incidences. The minimum spacing is 1.000000129809 and the maximum check diameter is 3.605551745617. **Keep six decimal places.** Rounding to five lowers the spacing to 0.999994212483. We found no connected layout at squared diameter 12 in 132 lattice trials. A continuous fit from 140 starts did not improve on $\sqrt{13}$ within numerical accuracy. Planar optimality remains open.

## Decoder and noise model

The [five recovery tables](data/recovery.json) assume perfect syndrome measurements. For an error $X^u Z^v$ the index is $H_Xv+64H_Zu$, interpreting each half as a six-bit integer with row zero as the low bit. The entries are X and Z masks. Choose minimum weight first, then the lexicographically earliest support, then letters X, Y, Z. When the weight-four bound is attained, **any** minimum-weight recovery corrects exactly **1,679 of 2,079** doubles.

Multiplying each of 4,096 leaders by each of 4,096 stabilizers enumerates every successful error once. If $a_j$ counts successes of weight $j$, the exact failure probability for independent depolarizing noise is

$$P_{\rm fail}=1-\sum_{j=0}^{22}a_j(p/3)^j(1-p)^{22-j}.$$

The displayed probabilities use the fixed decoder and exclude circuit and measurement noise.

## Reproduce

Run from this directory with assertions enabled. The first two checks require only the Python 3.10+ standard library.

```sh
python -B scripts/check.py
python -B scripts/decoder.py
```

The [search replay](scripts/search/replay.py) reconstructs the five archived designs. Add `--full` to regenerate the initial sample and repeat the two rounds of column swaps. The [figure](figures/plot.py) reads the submitted coordinates.

```sh
python -B scripts/search/replay.py
python -B figures/plot.py
```

Replay used Python 3.13.18, NumPy 2.4.6 and Numba 0.68.1. We used SciPy 1.17.1 to compare continuous layouts. The plot requires Matplotlib. GPT-6 in Codex assisted with research, software and writing.
