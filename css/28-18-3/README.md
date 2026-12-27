# A single-layer [[28,18,3]] CSS code

[中文说明](README.zh-CN.md) · [Candidate](data/candidate.json) · [Local solver results](evidence/local-solvers.json)

**Research candidate.** This construction encodes 18 logical qubits in 28 physical qubits. It has five X checks and five Z checks, all of weight 13 or 14. The results below come from local runs of the [QEC Challenge verifier](https://github.com/unitaryfoundation/qldpc-challenge/tree/164bfdc34b52369a069cc61ae16f5d6aa8376ba4).

| Quantity | Value |
|---|---:|
| Exact distances from both local solvers | $d_X=d_Z=3$ |
| Largest check diameter | 3.989639576279 |
| Minimum site spacing | 1.000001999999 |
| Geometric efficiency $4kd^2/(nr^4)$ | 0.091344482817 |

## Construction

Read each integer as a column of five binary digits, least significant bit first. For X, list the integers from 1 through 31 of Hamming weight at most three in ascending order, then append 30, 29 and 27. For Z, swap the four pairs of **labels** (11, 27), (13, 21), (20, 28) and (26, 29). The [column file](data/labels.json) records both lists. Physical qubit indices start at zero.

Write $Q(v)=vv^T$ over the binary field. The full set of 31 nonzero columns has zero Gram matrix, since a given bit occurs 16 times and each pair occurs eight times. The omitted columns are 15, 23 and 31. A swap of labels $a,b$ adds $Q(a\oplus b)$ to the cross product $H_XH_Z^T$. For these four swaps,

$$Q(16)+Q(24)+Q(8)+Q(7)=Q(15)+Q(23)+Q(31).$$

Thus the checks commute. Both matrices contain all five unit columns, giving rank five each. Their distinct nonzero columns exclude undetected errors of weight one or two. The candidate records weight-three logical supports on qubits (0, 21, 22) for X and (3, 7, 11) for Z.

## Reproduce the results

The [input layout](data/labels.csv) and [final layout](data/coordinates.csv) each have one coordinate pair per qubit in column order. SLSQP minimized the largest squared check diameter with unit minimum spacing. We then scaled to a minimum spacing of 1.000002 and rounded to twelve decimal places. Even after rounding coordinates to six decimal places the minimum spacing is 1.00000138 and the diameter is 3.98963993. Global packing optimality remains open.

Run the first command here with Python 3.10 or later to reconstruct the check matrices and compare the data. The second replays the final layout refinement and both solver checks. Use the Python environment of the pinned challenge checkout with its research dependencies and replace the example path with that checkout.

```sh
python scripts/reproduce.py
python scripts/reproduce.py --layout --challenge /path/to/qldpc-challenge
```

The original witness search used 20,000 trials per side and seeds 281803 and 281804. The candidate stores the witnessed upper bounds. Independent local HiGHS MILP and CryptoMiniSat runs excluded lighter logicals on both sides. The reproduction script checks the stored witnesses and repeats these exact tests.
