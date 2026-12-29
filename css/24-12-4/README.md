# [[24,12,4]] CSS code on one layer

[中文](README.zh-CN.md) · [Collection](../../README.md) · [Proof](proof.md) · [Matrices and coordinates](evidence/submission.json) · [Search note](evidence/submission-note.md)

Feng-Yuan Kuang · Huazhong University of Science and Technology · [@fykuang02](https://github.com/fykuang02) · Solver

**Competition record**  PR [#19059](https://github.com/unitaryfoundation/qldpc-challenge/pull/19059) was merged. The [merged file](https://github.com/unitaryfoundation/qldpc-challenge/blob/a8d7be304dbe3bb636d9dfb496aa53f9b4227e58/codes/24-12-4-c.json) and the [submitted file](https://github.com/unitaryfoundation/qldpc-challenge/blob/1ca933786fda82581babe62127f87ba46244241a/codes/24-12-4-c.json) match this archive. The [official listing](https://qecchallenge.com/codes/24-12-4-c.html) shows **g = 0.125** and r = 4.0. The local single-layer geometric score is **0.125**.

**[CI passed](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52575470361).** The [receipt](evidence/official-receipt.json) records 4,182,000 fast RIS trials with no refutation. The verifier found no exact or WL match and classified the entry as advancing the single-layer CSS frontier in the weight-nine-and-above division.

This design encodes twelve logical qubits in 24 physical qubits at distance four. The [22-qubit design](../22-10-4/README.md) encodes ten with the same maximum check weight. The [24-qubit distance-three design](../24-14-3/README.md) encodes fourteen.

![Single-layer placement of the 24 qubits and both check matrices](figures/layout.png)

## What is optimal?

Our [proof](proof.md) applies to **binary CSS codes** with $n\le 24$, $k\ge 12$ and $d\ge 4$, including degenerate codes. These conditions force both check ranks to be six, $n=24$, $k=12$ and $d=4$. The selected design attains four bounds simultaneously.

| Quantity | Bound | How this design reaches it |
|---|---:|---|
| Maximum check weight | At least 10 | All generators have weight ten |
| Total check weight | At least 120 | Six generators on each side |
| Physical weight-four logical Paulis | At least 732 | 366 pure X, 366 pure Z and no mixed operators |
| Correctable double errors with perfect readout | At most 1,994 of 2,484 | All 276 YY errors have different syndromes |

We count physical Pauli representatives up to phase, excluding stabilizers. A zero-sum four-set shared by both column families supports a logical YYYY. Each shared set increases the weight-four count by one. The [MILP certificate](evidence/submission-cert.json) and the independent [SAT check](evidence/sat.json) give exact distance four in each sector. The stored X witness uses sites 0, 8, 9, 19 and the Z witness uses 1, 2, 12, 13. Site numbering starts at zero.

### Comparison with earlier entries

The two earlier CSS entries by [@enk100](https://github.com/enk100) in the QEC Challenge are unrestricted. The [original](https://github.com/unitaryfoundation/qldpc-challenge/blob/5359896ecd4e0abb3e490960218431031b4dd09e/codes/24-12-4.json) has 798 weight-four logical Paulis. The [weight-ten entry](https://github.com/unitaryfoundation/qldpc-challenge/blob/5359896ecd4e0abb3e490960218431031b4dd09e/codes/24-12-4-b.json) has 771. Physical logical weight counts are invariant under single-qubit Clifford transformations and qubit permutations, so neither can be transformed into this design by those operations. To reproduce the counts, supply the two pinned files in that order to [the comparison script](scripts/compare.py).

## From column pairings to a layout

We sampled 8,400 partial assignments and completed each by matching two groups of six columns under the commutation equations. Among 117,479 completions counting multiplicity, 62 shared at most three zero-sum four-sets. None had disjoint four-set families. Three rounds of commutation-preserving exchanges found 528 distinct Z orders with disjoint families. Of those, 491 had the lowest observed weight-five count of **1,056** and the other 37 had 1,064. These are sampled orders, some of which may be equivalent.

| Version | Weight four | Weight five | Corrected doubles | Extra tree hops | Local $g$ | Failure at $p=0.01$ |
|---|---:|---:|---:|---:|---:|---:|
| [First completion](data/initial.json) | 741 | 1,012 | 1,968 | 1 | 0.125 | 0.62639923% |
| [One shared set](data/paired.json) | 733 | 1,052 | 1,991 | 1 | 0.125 | 0.60597013% |
| [Smallest diameter](data/compact.json) | 732 | 1,056 | 1,994 | 23 | 0.133948509 | 0.60330703% |
| [First connected](data/connected.json) | 732 | 1,056 | 1,994 | 0 | 0.125 | 0.60331002% |
| **[Selected](data/selected.json)** | **732** | **1,056** | **1,994** | **0** | **0.125** | **0.60331002%** |

We prioritized the weight-four bound, then weight five among designs attaining that bound. For the layout we required nearest-neighbor connectivity within each check before comparing diameter and bridge count. We tried 880 lattice starts and continuous fits. The smallest diameter found was 3.931452416, with 23 extra tree hops. Six placements connected all twelve checks at diameter four. The first had 51 bridges in 144 edges and the selected one has **47 in 145**. We count edges separately in each check. Removing a bridge disconnects that check. The routing cost is a geometric diagnostic. The layout and weight-five count have no claimed global optimality.

### Precision matters at the radius limit

Map grid indices $(i,j)$ to $(i/2+j,\sqrt{3}i/2)$ and rotate by $1565786\pi/4000000$ counterclockwise. The exact squared lengths on this lattice are $a^2+ab+b^2$ for differences $(a,b)$. The selected sites have minimum spacing one and maximum check diameter four. Both are exactly at the single-layer limits.

We compared rotations on a grid of two million angles per quarter turn. This rotation preserves the class and zero extra tree hops when coordinates are rounded to eight through twelve decimals under the verifier's $10^{-9}$ tolerances. At seven decimals the spacing is too small. **Keep the supplied coordinates at full precision.**

## Decoder

The [five recovery tables](data/recovery.json) assume perfect syndrome measurements. For a Pauli $X^uZ^v$ the index is $H_Xv+64H_Zu$, reading each half as a six-bit integer with row zero as the low bit. Entries are X and Z masks. We choose minimum weight, then lexicographic support, then letters X, Y, Z.

Each of 4,096 leaders multiplied by each of 4,096 stabilizers gives one distinct correctable error. Let $a_j$ count the successful errors at weight $j$. For independent depolarizing noise the exact failure probability is

$$P_{\rm fail}=1-\sum_{j=0}^{24}a_j(p/3)^j(1-p)^{24-j}.$$

The table uses this fixed decoder. It excludes physical gate and measurement noise.

## Reproduction

From this directory, use Python 3.10 or newer with assertions enabled. The first two commands use only the standard library.

```sh
python -B scripts/check.py
python -B scripts/decoder.py
python -B scripts/search/replay.py --full
python -B figures/plot.py
```

The [replay](scripts/search/replay.py) repeats all seven sampling batches, the three exchange rounds and the five archived placements. Omitting `--full` starts with the [retained pairings](scripts/search/starts.json). The continuous fit can vary across solver builds. We tested Python 3.13.18, NumPy 2.4.6, Numba 0.68.1 and SciPy 1.17.1. The figure requires Matplotlib. GPT-6 in Codex assisted with research, software and writing.
