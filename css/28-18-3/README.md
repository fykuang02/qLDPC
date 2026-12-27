# A single-layer [[28,18,3]] CSS code

[中文说明](README.zh-CN.md) · [Collection](../../README.md) · [Submission](evidence/submission.json) · [Certificate](evidence/submission-cert.json) · [Research note](evidence/submission-note.md) · [Replay](layout/README.md)

**PR [#18373](https://github.com/unitaryfoundation/qldpc-challenge/pull/18373) merged on 27 December 2026 at 06:53:58 UTC.** The [QEC Challenge entry](https://qecchallenge.com/codes/28-18-3.html) credits [@fykuang02](https://github.com/fykuang02) and displays **g = 0.0913** and a maximum check diameter of **3.9896**. The [board index](https://qecchallenge.com/codes/_index.json) lists **d = 3** as `exact`. Recomputing the score from the submitted coordinates gives **g = 0.091345104**.

The code encodes 18 logical qubits in 28 physical qubits. Both placements use the same ordered matrices and distance witnesses. The [submitted file](https://github.com/unitaryfoundation/qldpc-challenge/blob/2aa4e19c22d4d31730c889a7488aa0229d9882b7/codes/28-18-3.json) and [archived copy](evidence/submission.json) agree byte-for-byte. The merged revision contains the [code](https://github.com/unitaryfoundation/qldpc-challenge/blob/3fb20bd306568d50f7a7071682b6f01457868469/codes/28-18-3.json), [solver certificate](https://github.com/unitaryfoundation/qldpc-challenge/blob/3fb20bd306568d50f7a7071682b6f01457868469/certs/28-18-3.json) and [research note](https://github.com/unitaryfoundation/qldpc-challenge/blob/3fb20bd306568d50f7a7071682b6f01457868469/notes/28-18-3.md).

**[Official verification passed](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52070279155).** The [receipt](evidence/official-receipt.json) records 4,254,000 fast RIS trials with no logical error of weight below three. The verifier found no fingerprint or WL match and marked the code as advancing the single-layer 2D frontier for check weights of nine or more.

| Local calculation | [Initial layout](data/candidate.json) | [Submitted layout](evidence/submission.json) |
|---|---:|---:|
| Exact distance on both sides | 3 | 3 |
| Maximum check diameter | 3.989639576279 | 3.989632793910 |
| Minimum site spacing | 1.000002000 | 1.000000300 |
| Geometric efficiency | 0.091344482817 | 0.091345103961 |
| Nearest-neighbor pairs | 34 | 46 |
| Total spanning-tree routing estimate | 19 | **0** |
| Maximum per check | 4 | **0** |

![The two placements and the nearest-neighbor connectivity of check X4](figures/layout-comparison.png)

Six sites moved to intersections of equal-radius circles. Reassigning the physical qubits made every check support connected at nearest-neighbor spacing. The spanning-tree estimate is a lower bound. Circuit cost still needs a separate evaluation. The geometric score rose by about 0.00068% from a smaller spacing allowance. Global packing optimality remains open.

**Keep the submitted precision.** Rounding to each of six through twelve decimal places satisfies the geometric constraints. The routing estimate stays at zero with nine through twelve places and rises to 121 at six. See the [precision study](layout/README.md). With Matplotlib installed, run `python -B figures/plot.py` to [redraw the comparison](figures/plot.py).

The submission records 1,000,000 witness trials per side, with seeds 281803 and 281804. HiGHS and [CryptoMiniSat](evidence/sat.json) independently excluded lighter logicals. Each side has weights 13, 13, 13, 14, 14. The [note](evidence/submission-note.md) proves that maximum check weight 14 is necessary for any binary CSS code with at most 28 physical qubits, at least 18 logical qubits and distance at least three, allowing degeneracy.

## Construction

Read each integer as a column of five binary digits, least significant bit first. For X, list the integers from 1 through 31 of Hamming weight at most three in ascending order, then append 30, 29 and 27. For Z, swap the four pairs of **labels** (11, 27), (13, 21), (20, 28) and (26, 29). The [column file](data/labels.json) records both lists. Physical qubit indices start at zero.

Write $Q(v)=vv^T$ over the binary field. The full set of 31 nonzero columns has zero Gram matrix, since a given bit occurs 16 times and each pair occurs eight times. The omitted columns are 15, 23 and 31. A swap of labels $a,b$ adds $Q(a\oplus b)$ to the cross product $H_XH_Z^T$. For these four swaps,

$$Q(16)+Q(24)+Q(8)+Q(7)=Q(15)+Q(23)+Q(31).$$

Thus the checks commute. Both matrices contain all five unit columns, giving rank five each. Their distinct nonzero columns exclude undetected errors of weight one or two. The candidate records weight-three logical supports on qubits (0, 21, 22) for X and (3, 7, 11) for Z.

## Replay the original layout and verify the submission

The [input layout](data/labels.csv) and [original refined layout](data/coordinates.csv) each have one coordinate pair per qubit in column order. SLSQP minimized the largest squared check diameter with unit minimum spacing. We then scaled to a minimum spacing of 1.000002 and rounded to twelve decimal places. Even after rounding coordinates to six decimal places the minimum spacing is 1.00000138 and the diameter is 3.98963993. Global packing optimality remains open.

Run the first command here with Python 3.10 or later to reconstruct the check matrices and compare the data. The second checks the submitted layout. The third repeats the initial SLSQP refinement, then reruns both solvers on the submitted file. Use the Python environment of the [challenge checkout](https://github.com/unitaryfoundation/qldpc-challenge/tree/0ca43ef02667d2c2b3642d8f4990c5445e5c8a29) with its research dependencies and replace the example path with that checkout.

```sh
python scripts/reproduce.py
python -B layout/replay.py
python scripts/reproduce.py --layout --challenge /path/to/qldpc-challenge
```

The original witness search used 20,000 trials per side and seeds 281803 and 281804. The candidate stores the witnessed upper bounds. Independent local HiGHS MILP and CryptoMiniSat runs excluded lighter logicals on both sides. The reproduction script checks the stored witnesses and repeats these exact tests.
