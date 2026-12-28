# Single-layer [[24,14,3]] CSS code

[中文](README.zh-CN.md) · [Collection](../../README.md) · [Submission](evidence/submission.json) · [Certificate](evidence/submission-cert.json) · [Proof and search record](evidence/submission-note.md)

This code encodes 14 logical qubits on 24 distinct sites in a plane. The five X checks and five Z checks each have weight 11. Starting from a design with one disconnected check, three pairs of label swaps and a new placement brought every check into a single nearest-neighbor component. The geometric score stayed constant while nine more double errors became correctable.

**Competition record**  PR [#18424](https://github.com/unitaryfoundation/qldpc-challenge/pull/18424) merged on 28 December 2026. The [official listing](https://qecchallenge.com/codes/24-14-3-b.html) shows **g = 0.124** and r = 3.6056. The [merged file](https://github.com/unitaryfoundation/qldpc-challenge/blob/3d955da902ae18bd2e8ed49107bf0fed6fe6deb8/codes/24-14-3-b.json) and the [submitted file](https://github.com/unitaryfoundation/qldpc-challenge/blob/c7c1ffbda14cd3917315a44ef972fcae8b629604/codes/24-14-3-b.json) match this archive. The single-layer geometric score is **0.124260290** by local calculation.

**[CI passed](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52142183367).** The [receipt](evidence/official-receipt.json) records 4,182,000 fast RIS trials with no refutation. The verifier found no exact duplicate and classified this code as advancing the single-layer frontier for check weights of nine or more.

**Why the WL signatures coincide.** The official receipt flags a possible duplicate. The [permutation audit](evidence/permutation-audit.json) finds inequivalent codes. For each side, the row space intersects its orthogonal complement in dimension zero for the previous code and one for ours. There is also a direct check. Form all 1,024 stabilizers from the 32 row combinations on each side and take the union of each pair of supports. The previous code has two weight-nine stabilizers and this one has none. Qubit permutations and single-qubit Clifford operations preserve these counts, establishing a signature collision. The [comparison script](scripts/check_comparison.py) uses the [reference columns and attribution](evidence/reference-columns.json) to reproduce both distinctions.

![The 24 physical qubits and their X and Z checks, highlighting checks X0 and Z1](figures/layout.png)

## Which version to use

| Metric | [Starting design](data/initial.json) | [Selected](data/selected.json) | [Lower weight-four count](data/alternative.json) |
|---|---:|---:|---:|
| Maximum check weight | 11 | 11 | 11 |
| Weight-three logical Paulis | 136 | 136 | 136 |
| Weight-four logical Paulis | 1,012 | 996 | **992** |
| Correctable double errors out of 2,484 | 888 | **897** | 896 |
| Syndromes reached through weight two | 961 | 970 | 969 |
| Maximum check diameter | 3.605551746 | 3.605551746 | 3.605551746 |
| Local geometric score | 0.124260290 | 0.124260290 | 0.124260290 |
| Spanning-tree cost, total / worst | 1 / 1 | 0 / 0 | 0 / 0 |

The [30 connected candidates](data/connected-sample.json) use different ordered Z lists. Under perfect syndrome measurement, the selected design corrects the most doubles in this sample. We reserve all 73 syndromes of weight zero and one, then choose one double error for each additional syndrome reached. No two distinct doubles can differ by a stabilizer. The alternative trades one correctable double for four fewer weight-four logical Paulis.

A wider search reached 910 correctable doubles with [a matrix pair without a layout](data/unplaced.json). The check reconstructs this pair from starting list 25 and confirms 136 weight-three and 994 weight-four logical Paulis. We found no fully connected placement for it at the same diameter. It has no geometric score here and was excluded from the submission.

The [earlier CSS code](https://github.com/unitaryfoundation/qldpc-challenge/blob/9a89fa19101f89b813f153e024405e6ad23de6e9/codes/24-14-3.json) has the same maximum weight but no coordinates. Its two column lists each have 71 zero-XOR triples and share none. Here they each have 68 and also share none, reducing the total from **142 to 136**. Counts are physical Pauli operators up to phase, excluding stabilizers.

## Why 11 and 136 are sharp

At length at most 24, dimension at least 14 and distance at least three, the [rank argument](evidence/submission-note.md) forces five independent checks on each side, with 24 distinct nonzero five-bit labels. Their total bit weight is at least 52, so some row weighs at least 11. At this cap there are 730 admissible column sets on each side. If D contains the seven omitted labels, the retained triple count is 71 minus the number of zero-XOR triples in D. Exactly 30 sets attain the minimum of 68. A mixed logical triple would require a common triple, so the construction attains the lower bound of 136. Geometry, weight-four count and double-error coverage are search results with no global optimality claim.

## Reproduce the selection

Read each column with the least significant bit in row zero. X omits labels 3, 7, 27, 28, 29, 30 and 31 from the increasing nonzero list. Each four-index switch swaps two pairs of Z entries. The corresponding four X labels XOR to zero and the four current Z labels do too. The two changes to the cross matrix cancel over the binary field. Starting with [seed 351](data/seed-labels.json), the selected switches are (2,11,4,9), (2,15,12,22) and (10,14,11,15), with zero-based indices.

Each coordinate is an integer combination of (144143,989557) and (−784910,619610), in millionths of a spacing unit. The minimum separation is 1.000000129809. Six decimal places preserve the placement exactly. All three nearest lengths agree within the verifier's hop tolerance. The routing diagnostic does not estimate physical circuit depth.

Run from this directory with Python 3.10 or later and assertions enabled.

```sh
python -B scripts/check.py
python -B scripts/replay_sat.py
python -B figures/plot.py
```

The standard-library check enumerates all admissible column sets, reconstructs the 30 connected designs from nine seed lists and checks the selection. It independently recomputes the error spectrum through weight four for the three designs above, verifies their geometry and compares the submitted witnesses, certificate and [SAT distance result](evidence/sat.json). The optional second command uses CaDiCaL in `python-sat==1.9.dev15` to replay the initial Z assignment and switches. Different versions can return another solution. The third requires Matplotlib.

Feng-Yuan Kuang · Huazhong University of Science and Technology · [@fykuang02](https://github.com/fykuang02). GPT-6 in Codex assisted with the research and documentation.
