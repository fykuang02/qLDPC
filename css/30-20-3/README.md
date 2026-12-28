# Bilayer [[30,20,3]] CSS code

[中文](README.zh-CN.md) · [Collection](../../README.md) · [Submission](evidence/submission.json) · [Certificate](evidence/submission-cert.json) · [Research note and proof](evidence/submission-note.md)

Thirty physical qubits occupy 15 planar sites, with one qubit in each layer per site. Ten independent checks encode 20 logical qubits at exact distance three. This gains one logical qubit over the [29-qubit design](../29-19-3/README.md) at unchanged site count and maximum check weight.

**Competition record**  PR [#18412](https://github.com/unitaryfoundation/qldpc-challenge/pull/18412) merged on 28 December 2026. The [official listing](https://qecchallenge.com/codes/30-20-3.html) shows **g = 0.0838** and r = 2.9093. The [merged file](https://github.com/unitaryfoundation/qldpc-challenge/blob/bb96fdec3b43cd9a1505ace32b8a2b3ded1d45fa/codes/30-20-3.json) and the [submitted file](https://github.com/unitaryfoundation/qldpc-challenge/blob/6925b91c60978f4e1bc21d4aefb26fbb462921e1/codes/30-20-3.json) match this archive. The local geometric score is **0.083750236** in the bilayer cell.

**[CI passed](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52128003954).** The [receipt](evidence/official-receipt.json) records 4,290,000 fast RIS trials with no refutation. The verifier found no fingerprint or WL match and classified this code as advancing the bilayer frontier for check weights of nine or more.

![Bilayer sites and check matrices with the first X and Z checks highlighted](figures/layout.png)

## Three designs

All geometric scores below are computed from the archived coordinates. The logical counts are physical Pauli operators up to phase, excluding stabilizers. Every check in all three constructions weighs 15.

| Measure | [Initial](data/initial.json) | [Selected](data/selected.json) | [Connected alternative](data/connected.json) |
|---|---:|---:|---:|
| Maximum check diameter | 2.909318730 | 2.909318730 | 3.000006000 |
| Local geometric score | 0.083750236 | **0.083750236** | 0.074073481 |
| Weight-three logical Paulis | 392 | **280** | **280** |
| Weight-four logical Paulis | 2,695 | 2,615 | **2,599** |
| Correctable double errors | 933 | 933 | 933 |
| Routing estimate, total | 6 | 4 | **0** |

Reassigning column labels and changing the within-site switches at fixed planar positions reduced the weight-three count by 28.57% and the weight-four count by 2.97%. In the connected alternative, every check support is connected by nearest-neighbor edges. It has 16 fewer weight-four logical Paulis. Among solutions attaining the weight-three bound, we prioritized geometric score. The selected layout scores 13.06% higher than the connected version. The routing estimate sums spanning-tree lower bounds. Actual extraction cost requires a circuit study. We have no proof of global optimality for the geometry or the weight-four count.

## Two tight lower bounds

The bounds apply to binary CSS codes with at most 30 physical qubits, at least 20 logical qubits and distance at least three, allowing degeneracy.

- **Maximum check weight is at least 15.** Take independent subsets of the checks, of ranks $r,s$. If the first side has $m$ distinct nonzero columns, zeros and duplicates give $n-m$ independent kernel vectors of weight at most two. All must lie in the other stabilizer row space. Hence $2^r-1\ge m\ge n-s=k+r$. Both ranks must be at least five and therefore equal five. Each side has at least 25 distinct nonzero columns, so every nonzero row combination weighs at least ten. A zero or repeated column would force a stabilizer of weight at most two on the opposite side. Each side must therefore omit just one of the 31 nonzero five-bit labels. Every row weighs at least 15.
- **There are at least 280 weight-three logical Paulis.** The complete set has 155 unordered zero-sum triples. Removing any one column leaves 140 per side. This forces 140 XXX and 140 ZZZ logical Paulis. Each shared triple contributes a YYY. The selected and connected constructions both make the two triple sets disjoint.

Assume perfect syndrome readout and correction of all single errors. Of 1,024 syndromes, 91 are occupied by the identity and single errors. Since every nonidentity stabilizer weighs at least 15, distinct double errors cannot differ by a stabilizer. At most **933** double errors can be corrected. All three designs cover every remaining syndrome and correct 933 of the 3,915 double errors.

## Selected construction

The X columns are the integers 1 through 30 in order, with row zero the low bit. Obtain Z by swapping the following label pairs across the two layers of their respective sites. A physical qubit index equals its X label minus one.

    (1,5) (2,10) (3,7) (4,6) (8,24) (9,23)
    (12,14) (15,30) (16,17) (18,26) (19,29) (22,25)

Each exchange adds the outer product of the two labels' XOR with itself to the binary cross product. The 12 contributions exactly cancel the effect of omitting label 31, so the checks commute. Both matrices contain every unit column. The zero-based X witness is (1,2,12) and the Z witness is (8,20,27). Seeds 302003 and 302004 were used for 1,000,000 trials each. The submission JSON records upper bounds from witnesses. [HiGHS](evidence/submission-cert.json) and [CryptoMiniSat](evidence/sat.json) independently excluded smaller weights.

## Reproduction

Run these commands in this directory. The first uses only the standard library to recompute distance, geometry, logical counts, double-error coverage and routing for the three designs, and checks the archived submission against its certificate. The next two rebuild starting layouts and replay selection. The last uses Matplotlib to redraw the figure.

```sh
python -B scripts/check.py
python -B scripts/geometry.py
python -B scripts/replay.py
python -B figures/plot.py
```

Tested with Python 3.13.18, NumPy 2.4.6, SciPy 1.17.1 and Numba 0.68.1. Both sets of starting coordinates were reproduced exactly, and the fixed-site replay matched every selected label and coordinate in both runs. Use a single thread for BLAS and OpenMP. Geometry seeds 302 and 303 reproduce the [initial layout](data/initial.json) and the [starting point for the connected layout](data/connected-start.json). The fixed-site searches reached the selected design at proposal 52789 with seed 0 and the connected one at proposal 11236 with seed 1, counting from zero. The minimum separation between distinct sites in the selected layout is 1.000002000009, or 1.000001446621 after rounding coordinates to six decimals. Keep all twelve decimals to reproduce the nearest-neighbor graph.
