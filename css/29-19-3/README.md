# Bilayer [[29,19,3]] CSS code

[中文](README.zh-CN.md) · [Collection](../../README.md) · [Submission](evidence/submission.json) · [Certificate](evidence/submission-cert.json) · [Research note](evidence/submission-note.md)

Swapping the Z columns of qubits on different layers of one planar site preserves the set of Z checks incident on that site. Choosing swaps that preserve commutation lets us reduce the number of weight-three logical errors at fixed geometry. This code encodes 19 logical qubits on 29 physical qubits at 15 planar sites and has exact distance three.

**Competition record**  PR [#18407](https://github.com/unitaryfoundation/qldpc-challenge/pull/18407) merged on 28 December 2026. The [official listing](https://qecchallenge.com/codes/29-19-3.html) shows **g = 0.0858** and r = 2.8794. The [merged file](https://github.com/unitaryfoundation/qldpc-challenge/blob/371f8cab16e543f5d4ef2f8829c17af1ae3699d5/codes/29-19-3.json) and the [submitted file](https://github.com/unitaryfoundation/qldpc-challenge/blob/451a78466dc99c4b63e214347de0242be674a53f/codes/29-19-3.json) match this archive. The locally computed score is **0.085781876** in the bilayer cell for maximum check weight of nine or more.

**[CI passed](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52123050917).** The [receipt](evidence/official-receipt.json) records 4,272,000 fast RIS trials with no refutation. The verifier found no fingerprint or WL match and classified this code as advancing the bilayer frontier for check weights of nine or more.

![Bilayer sites and support matrices for the X and Z checks](figures/layout.png)

## Comparing the designs

These geometric scores are calculated from the coordinates. The first candidate uses one physical layer, but its diameter exceeds the single-layer limit of four. All three qualify for the bilayer cell. The matrices or assignments differ between designs.

| Measure | [Planar](data/planar.json) | [Initial bilayer](data/wirebest24.json) | [Selected bilayer](data/selected.json) |
|---|---:|---:|---:|
| Physical layers | 1 | 2 | 2 |
| Distinct planar sites | 29 | 15 | 15 |
| Maximum check diameter | 4.126416544 | 2.879391000 | 2.879391000 |
| Local geometric score | 0.081351551 | 0.085781876 | **0.085781876** |
| Weight-three logical Paulis | 330 | 330 | **258** |
| Correctable double errors | 934 | 934 | **936** |
| Total routing estimate | 24 | 4 | 4 |

The selected score exceeds the planar candidate's score by about 5.45%. The two bilayer designs share the same planar sites. Reassigning X columns to sites and selecting new Z swaps within sites reduced the weight-three count by 21.82%. A [connected alternative](data/connected.json) has a zero routing estimate and a lower score of 0.077058472. We prioritized geometry and low-weight errors. The routing estimate sums per-check minimum spanning tree bounds. The cost of a particular extraction circuit remains to be measured. Neither the geometric score nor the weight-three count has a global optimality proof.

## Two tight bounds

1. **Maximum check weight is at least 15.** For a binary CSS code with at most 29 physical qubits, at least 19 logical qubits and distance at least three, both ranks must equal five. Each side needs 29 distinct nonzero columns. The 29 lightest five-bit columns contain a total of 71 ones, so some row weighs at least 15. Both sides attain weights 14, 14, 14, 14, 15. The [full proof](evidence/submission-note.md) allows degeneracy.
2. **The code attains its bound of 936 correctable double errors.** Assume perfect syndrome readout and correction of all single errors. Of the 1,024 syndromes, 88 are occupied by the identity and single errors. Every nonidentity stabilizer weighs at least 14, so two distinct errors through weight two cannot be equivalent. The 3,654 double errors cover all remaining syndromes. A minimum-weight recovery corrects exactly 936 of them. This count concerns ideal syndrome decoding.

## Matched comparison

The [existing [[29,19,2]] code](https://github.com/unitaryfoundation/qldpc-challenge/blob/9a89fa19101f89b813f153e024405e6ad23de6e9/codes/29-19-2.json) has the same length, dimension and maximum check weight. The [matched audit](evidence/peer-audit.json) used seeds 51 and 52 with 1,000,000 trials per seed and pair depth 10 for each code. Both runs found weight three for this code and weight two for the earlier code. The archived audit uses challenge-relative paths in place of machine-specific paths.

## Construction and reproduction

For X, list the integers from 1 through 31 in increasing order, omitting 15 and 31. The least significant bit is row zero. For Z exchange the following pairs of labels at their shared sites.

    (2,6) (4,5) (8,10) (9,25) (12,19) (13,29) (17,21) (20,27) (22,23) (28,30)

The binary outer products of the pairwise XORs sum to the contribution of the two omitted columns, giving commutation. Of the 126 zero-sum triples per side, six are shared. This gives 126 XXX, 126 ZZZ and 6 YYY logical operators up to phase. The minimum spacing between distinct sites is 1.000002000009. Rounding to six decimal places gives 1.000000805260. Keep the full twelve decimals when reproducing the routing calculation, since rounding can change nearest-neighbor relations.

Run these commands from this directory. The first uses the Python standard library and checks all four designs, the evidence and the certificate binding. The second replays the 400,000 proposals at seed 4 from the initial bilayer arrangement. The selected design occurs at zero-based index 216079. Tested with Python 3.13.18, NumPy 2.4.6 and Numba 0.68.1. The third redraws the figure with Matplotlib.

```sh
python -B scripts/check.py
python -B scripts/replay.py
python -B figures/plot.py
```

The X and Z witness searches each used 1,000,000 trials, at seeds 291903 and 291904 respectively. The JSON records witnessed upper bounds. [HiGHS](evidence/submission-cert.json) and [CryptoMiniSat](evidence/sat.json) independently ruled out smaller weights.
