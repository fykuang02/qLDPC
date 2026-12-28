# [[21,11,3]] CSS code on one layer

[中文](README.zh-CN.md) · [Collection](../../README.md) · [Proof](proof.md) · [Matrices and coordinates](evidence/submission.json)

Feng-Yuan Kuang · Huazhong University of Science and Technology · [@fykuang02](https://github.com/fykuang02) · Solver

**Competition record**  PR [#18442](https://github.com/unitaryfoundation/qldpc-challenge/pull/18442) merged on 28 December 2026. The [official listing](https://qecchallenge.com/codes/21-11-3.html) shows **g = 0.112** and r = 3.6056. The [merged file](https://github.com/unitaryfoundation/qldpc-challenge/blob/de2d77341bbdf98186366905faec695ca9ad7a05/codes/21-11-3.json) and the [submitted file](https://github.com/unitaryfoundation/qldpc-challenge/blob/e3609460b25a6ff11e979ce6e78679f5d18bdf2e/codes/21-11-3.json) match this archive. The local single-layer geometric score is **0.111580669**.

**[CI passed](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52157086618).** The [receipt](evidence/official-receipt.json) records 4,128,000 fast RIS trials with no refutation. The verifier found no fingerprint or WL match and classified this code as advancing the single-layer frontier for check weights of nine or more.

We can encode 11 logical qubits in 21 sites with ten weight-nine checks. Two quantities attain [proved lower bounds](proof.md) for binary CSS codes with $n\le21$, $k\ge11$, $d\ge3$. The minimum possible maximum check weight is **9**. With this cap, the fewest weight-three logical Paulis is **88**. The selected design also corrects **29 more double errors** than its starting point at the same geometric score.

![Selected layout, qubit indices and the ten check rows](figures/layout.png)

## Choosing between three designs

| Design | Weight-three logicals | Weight-four logicals | Correctable doubles out of 1,890 | Extra tree hops | Failure probability at p = 1% |
|---|---:|---:|---:|---:|---:|
| [Initial SAT assignment](data/initial.json) | 88 | 573 | 797 | 5 | 1.11905% |
| [Selected](data/selected.json) | 88 | **547** | **826** | **0** | **1.09251%** |
| [Fewer bridges](data/alternative.json) | 88 | 567 | 816 | **0** | 1.10166% |

Each X or Z column is a five-bit integer, with bit zero giving the first row. Both sides contain 21 distinct nonzero labels. The ten rows have rank ten together. The labels on each side yield 44 triples with zero XOR, and the two families share no support. These are physical Pauli counts up to phase. The [solver certificate](evidence/submission-cert.json) and [SAT result](evidence/sat.json) agree on exact distance three.

We retained [48 starting pairs](data/seed-labels.json) and [328 connected placements](data/connected-sample.json) from 156 distinct ordered matrix pairs. Different orderings can describe equivalent codes. For each placement the archive stores the starting labels, the sequence of paired Z-column exchanges and the lattice sites. Nine exchanges take seed `13_1_135` to the selected checks. The [research note](evidence/submission-note.md) describes the search, including unsuccessful attempts at a tighter layout.

We maximized the correctable double count, then minimized weight-four logicals, then preferred fewer bridges. A bridge is a nearest-neighbor edge whose removal disconnects one check's support. Count each edge separately in every check using it. The selected version has 38 bridges among 109 such edges. The alternative has 24 among 115. If bridges matter more than ten additional recoverable doubles, the alternative is worth considering. These are geometric diagnostics. The search leaves the global optima for layout, weight-four logical count and decoder success open.

All three layouts have largest check diameter $r=3.605551745617$ and minimum spacing $1.000000129809$. The local score is $4kd^2/(nr^4)$. Only the initial Z checks need extra hops in their minimum spanning trees. **Preserve six decimals** in the coordinates. Rounding the selected layout to five drops the minimum spacing to 0.999994212483, below one.

## Exact comparison under independent depolarizing noise

Assume perfect syndrome measurements. A qubit has probability $1-p$ of identity and $p/3$ of each nonidentity Pauli. For each syndrome take a minimum-weight recovery, breaking ties by lexicographic support and then X, Y, Z. Each of the 1,024 leaders has 1,024 successful errors obtained by multiplying it by the stabilizer group. The [recovery data](data/recovery.json) store leaders as pairs of X and Z bit masks, indexed by syndrome $H_X v+32H_Z u$ for $X^u Z^v$, interpreting the two outputs as five-bit integers.

If $a_w$ is the successful count at weight $w$, the failure probability is

$$1-\sum_{w=0}^{21}a_w(p/3)^w(1-p)^{21-w}.$$

For **every** $0<p\le 0.62$, the selected recovery has the lowest failure probability of the three. The first crossover is with the fewer-bridges design at $p\approx0.6219459382$. The initial and selected recoveries cross near 0.6828965875 and 0.7334111869.

To check all crossings for $0<p<3/4$, form $D(x)=\sum_w (a_w^{\rm selected}-a_w^{\rm other})x^w$, with $x=p/[3(1-p)]$. Substituting $y=p/(3-4p)$ gives $x=y/(1+y)$. The coefficients of $(1+y)^{21}D(y/(1+y))$ have one sign change against the alternative and two against the initial design. Integer evaluations bracket that many positive roots in intervals of width $10^{-10}$ in $p$. Descartes' rule excludes further crossings. This comparison uses the specified recovery tables.

## Reproduce

Run from this directory with Python 3.10 or newer and assertions enabled. Both scripts use the standard library.

```sh
python -B scripts/check.py
python -B scripts/decoder.py
```

The [code check](scripts/check.py) enumerates the 902 legal column sets, replays the archived switches, ranks the connected sample and compares the selected checks and layout with the competition files. The [decoder check](scripts/decoder.py) rebuilds all three recovery tables and verifies the root brackets. To replay the initial assignment use [replay_sat.py](scripts/replay_sat.py) with `python-sat==1.9.dev15`. To redraw the figure use [plot.py](figures/plot.py) with NumPy and Matplotlib. GPT-6 in Codex assisted with the search, software and documentation.
