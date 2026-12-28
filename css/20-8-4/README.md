# [[20,8,4]] CSS code on one layer

[中文](README.zh-CN.md) · [Collection](../../README.md) · [Proof](proof.md) · [Matrices and coordinates](evidence/submission.json) · [Search note](evidence/submission-note.md)

Feng-Yuan Kuang · Huazhong University of Science and Technology · [@fykuang02](https://github.com/fykuang02) · Solver

**Competition record**  PR [#18604](https://github.com/unitaryfoundation/qldpc-challenge/pull/18604) merged on 28 December 2026. The [official listing](https://qecchallenge.com/codes/20-8-4-c.html) shows **g = 0.151** and r = 3.6056. The [merged file](https://github.com/unitaryfoundation/qldpc-challenge/blob/f7e24726b77b5443f3eb35654bc438c8c2eec6e9/codes/20-8-4-c.json) and the [submitted file](https://github.com/unitaryfoundation/qldpc-challenge/blob/e69584196b811ae35c89bd5a1cfd66fc56b267b9/codes/20-8-4-c.json) match this archive. The local single-layer geometric score is **0.151479211**.

**[CI passed](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52289928988).** The [receipt](evidence/official-receipt.json) records 4,110,000 fast RIS trials with no refutation. The verifier found no fingerprint or WL match and classified this code as advancing the single-layer frontier for check weight at most eight.

This code stores eight logical qubits in 20 physical qubits at distance four. All six X and six Z checks have weight eight. Compared with the [earlier single-layer CSS entry by @EthanFeld](https://github.com/unitaryfoundation/qldpc-challenge/blob/b8efcab5e9337b3dfc8c91b7152a05219c3dfbc4/codes/20-8-4.json), this lowers the maximum check weight from ten to eight. The [comparison script](scripts/compare.py) counts 495 physical weight-four logicals in the earlier entry and 330 in this one. This count is invariant under qubit permutations and single-qubit Clifford operations. To reproduce the comparison, pass the pinned earlier JSON file to `python -B scripts/compare.py`.

Our [20-qubit distance-three code](../20-10-3/README.md) encodes two more logical qubits and addresses a different trade-off.

![The 20 physical sites and both check matrices](figures/layout.png)

## Sharp bounds

For binary CSS codes with $n\le20$, $k\ge8$ and $d\ge4$, including degenerate codes, the minimum maximum check weight is **8**. At that cap the minimum number of weight-four logical Paulis is **330**. The [proof](proof.md) first excludes short stabilizers and then counts four-element supports by character sums.

All five examples below have 165 zero-sum quadruples on each side. A quadruple common to both sides also supports a logical YYYY operator. Removing all 29 common supports of the cyclic reference gives exactly **330** weight-four logicals. We count physical Pauli representatives up to phase and exclude stabilizers. The [MILP certificate](evidence/submission-cert.json) and [independent SAT check](evidence/sat.json) establish both distances. Zero-based witnesses act on 1, 2, 9, 10 for X and 1, 4, 8, 9 for Z.

## How we selected the layout

We prioritized the two algebraic bounds, nearest-neighbor connectivity of each check, and a small check diameter. Among the connected layouts with the same ideal diameter we minimized the total number of bridges. Deleting a bridge disconnects a check graph. Edges are counted separately in the twelve graphs.

| Design | Logical quadruples | Correctable doubles | Extra hops | Bridges / edges | Local $g$ | Failure at $p=0.01$ |
|---|---:|---:|---:|---:|---:|---:|
| [Cyclic reference](data/cyclic.json) | 359 | 1,323 | 1 | Disconnected | 0.151479 | 0.45103034% |
| [Fixed basis search](data/fixed.json) | 330 | 1,392 | 0 | 35 / 115 | 0.151479 | 0.38702990% |
| [Competition](data/selected.json) | **330** | **1,392** | **0** | **29 / 119** | 0.151479 | 0.38703301% |
| [Three checks without bridges](data/redundant.json) | 330 | 1,392 | 0 | 32 / 114 | 0.151479 | 0.38702990% |
| [Continuous fit](data/compact.json) | 330 | 1,392 | 23 | Disconnected | 0.169751 | 0.38705168% |

The fixed search and the design with three bridgeless checks give slightly lower failure probabilities at 1% noise than the competition design. We chose the competition design for its lower total bridge count. The continuous fit improves the local geometric score by about 12.1% but adds 23 tree hops. The submitted layout has a near-triangular basis $(144143,989557)/10^6$ and $(-784910,619610)/10^6$. Its minimum separation is 1.000000129809 and its maximum check diameter is $r=3.605551745617$. For one layer $g=4kd^2/(nr^4)$. **Keep all six decimal places.** Rounding to four or five decimals violates the unit-spacing constraint. Geometric optimality over the plane remains open.

## Construction and comparison

1. Start with the six unit labels and fourteen triples in six bits. Require each bit to occur in seven triples. There are 330 such sets in four orbits under bit permutations. Three representatives have minimum nonzero row-space weight eight.
2. Independently sample a representative for each side. Fix ten column pairings, and complete the other ten by matching two groups of five on their binary outer-product sums. The 60,000 partial trials gave 7,184 commuting assignments counting multiplicity. Five had no common zero-sum quadruple. The competition pair comes from seed 200809, trial 9878 counting from zero.
3. On a 37-site triangular lattice compare 500 fixed-basis runs and 540 adaptive runs. Each side has 15 available weight-eight words. Choose independent rows greedily in order of increasing layout cost. After reselecting bases, 189 runs admitted connected layouts of squared diameter at most 13. All had squared diameter 13. Test site swaps on the best 15. The competition layout came from seed 203211. A separate continuous optimization compared 369 starting placements.

The submitted columns record the final basis. Bit zero selects the first row. A change of basis preserves the zero-sum supports and may change the parity of the number of set bits in a column.

## Recovery

The [five recovery tables](data/recovery.json) assume perfect syndrome measurements. For an error $X^u Z^v$ the index is $H_Xv+64H_Zu$, interpreting each half as a six-bit integer. The two entries are the X and Z bit masks. Choose minimum weight first, then support in lexicographic order, then letters X, Y, Z.

Multiplying each of 4,096 leaders by each of 4,096 stabilizers enumerates every successful error once. If $a_j$ is the number of successes at weight $j$, the exact failure probability under independent depolarizing noise is

$$P_{\rm fail}=1-\sum_{j=0}^{20}a_j(p/3)^j(1-p)^{20-j}.$$

These probabilities apply to the fixed recovery tables and ideal readout. They do not include physical circuit or routing noise.

## Reproduce

Run from this directory with Python 3.10 or newer and assertions enabled. The first two checks use only the standard library.

```sh
python -B scripts/check.py
python -B scripts/decoder.py
```

The [replay script](scripts/replay.py) reconstructs the five archived designs. Add `--full` to repeat the placement comparison. Continuous optimization can vary slightly across solver builds. The [plot script](figures/plot.py) reads the submitted coordinates.

```sh
python -B scripts/replay.py --full
python -B figures/plot.py
```

Full replay used Python 3.13, NumPy 2.4.6, Numba 0.68.1 and SciPy. The figure requires Matplotlib. GPT-6 in Codex assisted with the research, software and writing.
