# [[20,10,3]] CSS code on one layer

[中文](README.zh-CN.md) · [Collection](../../README.md) · [Proof](proof.md) · [Matrices and coordinates](evidence/submission.json)

Feng-Yuan Kuang · Huazhong University of Science and Technology · [@fykuang02](https://github.com/fykuang02) · Solver

**Competition record**  PR [#18452](https://github.com/unitaryfoundation/qldpc-challenge/pull/18452) merged on 28 December 2026. The [official listing](https://qecchallenge.com/codes/20-10-3-c.html) shows **g = 0.106** and r = 3.6056. The [merged file](https://github.com/unitaryfoundation/qldpc-challenge/blob/ca0421293de7a11b389fbd9d0e34b8b4b0d9d1bd/codes/20-10-3-c.json) and the [submitted file](https://github.com/unitaryfoundation/qldpc-challenge/blob/30e25e6f914b6638dca2b96794346d8f20ac313c/codes/20-10-3-c.json) match this archive. The local single-layer geometric score is **0.106508820**.

**[CI passed](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52164396355).** The [receipt](evidence/official-receipt.json) records 4,110,000 fast RIS trials with no refutation. The verifier found no fingerprint or WL match and classified this code as advancing the single-layer frontier for check weight eight.

The selected code encodes ten logical qubits on 20 sites. It reaches [three sharp bounds](proof.md) in sequence for binary CSS codes with $n\le20$, $k\ge10$ and $d\ge3$. The smallest possible maximum check weight is **8**. With this weight cap, at least **80** weight-three logical Paulis are unavoidable. Attaining both bounds forces at least **451** weight-four logical Paulis. We count physical Paulis up to phase and exclude stabilizers.

![Single-layer placement of the 20 qubits and the ten check rows](figures/layout.png)

## Choosing a design

| Design | Weight-three logicals | Weight-four logicals | Correctable doubles out of 1,710 | Extra tree hops | Failure at p = 1% |
|---|---:|---:|---:|---:|---:|
| [Initial SAT solution](data/initial.json) | 80 | 475 | 729 | 7 | 1.00925% |
| [Selected](data/selected.json) | 80 | **451** | **761** | **0** | **0.97968%** |
| [Alternative](data/alternative.json) | 80 | **451** | 757 | **0** | 0.98337% |

Five X and five Z rows have weight eight and rank ten together. A five-bit integer encodes each column, with bit zero giving row zero. Each list has 40 zero-XOR triples. The two families have no common support. The [MILP certificate](evidence/submission-cert.json) and [SAT check](evidence/sat.json) agree on exact distance three.

We saved [52 starting label pairs](data/seed-labels.json) and [132 connected placements](data/connected-sample.json) across 62 ordered matrix pairs. Different orderings can describe equivalent codes. Of these placements, 94 attain the fourth-order bound. Within that set we maximized double-error recovery and broke ties by minimizing bridges. Fourteen paired exchanges of Z labels take seed `13_0_78` to the selected matrix. A candidate correcting 765 doubles had 459 weight-four logicals. We prioritized attaining all three bounds. See the [search note](evidence/submission-note.md) for the search stages and their limitations.

A bridge is an edge whose removal disconnects one check's nearest-neighbor graph. Counting separately in each of ten graphs, the selected design has 23 bridges among 98 edges. The alternative minimizes bridges within the same 94 placements, with 22 among 99 edges. Losing one bridge costs four recoverable doubles. These two codes have identical stabilizer weight distributions, so that distribution alone cannot predict the number of recoverable doubles.

All three placements have largest check diameter $r=3.605551745617$ and minimum spacing $1.000000129809$. The geometric score is $4kd^2/(nr^4)$. The selected and alternative checks all connect without extra tree hops at the repository's routing tolerance. **Preserve six decimals** in the coordinates. Rounding the selected placement to five decimals reduces the minimum spacing to 0.999994212483. Geometry and decoder performance are numerical design choices with no global optimality claim.

## Distinguishing the earlier CSS code

The [unrestricted GALA entry by @enk100 and Eliya Nachmani](https://github.com/unitaryfoundation/qldpc-challenge/blob/9a89fa19101f89b813f153e024405e6ad23de6e9/codes/20-10-3-b.json) has the same parameters, check cap and 80 weight-three logicals. It has **65** stabilizers of weight 12. Our selected code has **64**. The count is invariant under qubit permutations and local Clifford gates, proving inequivalence under those operations. The [comparison script](scripts/check_comparison.py) also finds 455 weight-four logical Paulis and 747 recoverable doubles for that reference.

## Exact recovery comparison

Assume ideal syndrome measurements and independent depolarizing noise. The probabilities of I, X, Y and Z are $1-p,p/3,p/3,p/3$. For each syndrome choose a minimum-weight recovery, breaking ties by lexicographic support and then X, Y, Z. The [tables](data/recovery.json) give each recovery as X and Z bit masks. For $X^u Z^v$ the index is the five-bit integer $H_Xv$ plus 32 times the five-bit integer $H_Zu$.

Each of 1,024 leaders times the 1,024 stabilizers yields its successful errors. If $a_w$ counts successes at weight $w$, the failure probability is

$$1-\sum_{w=0}^{20}a_w(p/3)^w(1-p)^{20-w}.$$

**For every $0<p<3/4$, the selected version has lower failure probability than either of the other two** under these recovery rules. To see this, let $D(x)=\sum_w(a_w^{\rm selected}-a_w^{\rm other})x^w$ and $x=p/[3(1-p)]$. The success difference is $(1-p)^{20}D(x)$. Substituting $y=p/(3-4p)>0$ gives $x=y/(1+y)$. In both comparisons, $(1+y)^{20}D(y/(1+y))$ has strictly positive coefficients in degrees 2 through 17 and zero coefficients elsewhere. The [decoder check](scripts/decoder.py) verifies the signs with integer arithmetic.

## Reproduce

From this directory run Python 3.10 or newer, keeping assertions enabled. All three checks use the standard library.

```sh
python -B scripts/check.py
python -B scripts/check_comparison.py
python -B scripts/decoder.py
```

The [main check](scripts/check.py) enumerates all admissible column sets, verifies the fourth-moment proof, reconstructs and ranks the connected sample, and compares the selected design with the competition evidence. Optional [SAT replay](scripts/replay_sat.py) uses `python-sat==1.9.dev15`. The [figure script](figures/plot.py) uses Matplotlib. GPT-6 in Codex assisted with the research, software and documentation.
