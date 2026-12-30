# [[33,21,3]] bilayer CSS code

[中文](README.zh-CN.md) · [Collection](../../README.md) · [Proof and finite enumeration](proof.md) · [Matrices and coordinates](evidence/submission.json) · [Search note](evidence/submission-note.md)

Feng-Yuan Kuang · Huazhong University of Science and Technology · [@fykuang02](https://github.com/fykuang02) · Solver

**Competition record**  The [submitted file](https://github.com/unitaryfoundation/qldpc-challenge/blob/63fd527a102615f4ed2e60df1ea7c25b977f33a6/codes/33-21-3.json) matches this archive. PR [#19320](https://github.com/unitaryfoundation/qldpc-challenge/pull/19320) was merged. The [merged file](https://github.com/unitaryfoundation/qldpc-challenge/blob/33c22540c655d6d7d7123c7b53e92605ea207d5e/codes/33-21-3.json) matches the submission. The [official listing](https://qecchallenge.com/codes/33-21-3.html) shows **g = 0.0339** and r = 3.6056. The official index classifies distance three as `exact`. The local bilayer geometric score is **0.033888578**.

**[CI passed](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52677795620).** The [official receipt](evidence/official-receipt.json) records 4,344,000 fast RIS trials and 50,000 orbit-fold trials with no refutation. The verifier classified the entry as advancing the bilayer CSS frontier. The receipt flags sampling depth. The analytic distance proof is independent of trial count. Literature priority remains unverified.

This design encodes 21 logical qubits in 33 physical qubits at distance three. Compared with the [31-qubit CSS entry](https://github.com/unitaryfoundation/qldpc-challenge/blob/857a975c96c1084ee5056de52bff90b26d04ea58/codes/31-21-3.json), two more physical qubits reduce the maximum check weight from sixteen to twelve. Each of the twelve checks has weight twelve. Its projected nearest-neighbor graph stays connected after any single edge deletion.

![The 33 physical qubits at 17 sites, the check matrices and their diameters](figures/layout.png)

## Where the bounds are sharp

The [proof](proof.md) covers binary CSS codes with at most 33 physical qubits, at least 21 logical qubits and distance at least three, including degenerate codes. The maximum check weight is at least **12**. Under this cap, each side requires six independent rows, the total weight is at least **144** and there are at least **196** weight-three logical errors. The selected design attains all three bounds. We count physical Pauli operators up to phase and distinguish physical representatives of the same logical action.

For the selected checks on exactly 17 sites of a unit triangular lattice with capacity two, the maximum check diameter is at least $\sqrt{13}$. The ideal lattice placement attains this bound. We slightly expanded the decimal coordinates to preserve spacing under rounding. The lattice result leaves general continuous layouts open.

## Seven designs

$L_j$ counts weight-$j$ logicals. $B_2$ counts double errors corrected by minimum-weight recovery under ideal syndrome readout, out of 4,752. We count nearest-neighbor edges separately for each check after merging coincident sites in its planar projection. The disconnected column counts disconnected checks. We count bridges only in connected checks. All scores below are local calculations. The failure column assumes independent depolarizing noise at 1% per qubit.

| Design | $L_3$ | $L_4$ | $B_2$ | Edges | Disconnected | Bridges | Score | Failure |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| [Initial](data/initial.json) | 200 | 1623 | 2275 | 116 | 8 | 15 | 0.022371756 | 2.44678056% |
| [First layout improvement](data/connected.json) | 200 | 1623 | 2275 | 207 | 0 | 0 | 0.033888578 | 2.44678056% |
| [First stream](data/recovery.json) | 196 | 1599 | 2352 | 201 | 0 | 0 | 0.033888578 | 2.38433889% |
| [Most edges](data/dense.json) | 196 | 1587 | 2340 | 219 | 0 | 0 | 0.033888578 | 2.39407006% |
| [Before refinement](data/before.json) | 196 | 1563 | 2367 | 212 | 0 | 1 | 0.033888578 | 2.37217766% |
| [Precision](data/precision.json) | 196 | 1563 | 2367 | 213 | 0 | 0 | 0.033889170 | 2.37217766% |
| [**Selected**](data/selected.json) | 196 | 1563 | 2367 | 213 | 0 | 0 | 0.033888578 | 2.37217766% |

From the initial to the selected design, the largest check diameter fell from 4.000018000 to **3.605567501** and extra routing hops fell from ten to zero. The 219-edge alternative has six more edges but corrects 27 fewer doubles. The last refinement increased the edge count from 212 to 213 and eliminated the remaining bridge with the same checks and diameter. These graph properties make no circuit-level prediction.

The precision design scores slightly higher but rounding to five decimals drops its spacing to 0.999994. The selected design has spacing **1.000004500** and satisfies the unit-spacing rule at every precision from three through ten decimals. **Keep ten decimal places for the graph and routing checks.** Rounding can break ties among nearest neighbors while still preserving spacing. The bilayer score is $g=kd^2/(nr^4)$ with $r$ the maximum check diameter.

## Construction and reproduction

Each side uses every weight-one and weight-two six-bit label plus twelve weight-three labels. Rotating the first and last three bits simultaneously partitions the 33 labels into eleven orbits. Choose a permutation matching the orbits, then split the eleven cyclic shifts into groups of five and six. Matching the cross parities tests all shifts using $3^5+3^6$ partial assignments per permutation.

Each of four random streams with seeds 332103 through 332106 supplied 6,000 permutations. Of 901,533 commuting matches, 296,436 achieved $L_3=196$, counting repeats and symmetry-related matches. The selected pairing comes from seed 332106, zero-based permutation index 3415 and ternary shift word 51678. Among the minimum-triple matches, it jointly minimized the observed $L_4$ and maximized $B_2$. The latter two results are sample optima. We computed the [full weight distributions](data/spectra.json) by transforming the stabilizer weight enumerators and independently checked the low weights by syndrome collisions.

The first comparison used 540 two-layer placements. We tried another 156 for the winning matching. Each of the three triangular patches drops two corners from the nineteen sites of a radius-two hexagon. Refinement let swaps and three-cycles move the vacant slot. Neither the 36 preliminary single-layer trials nor the 24 further trials of the winning pairing fit all checks within diameter four. The layout search was heuristic.

The [seven recovery tables](data/decoder-tables.json) use index $H_Xv+64H_Zu$ for the X and Z masks correcting an error $X^u Z^v$, with row zero in the low bit on each side. Choose a minimum-weight representative, breaking ties by lexicographic support order and then X, Y, Z. Multiplying each recovery by all 4,096 stabilizers gives the successes $a_j$ at weight $j$. For ideal operations and readout the failure probability is

$$P_{\rm fail}=1-\sum_{j=0}^{33}a_j(p/3)^j(1-p)^{33-j}.$$

Run the following commands in this folder with assertions enabled. The first two require only the standard library. The [replay](scripts/search/replay.py) reconstructs all seven archived designs from their seeds and regenerates the selected basis. The optional `--full` run repeats all four matching streams, skipping the other exploratory placements. Tested with Python 3.13.18, NumPy 2.4.6 and Numba 0.68.1. Plotting requires Matplotlib.

```sh
python -B scripts/check.py
python -B scripts/decoder.py
python -B scripts/search/replay.py
python -B scripts/search/replay.py --full
python -B figures/plot.py
```

One million trials on each side found weight-three witnesses. The [HiGHS certificate](evidence/submission-cert.json) and [independent SAT record](evidence/sat.json) exclude lighter logicals. GPT-6 in Codex assisted with research, programming and writing.
