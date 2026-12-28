# Single-layer [[22,12,3]] CSS code

[中文](README.zh-CN.md) · [Collection](../../README.md) · [Analytic proof](proof.md) · [Submission](evidence/submission.json) · [Certificate](evidence/submission-cert.json) · [Search note](evidence/submission-note.md)

This design encodes 12 logical qubits on 22 planar sites at exact distance three. All ten checks connect through nearest-neighbor edges. We prove **three tight bounds in order** for binary CSS codes of these dimensions and distance at least three, allowing degeneracy.

1. The maximum check weight is at least **10**.
2. At that cap, there are at least **100** weight-three logical Paulis.
3. When both bounds are tight, there are at least **685** weight-four logical Paulis.

Both connected designs below attain all three. Logical counts refer to physical operators up to phase and exclude stabilizers. The [proof](proof.md) derives the last bound from a nonnegative polynomial in the stabilizer weight. The script also verifies it from the matrices.

**Competition record**  PR [#18430](https://github.com/unitaryfoundation/qldpc-challenge/pull/18430) merged on 28 December 2026. The [official listing](https://qecchallenge.com/codes/22-12-3-b.html) shows **g = 0.116** and r = 3.6056. The [merged file](https://github.com/unitaryfoundation/qldpc-challenge/blob/70e2d136e43eb07171f8062b13bd2cfaa4cc6d70/codes/22-12-3-b.json) and the [submitted file](https://github.com/unitaryfoundation/qldpc-challenge/blob/44811c28b18f8b1bc97e70aa245403294561fb38/codes/22-12-3-b.json) match this archive. The local single-layer geometric score is **0.116191440**.

**[CI passed](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52149490159).** The [receipt](evidence/official-receipt.json) records 4,146,000 fast RIS trials with no refutation. The verifier found no exact duplicate, flagged the shared WL signature discussed below and classified this code as advancing the single-layer frontier for check weights of nine or more.

![Placement and check matrices for 22 qubits with checks X0 and Z4 highlighted](figures/layout.png)

## Choosing the design

| Metric | [Starting design](data/initial.json) | [Selected](data/selected.json) | [Fewer bridges](data/alternative.json) |
|---|---:|---:|---:|
| Weight-three logical Paulis | 100 | 100 | 100 |
| Weight-four logical Paulis | 689 | **685** | **685** |
| Correctable doubles out of 2,079 | 858 | **889** | 887 |
| Syndromes reached through weight two | 925 | 956 | 954 |
| Maximum check diameter | 3.605551746 | 3.605551746 | 3.605551746 |
| Routing cost, total / worst row | 3 / 2 | 0 / 0 | 0 / 0 |
| Bridges summed over check graphs | — | 27 | **20** |
| Checks surviving any one edge loss | — | 1 | **2** |

We reconstructed [130 connected placements](data/connected-sample.json) from [37 seed assignments](data/seed-labels.json). These represent 107 ordered matrix pairs before any equivalence testing. Five placements reached 889 correctable doubles. Among ties we preferred fewer weight-four logicals, fewer bridges, then more checks without bridges. A bridge is an edge whose deletion disconnects the nearest-neighbor graph of that check. Each check is counted separately. The alternative trades two correctable doubles for seven fewer bridges. The starting design already had two disconnected checks, so the table compares edge loss only for connected designs.

For the decoding comparison we assume perfect syndrome measurement. We preserve the identity and all 66 single errors and choose one double for each additional occupied syndrome. Distinct doubles cannot differ by a stabilizer. The two connected designs have the same stabilizer weight enumerator but different syndrome coverage. The geometry and double-error counts are empirical results.

## Exact comparison for the archived decoders

Under independent depolarizing noise with perfect syndrome measurements, the selected version has a higher success probability than the initial version for every $0<p<3/4$. Against the connected alternative there is **one crossover** in that interval. The selected version wins below it, and the alternative above it. The crossing lies strictly between **0.6535008482 and 0.6535008483**. These statements concern the following fixed decoders.

The [recovery tables](data/recovery.json) are indexed by syndrome, with X-check results in the low five bits. Each pair contains X and Z masks with qubit zero in the lowest bit. The decoder chooses the first representative in increasing weight, then lexicographic support order, then letter order X, Y, Z. All 1,024 syndromes occur by weight three. The [decoder script](scripts/decoder.py) multiplies each representative by all 1,024 stabilizers to count every successfully corrected error exactly once.

Let $A_j$ denote these counts at weight $j$. Each qubit independently receives X, Y or Z with probability $p/3$ each. The success probability is

$$\sum_{j=0}^{22}A_j (p/3)^j (1-p)^{22-j}.$$

For the differences between the selected and comparison counts, put $D(x)=\sum_j\Delta A_j x^j$. On $0<p<3/4$, the sign of the difference in success probability is the sign of $F(y)=(1+y)^{22}D(y/(1+y))$ at $y=p/(3-4p)$. Against the initial version all coefficients are nonnegative with a positive quadratic term. Against the alternative the coefficients are positive in degrees 2 through 15, negative in degrees 16 through 19 and zero elsewhere. Thus $F(y)/y^{16}$ decreases strictly from positive to negative values. Integer evaluations at the stated endpoints certify the bracket. A different tie rule or noise model may change the comparison.

## Distinguishing the earlier entry

The [earlier CSS entry](https://github.com/unitaryfoundation/qldpc-challenge/blob/9a89fa19101f89b813f153e024405e6ad23de6e9/codes/22-12-3.json) has maximum weight ten without a layout. Its two sides have 52 zero-XOR triples each and share four, giving 108 weight-three logical Paulis. The new design has 50 on each side and no shared triple.

The candidate and this entry share a Weisfeiler–Leman signature. The [permutation audit](evidence/permutation-audit.json) distinguishes their X/Z row-space intersections, of dimensions one and zero respectively. Direct enumeration gives 24 weight-ten stabilizers in our code and 26 in the earlier one. Qubit permutations and single-qubit Clifford operations preserve this count. The [comparison](scripts/check_comparison.py) uses the [reference columns with source attribution](evidence/reference-columns.json).

## Reproduction

Run from this directory using Python 3.10 or later with assertions enabled.

```sh
python -B scripts/check.py
python -B scripts/check_comparison.py
python -B scripts/decoder.py
python -B scripts/replay_sat.py
python -B figures/plot.py
```

The first three commands need only the standard library. They check the bounds, all connected placements, the three error spectra through weight four, the witnesses and [independent SAT result](evidence/sat.json), and the difference from the earlier entry. The optional fourth command replays seed assignment 13_1_121 with CaDiCaL from `python-sat==1.9.dev15`, then applies the four pairs of swaps from the selected file. Other solver versions may find a different assignment. The last command needs Matplotlib.

Each label encodes a column with the least significant bit in row zero. Each pair of swaps preserves commutation because the four corresponding X labels and the four current Z labels separately XOR to zero. Site indices multiply the basis vectors (144143,989557) and (−784910,619610) in millionths. Six decimal places preserve the coordinates exactly. The minimum separation is 1.000000129809. Connectivity uses the verifier's one-hop tolerance and makes no circuit-depth claim.

Feng-Yuan Kuang · Huazhong University of Science and Technology · [@fykuang02](https://github.com/fykuang02). GPT-6 in Codex assisted with the research and documentation.
