# [[18,8,3]] CSS code on one layer

[中文](README.zh-CN.md) · [Collection](../../README.md) · [Bounds and classification](proof.md) · [Competition matrices and coordinates](evidence/submission.json)

Feng-Yuan Kuang · Huazhong University of Science and Technology · [@fykuang02](https://github.com/fykuang02) · Solver

**Competition record**  PR [#18579](https://github.com/unitaryfoundation/qldpc-challenge/pull/18579) merged on 28 December 2026. The [official listing](https://qecchallenge.com/codes/18-8-3-c.html) shows **g = 0.198** and r = 3.0. The [merged file](https://github.com/unitaryfoundation/qldpc-challenge/blob/01ea06b382203b5d740ccf777709ca1a5c8334b9/codes/18-8-3-c.json) and the [submitted file](https://github.com/unitaryfoundation/qldpc-challenge/blob/7b8f077df229a3bc76aaa4405e487dc839b7f1ac/codes/18-8-3-c.json) match this archive. The local single-layer geometric score is **0.197530852**.

**[CI passed](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52264868471).** The [receipt](evidence/official-receipt.json) records 4,074,000 fast RIS trials with no refutation. The verifier found no fingerprint or WL match and classified this code as advancing the single-layer frontier for check weight at most eight. Its actual maximum check weight is seven.

The competition design encodes eight logical qubits in 18 physical qubits. Each of its five X and five Z checks has weight seven and connects through nearest-neighbor edges. It attains the minimum possible maximum check weight for binary CSS codes with $n\le18$, $k\ge8$ and $d\ge3$. With that cap, **56** physical weight-three logical Paulis are unavoidable. All six designs below attain this bound. Counts exclude stabilizers and ignore global phase.

![Planar arrangement of the qubits and the two check matrices](figures/layout.png)

## Why this design

We required a connected arrangement on a radius-two triangular lattice hexagon with one site removed. Checks had to fit within three ideal lattice spacings. We then minimized weight-four logical Paulis, maximized correctable doubles and broke ties by reducing the number of bridges. A bridge is an edge whose removal disconnects one check graph. Edges are counted separately in the ten graphs.

| Design | Weight-four logicals | Doubles corrected out of 1,377 | Extra tree hops | Bridges | Local g | Failure at p = 1% |
|---|---:|---:|---:|---:|---:|---:|
| [Initial SAT solution](data/initial.json) | 292 | 664 | 4 | Disconnected | 0.197531 | 0.74649% |
| [Competition design](data/selected.json) | **288** | 670 | 0 | 35 | 0.197531 | 0.74083% |
| [Most doubles in the compact class](data/compact-max.json) | 292 | **672** | 0 | 36 | 0.197531 | 0.73895% |
| [Fewest bridges in the compact class](data/fewest-bridges.json) | 300 | 662 | 0 | **27** | 0.197531 | 0.74837% |
| [Minimum weight-four count](data/alternative.json) | **278** | 684 | 0 | 37 | 0.094675 | 0.72763% |
| [Maximum double recovery](data/recovery-max.json) | 280 | **688** | 0 | 44 | 0.094675 | 0.72386% |

The [finite enumeration](proof.md) covers every commuting pair attaining the weight and triple bounds, up to specified permutations. After partial symmetry reduction, 1,261,500 assignments survive. The sharp minimum of 278 and maximum of 688 hold without imposing a layout. They require different codes. At 278 logical quadruples the largest double recovery count is 684.

Of 980 connected compact assignments across 85 ordered matrix pairs, eight reach the compact minimum of 288 logical quadruples. They all correct 670 doubles. The competition design has 35 bridges in 74 check edges. Different assignments may represent equivalent codes. The geometric optimum over arbitrary real coordinates remains open.

The two larger arrangements use maximum ideal diameter $\sqrt{13}$. We found them by swapping sites on a 37-site triangular grid. The alternative starts from the first label assignment in the ordering by increasing quadruples, decreasing double recovery and then enumeration order. The recovery maximum starts at position 19, counting from zero. The [search note](evidence/submission-note.md) details the construction and initial SAT search.

## Geometry and verification

In the submitted coordinates the largest check diameter is $r=3.000000048000$ and the smallest separation is $1.000000015999$. We used $g=4kd^2/(nr^4)$. A rotation and small expansion preserve the unit-spacing constraint after rounding to each precision from four to twelve decimal places. **Keep at least nine decimals** for the zero extra tree-hop result. Rounding to six decimals leaves the spacing valid but introduces 36 extra hops at the challenge tolerance. This is a routing diagnostic and does not predict circuit performance.

Each column is a five-bit integer with bit zero specifying the first row. The [MILP certificate](evidence/submission-cert.json) and an [independent SAT check](evidence/sat.json) establish exact distance three. The earlier bilayer entries [18-8-3 by Gideon Lee](https://github.com/unitaryfoundation/qldpc-challenge/blob/7e915c517fa74f159a8fc894b05b190cc8757488/codes/18-8-3.json) and [18-8-3-b by @Ming-yuan-Liang](https://github.com/unitaryfoundation/qldpc-challenge/blob/7e915c517fa74f159a8fc894b05b190cc8757488/codes/18-8-3-b.json) have no weight-seven stabilizers. Our submission has ten. This count is invariant under local Clifford gates and permutations.

## Recovery performance

Assume perfect syndrome readout and independent depolarizing noise with probabilities $1-p,p/3,p/3,p/3$ for I, X, Y, Z. For each syndrome the [recovery table](data/recovery.json) selects a minimum-weight Pauli, breaking ties by support in lexicographic order and then by X, Y, Z. For $X^uZ^v$ the index is $H_Xv+32H_Zu$, reading each half as a five-bit integer. Each entry gives the X and Z bit masks.

Multiplying each of 1,024 leaders by every stabilizer gives all successful errors once. If $a_w$ is the number of successes of weight $w$, then

$$P_{\rm fail}=1-\sum_{w=0}^{18} a_w(p/3)^w(1-p)^{18-w}.$$

**For these six tables the ordering by recoverable doubles agrees with the ordering by lower failure probability for all $0<p\le0.10$.** For each adjacent pair, let $D(x)$ have coefficients given by the difference of the success counts. Set $y=p/(3-4p)$, so $x=p/[3(1-p)]=y/(1+y)$. The success difference has the sign of $(1+y)^{18}D(y/(1+y))$. After removing $y^2$, its positive constant term exceeds the absolute contribution of all negative terms at $y=1/26$. This proves positivity throughout the interval by integer arithmetic.

## Reproduce

Use Python 3.10 or newer from this directory, with assertions enabled. These three checks use only the standard library.

```sh
python -B scripts/check_bounds.py
python -B scripts/layout.py
python -B scripts/decoder.py
```

For the complete classification and layout enumeration, run [compact.py](scripts/compact.py). It calls [classify.py](scripts/classify.py) in the same process. The [SAT replay](scripts/replay_sat.py) recovers the initial solution. The [plot script](figures/plot.py) regenerates the figure.

```sh
python -B scripts/compact.py
python -B scripts/replay_sat.py
python -B figures/plot.py
```

The full replay was tested with Python 3.13, NumPy 2.4.6, Numba 0.68.1, python-sat 1.9.dev15 and Matplotlib. GPT-6 in Codex assisted with the research, software and writing.
