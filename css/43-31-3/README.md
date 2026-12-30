# [[43,31,3]] bilayer CSS code

[中文](README.zh-CN.md) · [Collection](../../README.md) · [Proof and enumeration](proof.md) · [Checks and coordinates](evidence/submission.json) · [Submission note](evidence/submission-note.md)

Feng-Yuan Kuang · Huazhong University of Science and Technology · [@fykuang02](https://github.com/fykuang02) · Solver

**Competition record**  The [submitted file](https://github.com/unitaryfoundation/qldpc-challenge/blob/902aff192f697f84b484d393a2f27f9e78f86bdb/codes/43-31-3.json) matches this archive. PR [#19424](https://github.com/unitaryfoundation/qldpc-challenge/pull/19424) was merged. The [merged file](https://github.com/unitaryfoundation/qldpc-challenge/blob/dfadfd39165e9ebfd28638293d0f5c9c8b8d9fa9/codes/43-31-3.json) matches the submission. The [official listing](https://qecchallenge.com/codes/43-31-3.html) shows **g = 0.0384** and r = 3.6056. The official index classifies distance three as `exact`. The local bilayer geometric score is **0.038391291**.

**[CI passed](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52772372492).** The [official receipt](evidence/official-receipt.json) records 4,524,000 fast RIS trials and 50,000 orbit-fold trials with no refutation. The verifier classified the entry as advancing the bilayer CSS frontier. The analytic distance proof is independent of trial count. Literature priority remains unverified.

This design encodes 31 logical qubits in 43 physical qubits. Adding a qubit to the parameter point of the [42-qubit design](../42-30-3/README.md) requires a 22nd site. Assigning columns to the twelve outer sites before filling the interior retains the ideal triangular lattice diameter $\sqrt{13}$.

- Binary CSS codes with $n\le43, k\ge31, d\ge3$ need a maximum check weight of at least **18**. At that cap there must be at least **406** weight-three logical errors. The selected code attains both bounds. The [proof](proof.md) includes degenerate codes.
- For these check matrices on a unit triangular lattice with 21 double sites and one single site, the minimum maximum check diameter is $\sqrt{13}$. The ten-decimal placement adds a small spacing margin for rounding. Optimality in the continuous plane is open.

![Bilayer layout and both check matrices](figures/layout.png)

## Choosing the layout

$L_3$ and $L_4$ count physical logical errors up to phase, excluding stabilizers. $B_2$ counts correctable doubles among 8,127 two-qubit Pauli errors under minimum-weight recovery. The bilayer score is $g=kd^2/(nr^4)$ for maximum projected check diameter $r$. Edge counts sum the nearest-neighbor edges across all checks after merging coincident sites in each check. Failure probabilities assume independent depolarization at 1% physical error probability and ideal operations and readout.

| Version | $L_3$ | $L_4$ | $B_2$ | Diameter $r$ | Local $g$ | Edges | Failure |
|---|---:|---:|---:|---:|---:|---:|---:|
| [Initial](data/initial.json) | 414 | 4,768 | 3,204 | 4.58261877 | 0.014712309 | 252 | 4.53677863% |
| [Connected at diameter four](data/connected.json) | 406 | 4,759 | 3,275 | 4.00003760 | 0.025344251 | 396 | 4.48470785% |
| [Double-error priority](data/recovery.json) | 406 | 4,722 | 3,296 | 4.58261877 | 0.014712309 | 370 | 4.46930663% |
| [Weight-four priority](data/dense.json) | 406 | 4,705 | 3,276 | 4.58261877 | 0.014712309 | 375 | 4.48397445% |
| [First compact layout](data/before.json) | 406 | 4,749 | 3,266 | 3.60558517 | 0.038391291 | 309 | 4.49130837% |
| [Six decimal places](data/precision.json) | 406 | 4,749 | 3,266 | 3.60555175 | 0.038392714 | 310 | 4.49130837% |
| [Selected](data/selected.json) | **406** | 4,749 | **3,266** | 3.60558517 | **0.038391291** | 310 | 4.49130837% |

After meeting both counting bounds and ensuring connectivity, I minimized diameter. At the same ideal diameter I prioritized double-error recovery and then edge count. The recovery alternative corrects 30 additional doubles at a larger measured diameter. The six-place version scores slightly higher but violates unit spacing at five places. The selected version preserves unit spacing at three through ten decimal places. Keep ten to reproduce the routing graphs.

## Assigning the perimeter first

Each check matrix has 20 pairs of columns and three fixed columns under the exchange of the two three-bit halves. The [first search](scripts/search/pair.py) compared free permutations, permutations preserving the group of labels of weights one and two, and permutations preserving the singletons. Twelve seeds with 40,000 permutations each yielded 2,060,288 commuting matches including repetitions and symmetries. Of those, 77,720 attained 406 weight-three logical errors. The first screen of 1,024 distinct Z lists found no placement at the target diameter.

Two sites farther apart than $\sqrt{13}$ cannot share a check. The 22 lattice sites closest to $(1/2,0)$ include twelve subject to these constraints. The [second search](scripts/search/sym.py) paired the outer sites by inversion about the center. Each draw selected independent X and Z assignments for the perimeter, then matched the eight remaining pairs of labels and the three fixed labels. At 1,800,000 draws per seed across 42 seeds, I found 76,020 commuting matches. Of those, 1,204 attained 406 weight-three logical errors. The selected match corrected the most doubles among these 1,204.

[Backtracking](scripts/search/blocks.py) gave four outer assignments for the selected matrices. I ran 18,000 swap attempts per start. In groups of 24 starts, ordinary initialization succeeded zero times and preassigned starts with penalties of 250 and 15,000 succeeded every time. In two further batches of 64 starts per group the counts were 1, 64, 64 and 3, 64, 64. I refined up to eight successful starts per group and ran 64 final walks from the eight strongest refined layouts. The selected path used seeds 444041 → 444300 → 439020. The edge count rose from 309 to 310. All twelve projected checks remain connected after deleting any single edge.

## Checks and reproduction

The [weight spectra](data/spectra.json) follow from the stabilizer weight distributions. The [seven recovery tables](data/decoder-tables.json) use syndrome index $H_Xv+64H_Zu$ for $X^uZ^v$, with row zero as the low bit on each side. Ties use support order followed by letter order X, Y, Z. Each syndrome leader times the 4,096 stabilizers gives all successful errors in that syndrome. For successful counts $a_j$ by weight, the failure probability is

$$P_{\rm fail}=1-\sum_{j=0}^{43}a_j(p/3)^j(1-p)^{43-j}.$$

Run the following from this directory with assertions enabled. The first two checks use only the standard library. The replay script rebuilds the seven archived examples. With `--full` it repeats all 54 matching streams and the three layout comparisons for the selected matrices, omitting other exploratory layouts. Tested with Python 3.13.18, NumPy 2.4.6 and Numba 0.68.1. The plot also needs Matplotlib.

```sh
python -B scripts/check.py
python -B scripts/decoder.py
python -B scripts/search/replay.py
python -B scripts/search/replay.py --full
python -B figures/plot.py
```

The challenge surrogate ran 2.1 million trials per side. Both the [HiGHS certificate](evidence/submission-cert.json) and the [separate SAT result](evidence/sat.json) confirm distance three on each side. GPT-6 in Codex assisted with research, programming and writing.
