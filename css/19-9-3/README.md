# [[19,9,3]] CSS code on one layer

[中文](README.zh-CN.md) · [Collection](../../README.md) · [Proof](proof.md) · [Matrices and coordinates](evidence/submission.json)

Feng-Yuan Kuang · Huazhong University of Science and Technology · [@fykuang02](https://github.com/fykuang02) · Solver

**Competition record**  PR [#18568](https://github.com/unitaryfoundation/qldpc-challenge/pull/18568) merged on 28 December 2026. The [official listing](https://qecchallenge.com/codes/19-9-3-d.html) shows **g = 0.118** and r = 3.4641. The [merged file](https://github.com/unitaryfoundation/qldpc-challenge/blob/e9897031c8e7cb76ea85368ba5ca40d1bd410331/codes/19-9-3-d.json) and the [submitted file](https://github.com/unitaryfoundation/qldpc-challenge/blob/2d879f8513a6e11a5108cb6013c9cea5179243e5/codes/19-9-3-d.json) match this archive. The local single-layer geometric score is **0.118420991**.

**[CI passed](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52257607739).** The [receipt](evidence/official-receipt.json) records 4,092,000 fast RIS trials with no refutation. The verifier found no fingerprint or WL match and classified this code as advancing the single-layer frontier for check weight eight.

The selected design encodes nine logical qubits on 19 sites. It attains [three sharp bounds in sequence](proof.md) for binary CSS codes with $n\le19$, $k\ge9$ and $d\ge3$, including degenerate codes. The smallest possible maximum check weight is **8**. At this cap, there must be at least **62** weight-three logical Paulis. Attaining both bounds forces at least **358** weight-four logical Paulis. We count physical operators up to global phase, excluding stabilizers.

![Single-layer layout and the ten check graphs](figures/layout.png)

## Choice of design

| Design | Logical triples | Logical quadruples | Correctable doubles out of 1,539 | Extra tree hops | Failure at p = 1% |
|---|---:|---:|---:|---:|---:|
| [Initial SAT solution](data/initial.json) | 62 | 382 | 732 | 3 | 0.84104% |
| [Selected](data/selected.json) | 62 | **358** | **759** | **0** | **0.81584%** |
| [Alternative](data/alternative.json) | 62 | **358** | 755 | **0** | 0.81958% |

All ten rows weigh eight. The X and Z checks each have rank five. Each five-bit column label uses the least significant bit for row zero. Each side has 31 triples of columns summing to zero over the binary field. No support occurs on both sides. The [MILP certificate](evidence/submission-cert.json) and [SAT check](evidence/sat.json) agree on distance three.

We retained [13 starting assignments](data/seed-labels.json) from 405 attempts. The selected design follows 18 paired exchanges of Z labels from the initial solution and a change of check bases. Among [109 connected placements](data/connected-sample.json) with 87 ordered matrix pairs, 103 attain the fourth-order bound. We chose the placement recovering the most doubles among those 103 and used fewer bridges to break ties. The [search note](evidence/submission-note.md) documents the construction and failed attempts, including candidates correcting 760 doubles for which we found no connected placement. Different ordered matrices can describe equivalent codes.

A bridge is an edge whose removal disconnects one check graph. Counting the ten nearest-neighbor graphs separately, the selected design has **39 bridges in 87 edges**. Minimizing bridges first among the 103 placements gives **25 in 97 edges**. That alternative sacrifices four recoverable doubles. Both designs have identical stabilizer weight distributions.

The three designs have maximum check diameter $r=3.464102066728$, minimum spacing $1.000000129809$ and the same geometric score $g=4kd^2/(nr^4)$. The selected and alternative checks connect without extra tree hops at the challenge routing tolerance. **Keep all six decimal places** in the coordinates. Rounding to five places reduces the selected minimum spacing to 0.999994212483. The search leaves global layout and decoding optimality open.

## Comparison with earlier entries

| CSS entry | Geometry | Maximum check weight | Logical triples | Logical quadruples | Recoverable doubles | Weight-eight stabilizers |
|---|---|---:|---:|---:|---:|---:|
| [19-9-3](https://github.com/unitaryfoundation/qldpc-challenge/blob/9a89fa19101f89b813f153e024405e6ad23de6e9/codes/19-9-3.json) | Single layer | 10 | 99 | 396 | 666 | 27 |
| [19-9-3-b](https://github.com/unitaryfoundation/qldpc-challenge/blob/9a89fa19101f89b813f153e024405e6ad23de6e9/codes/19-9-3-b.json) | Unrestricted | 9 | 66 | 384 | 704 | 6 |
| [19-9-3-c](https://github.com/unitaryfoundation/qldpc-challenge/blob/9a89fa19101f89b813f153e024405e6ad23de6e9/codes/19-9-3-c.json) | Unrestricted | 8 | 67 | 354 | 719 | 7 |
| Selected | Single layer | 8 | 62 | 358 | 759 | 16 |

The first entry is by @mathysrennela and the other two by @enk100 and Eliya Nachmani. Qubit permutations and local Clifford gates preserve stabilizer weights. The last column distinguishes the selected code from all three. The unrestricted code with 354 logical quadruples has 67 logical triples, outside the equality condition for our bound. The [comparison script](scripts/check_comparison.py) uses the linked matrices.

## Exact recovery comparison

Assume ideal syndrome readout and independent depolarizing noise with probabilities $1-p,p/3,p/3,p/3$ for I, X, Y, Z. Each syndrome gets a minimum-weight recovery. Ties use lexicographic support and then X, Y, Z. The [tables](data/recovery.json) store X and Z masks at index $H_Xv+32H_Zu$ for $X^uZ^v$, interpreting each syndrome half as a five-bit integer.

Multiply the 1,024 leaders by the 1,024 stabilizers to enumerate every successful error once. If $a_w$ counts successes at weight $w$, the failure probability is

$$1-\sum_{w=0}^{19}a_w(p/3)^w(1-p)^{19-w}.$$

**The selected design has lower failure probability than both alternatives for $0<p\le0.5288877768$ under these tables.** Over $0<p<3/4$, the selected and alternative curves cross once in $(0.5288877768,0.5288877769)$. The selected and initial curves cross once in $(0.6273988880,0.6273988881)$.

To verify this, put $D(x)=\sum_w(a_w^{\rm selected}-a_w^{\rm other})x^w$. With $x=p/[3(1-p)]$, the success difference equals $(1-p)^{19}D(x)$. Substitute $y=p/(3-4p)>0$, so $x=y/(1+y)$. In each comparison the coefficients of $(1+y)^{19}D(y/(1+y))$ change sign once. Descartes' rule of signs and integer evaluation at the endpoints certify each interval.

## Reproduce

Run these standard-library checks from this directory with Python 3.10 or newer and assertions enabled.

```sh
python -B scripts/check.py
python -B scripts/check_comparison.py
python -B scripts/decoder.py
```

The [main check](scripts/check.py) enumerates the 5,550 admissible sets, verifies the moment argument, reconstructs the connected sample and checks the evidence. The [decoder check](scripts/decoder.py) reproduces the recovery tables and crossover brackets. Optional [SAT replay](scripts/replay_sat.py) uses `python-sat==1.9.dev15`. The [figure script](figures/plot.py) uses Matplotlib. GPT-6 in Codex assisted with the research, software and documentation.
