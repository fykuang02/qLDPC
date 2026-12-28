# Single-layer [[23,13,3]] CSS code

[中文](README.zh-CN.md) · [Collection](../../README.md) · [Submission](evidence/submission.json) · [Certificate](evidence/submission-cert.json) · [Research note and proof](evidence/submission-note.md)

Ten checks of weight ten encode 13 logical qubits in 23 physical qubits at exact distance three. Each check connects ten sites by nearest-neighbor steps in one plane. Among binary CSS codes of these dimensions and distance at least three, **ten is the minimum possible maximum check weight**. With this cap, the design achieves the minimum of **122 weight-three logical Paulis**.

**Competition record**  PR [#18416](https://github.com/unitaryfoundation/qldpc-challenge/pull/18416) merged on 28 December 2026. The [official listing](https://qecchallenge.com/codes/23-13-3-b.html) shows **g = 0.12** and r = 3.6056. The [merged file](https://github.com/unitaryfoundation/qldpc-challenge/blob/510519986bde73616c2a9acc91aede9bb9747d77/codes/23-13-3-b.json) and the [submitted file](https://github.com/unitaryfoundation/qldpc-challenge/blob/d9d62f2eaa1d1ef600afc98eb74de6a712981ac3/codes/23-13-3-b.json) match this archive. The local geometric score is **0.120401275** in the single-layer cell.

**[CI passed](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52134927428).** The [receipt](evidence/official-receipt.json) records 4,164,000 fast RIS trials with no refutation. The verifier found no fingerprint or WL match and classified this code as advancing the single-layer frontier for check weights of nine or more.

![Single-layer placement and matrices with the first X and Z checks highlighted](figures/layout.png)

## Choosing the design

| Metric | [First feasible](data/initial.json) | [Selected](data/selected.json) | [Lower weight-four count](data/alternative.json) |
|---|---:|---:|---:|
| Maximum check weight | 10 | 10 | 10 |
| Weight-three logical Paulis | 122 | 122 | 122 |
| Weight-four logical Paulis | 847 | 839 | **831** |
| Correctable doubles out of 2,277 | 849 | **852** | 845 |
| Syndromes reached through weight two | 919 | **922** | 915 |
| Largest check diameter | 3.803813334 | 3.605551746 | 3.605551746 |
| Local geometric score | 0.097194397 | 0.120401275 | 0.120401275 |
| Spanning-tree cost, total / worst | 20 / 3 | 0 / 0 | 0 / 0 |

The score increased by **23.88%** from the first feasible pair of matrices and placement. Among [35 connected candidates](data/connected-sample.json), the selected one gave the highest observed number of correctable doubles. It corrects seven more than the alternative with eight fewer weight-four logical Paulis. This assumes perfect syndrome measurement and a decoder that corrects every single error, then chooses one double per remaining occupied syndrome. Distinct doubles cannot differ by a stabilizer here.

The 35 designs give 34 different ordered matrix pairs before any equivalence testing. The first four came from the initial joint search and 31 from the second search. The check script tests connectivity and error counts for each one. Only the selected design reached 852 correctable doubles. Four designs tied at 831 weight-four logicals. Of these, the alternative corrects the most doubles.

The earlier [unrestricted CSS entry](https://github.com/unitaryfoundation/qldpc-challenge/blob/9a89fa19101f89b813f153e024405e6ad23de6e9/codes/23-13-3.json) has maximum check weight 12 and no coordinates. Its 119 weight-three logical Paulis are below the bound that applies under the stricter cap of ten. The new entry uses different matrices. The geometric score, weight-four count and double-error coverage are empirical results.

## How to reproduce it

Each integer in the X or Z list denotes a five-bit column with row zero in the low bit. For each side, the 23 columns are distinct and nonzero. The two sides each have 61 zero-sum triples and share none, so all weight-three logicals are pure X or pure Z. We count physical Pauli operators up to phase, excluding stabilizers. The [proof](evidence/submission-note.md) also covers degenerate codes and shows why only 55 unordered column sets need testing on each side.

The [starting placement](data/x-placement.json) was optimized for X alone. On it, the SAT search assigned compatible Z labels with a provisional diameter cutoff of 4.12. Joint refinement and lattice assignment followed. Multiply the integer site indices by the two basis vectors in millionths from the selected data file. This recovers all coordinates exactly with six decimal places. The nearest lengths differ by less than six parts in ten billion, within the verifier's hop tolerance. Their minimum is 1.000000129809. The routing cost is a connectivity diagnostic, independent of a circuit schedule.

Run from this directory with Python 3.10 or later and assertions enabled. The first command uses only the standard library.

```sh
python -B scripts/check.py
python -B scripts/replay_sat.py
python -B figures/plot.py
```

The optional second command replays the selected Z assignment using CaDiCaL in `python-sat==1.9.dev15`. Other versions can return another valid solution. The third requires Matplotlib. The main check recomputes the spectrum and layout and compares the witnesses, the solver certificate and the independent [SAT distance result](evidence/sat.json).

Feng-Yuan Kuang · Huazhong University of Science and Technology · [@fykuang02](https://github.com/fykuang02). GPT-6 in Codex assisted with the research and documentation.
