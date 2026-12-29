# [[26,14,4]] bilayer CSS code

[中文](README.zh-CN.md) · [Collection](../../README.md) · [Proof](proof.md) · [Matrices and coordinates](evidence/submission.json) · [Search note](evidence/submission-note.md)

Feng-Yuan Kuang · Huazhong University of Science and Technology · [@fykuang02](https://github.com/fykuang02) · Solver

**Competition record**  PR [#19078](https://github.com/unitaryfoundation/qldpc-challenge/pull/19078) was merged. The [merged file](https://github.com/unitaryfoundation/qldpc-challenge/blob/b78a0cb70676452b6a4d29ee48591c067ab170e9/codes/26-14-4.json) and the [submitted file](https://github.com/unitaryfoundation/qldpc-challenge/blob/c3022ae09fa8307e4ac38693dd5b55783b5e7eee/codes/26-14-4.json) match this archive. The [official listing](https://qecchallenge.com/codes/26-14-4.html) shows **g = 0.106** and r = 3.0. The local bilayer geometric score is **0.106362718**.

**[CI passed](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52583200591).** The [receipt](evidence/official-receipt.json) records 4,218,000 fast RIS trials with no refutation. The verifier found no exact or WL match and classified the entry as advancing the bilayer CSS frontier in the weight-nine-and-above division.

This design encodes fourteen logical qubits in 26 physical qubits at distance four. Compared with the [24-qubit single-layer code](../24-12-4/README.md), it gains two logical qubits for two additional physical qubits. The heaviest check grows from ten to twelve. At the same physical length, the [distance-three code](../26-16-3/README.md) encodes sixteen logical qubits.

![Fourteen sites in the bilayer layout and both check matrices, with two example checks highlighted](figures/layout.png)

## Which bounds are sharp?

The [proof](proof.md) covers binary CSS codes with $n\le 26$, $k\ge 14$ and $d\ge 4$, including degenerate codes. These constraints force both check ranks to equal six and $n=26$, $k=14$, $d=4$. We count physical logical Paulis up to global phase, exclude stabilizers and distinguish physical representatives of the same logical action.

| Quantity | Bound | How this design attains it |
|---|---:|---|
| Maximum check weight | At least 12 | One check of weight ten and five of weight twelve per side |
| Total check weight | At least 140 | 70 per side |
| Weight-four logical count $L_4$ | At least 1,030 | 515 pure X, 515 pure Z and no mixed terms |
| Weight-five logical count $L_5$ when $L_4=1030$ | Either 1,640 or 1,648 | The unique weight-ten words have disjoint supports, giving 1,640 |
| Double errors corrected with ideal readout | At most 2,337 of 2,925 | All 325 YY errors have distinct syndromes |

**The weight-five bound is conditional.** The first pairing has only 1,548 weight-five logicals but 18 more weight-four logicals than the minimum. We minimized the weight-four count first, then the weight-five count among designs attaining that minimum. With perfect syndrome readout the selected design corrects 49 more double errors than the first.

The [MILP certificate](evidence/submission-cert.json) and [independent SAT result](evidence/sat.json) both give exact distance four on each side. The zero-based X witness acts on 3, 10, 19, 25 and the Z witness on 4, 7, 13, 22.

## From paired columns to two layers

Each column label is a six-bit integer, with row zero in the least significant bit. Each side has 515 four-sets whose labels sum to zero over the binary field. Every shared four-set contributes one additional YYYY logical. To avoid them, we partitioned the 26 positions into blocks of sizes 10, 10 and 6, fixing the supports of both weight-ten words. Affine symmetries reduced the first block to 20 representatives. Eight had no repeated pair of input and output differences. Of the $10!$ permutations of the second block, 996,480 passed this same test. Looking up the 720 permutations of the third block by their contributions to the commutation equations gave 63,488 commuting matches. Six had no shared four-set. [Section 7 of the proof](proof.md) describes the search restriction. The six orders may include equivalent codes.

| Design | $L_4$ | $L_5$ | Correctable doubles | Extra tree hops | Bridges / edges | Local score | Failure at $p=0.01$ |
|---|---:|---:|---:|---:|---:|---:|---:|
| [Initial pairing](data/initial.json) | 1,048 | 1,548 | 2,288 | 0 | 3 / 161 | 0.106362718 | 0.76989129% |
| [Connected](data/connected.json) | 1,030 | 1,640 | 2,337 | 0 | 10 / 162 | 0.106362718 | 0.72724779% |
| [Compact](data/compact.json) | 1,030 | 1,640 | 2,337 | 5 | Some checks disconnected | 0.111890237 | 0.72725072% |
| [Before swaps](data/robust.json) | 1,030 | 1,640 | 2,337 | 0 | 0 / 181 | 0.106362718 | 0.72724779% |
| **[Selected](data/selected.json)** | **1,030** | **1,640** | **2,337** | **0** | **0 / 236** | **0.106362718** | **0.72724779%** |

For the six orders we ran 72 single-layer and 192 bilayer placements and tried continuous optimization from all 264 starts. No single-layer trial met the radius cap of four. The compact bilayer reached radius 2.962243 at a cost of five extra hops across the check spanning trees. We prioritized nearest-neighbor connectivity in every check and then fewer bridges. For this calculation, each occupied site within a check contributes one vertex even if two qubits share it. We count edges separately per check. A bridge is an edge whose deletion disconnects that check's graph.

After reselecting bases, 164 bilayer placements had connected checks at lattice diameter at most three. We applied repeated transposition searches to the top six. On seed 261017, nine swaps increased the total edge count from 181 to 236. Each of the twelve graphs remains connected after deletion of any single edge. This property concerns geometry alone. Circuit fault tolerance and geometric optimality remain open.

### Coordinate precision

Map lattice site $(i,j)$ to $[i(784910,619610)+j(-144143,989557)]/10^6$. The 26 qubits occupy 14 planar sites, with coincident qubits on separate layers. The submitted coordinates have minimum nonzero spacing 1.000000129809 and maximum check diameter 3.000000391047. The bilayer score is $g=4kd^2/(4nr^4)$. **Keep six decimal places.** Rounding to five reduces the minimum spacing to about 0.9999942, below the allowed threshold.

## Decoding

The [five recovery tables](data/recovery.json) assume perfect syndrome readout. For a Pauli error $X^u Z^v$, index the table by $H_Xv+64H_Zu$, reading both parts as six-bit integers with row zero in the low bit. Each entry gives the X and Z masks. Choose a minimum-weight representative, breaking ties by lexicographic support order and then letter order X, Y, Z.

Multiplying the 4,096 recovery operators by all 4,096 stabilizers enumerates every successfully corrected error once. If $a_j$ is the number of successes at weight $j$, the failure probability under independent depolarizing noise is

$$P_{\rm fail}=1-\sum_{j=0}^{26}a_j(p/3)^j(1-p)^{26-j}.$$

The table gives rounded values of this exact sum for the fixed decoder. The noise model excludes gate and measurement faults.

## Reproduction

From this directory use Python 3.10 or newer with assertions enabled. The first two checks use only the standard library.

```sh
python -B scripts/check.py
python -B scripts/decoder.py
python -B scripts/search/replay.py
python -B figures/plot.py
```

The [replay](scripts/search/replay.py) repeats the block enumeration and rebuilds all five designs from their seeds, including the continuous fit and the nine selected swaps. It skips the other placement starts. Solver versions may affect the final digits of the fit. Tested with Python 3.13.18, NumPy 2.4.6, Numba 0.68.1 and SciPy 1.17.1. Plotting also needs Matplotlib. GPT-6 in Codex assisted with research, code and writing.
