# [[17,7,3]] CSS code on one layer

[中文](README.zh-CN.md) · [Collection](../../README.md) · [Bounds and classification](proof.md) · [Competition matrices and coordinates](evidence/submission.json)

Feng-Yuan Kuang · Huazhong University of Science and Technology · [@fykuang02](https://github.com/fykuang02) · Solver

**Competition record**  PR [#18593](https://github.com/unitaryfoundation/qldpc-challenge/pull/18593) merged on 28 December 2026. The [official listing](https://qecchallenge.com/codes/17-7-3.html) shows **g = 0.183** and r = 3.0. The [merged file](https://github.com/unitaryfoundation/qldpc-challenge/blob/b8efcab5e9337b3dfc8c91b7152a05219c3dfbc4/codes/17-7-3.json) and the [submitted file](https://github.com/unitaryfoundation/qldpc-challenge/blob/4ab2e955574561ccfd9ec7a9482d1651b84ed7b8/codes/17-7-3.json) match this archive. The local single-layer geometric score is **0.183006524**.

**[CI passed](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52283549448).** The [receipt](evidence/official-receipt.json) records 4,056,000 fast RIS trials with no refutation. The verifier found no fingerprint or WL match and classified this code as advancing the single-layer frontier for check weight at most eight. Its actual maximum check weight is seven.

This code encodes seven logical qubits in 17 physical qubits. All five X and five Z checks have weight seven. Each check is connected by nearest-neighbor edges. Compared with the [15-qubit single-layer entry](https://github.com/unitaryfoundation/qldpc-challenge/blob/eebb71246476f60e581a91d97cf1c75a8a3975eb/codes/15-7-3.json), two more physical qubits reduce the maximum check weight from eight to seven at the same dimension and distance.

![The 17 sites, their labels and the two CSS check matrices](figures/layout.png)

## What is optimal

Consider binary CSS codes with $n\le17$, $k\ge7$ and $d\ge3$, including degenerate codes. The smallest possible maximum check weight is **7**. At that cap there are at least **36** weight-three logical Paulis. Given both bounds, there are at least **228** weight-four logical Paulis and at most **713** correctable doubles. Counts refer to physical Paulis up to phase, excluding stabilizers for the logical counts. The [proof](proof.md) includes the finite classification of commuting matrices.

The wider alternative attains all four bounds. The competition design achieves 710 correctable doubles, the maximum when we also require connected checks of diameter at most three lattice units on the radius-two triangular hexagon with two sites removed. We kept this smaller diameter for its higher geometric score. We have no proof of geometric optimality over arbitrary planar coordinates.

## Five designs

Each design has 36 logical triples. $B_2$ counts correctable errors among 1,224 doubles. A bridge disconnects a check graph when removed. We count edges and bridges separately in each of the ten nearest-neighbor graphs. Failure probabilities use the recovery rule below at $p=0.01$.

| Design | $L_4$ | $B_2$ | Extra tree hops | Bridges / edges | Local $g$ | Failure |
|---|---:|---:|---:|---:|---:|---:|
| [Initial SAT placement](data/initial.json) | 242 | 689 | 2 | Disconnected | 0.183007 | 0.57156553% |
| [Competition](data/selected.json) | **228** | **710** | 0 | 22 / 84 | 0.183007 | 0.55156507% |
| [Wider alternative](data/alternative.json) | **228** | **713** | 0 | 24 / 81 | 0.102941 | 0.54870786% |
| [Fewest bridges](data/fewest-bridges.json) | 248 | 686 | 0 | 11 / 87 | 0.183007 | 0.57442273% |
| [Six checks without bridges](data/robust.json) | 236 | 699 | 0 | 15 / 95 | 0.183007 | 0.56204150% |

The compact search yielded 50,952 connected placements. Of these, 572 attained both $L_4=228$ and $B_2=710$. Among them the selected layout minimizes the total bridge count at 22. The two remaining compact variants show how much the logical counts change when prioritizing connectivity.

## Coordinates and certificates

A five-bit integer encodes each column. Its least significant bit selects the first check. The [submission note](evidence/submission-note.md) gives the lattice indices, rotation and scale. With the archived twelve-decimal coordinates, the shortest separation is 1.000000015999 and the largest check diameter is $r=3.000000048001$. The local score is $g=4kd^2/(nr^4)$. Rounding to four through twelve decimals preserves unit spacing. **Keep nine through twelve decimals** to preserve zero extra tree hops. Six decimals produce 32 extra hops at the challenge tolerance. These diagnostics describe the layout and do not model circuit errors.

The [HiGHS certificate](evidence/submission-cert.json) and [independent SAT check](evidence/sat.json) establish exact distance three in both sectors. The zero-based witnesses are X on positions 1, 6, 11 and Z on 1, 4, 5.

## Recovery performance

Assume perfect syndrome readout and independent depolarizing noise with probabilities $1-p,p/3,p/3,p/3$ for I, X, Y, Z. For each syndrome the [recovery table](data/recovery.json) selects a minimum-weight Pauli, breaking ties by support in lexicographic order and then by X, Y, Z. For $X^uZ^v$ the index is $H_Xv+32H_Zu$, reading each half as a five-bit integer. Each entry gives the X and Z bit masks.

Multiplying each of 1,024 leaders by every stabilizer gives all successful errors once. If $a_w$ is the number of successes of weight $w$, then

$$P_{\rm fail}=1-\sum_{w=0}^{17} a_w(p/3)^w(1-p)^{17-w}.$$

**For these five tables the ordering by recoverable doubles agrees with the ordering by lower failure probability for all $0<p\le0.10$.** For each adjacent pair, let $D(x)$ have coefficients given by the difference of the success counts. Set $y=p/(3-4p)$, so $x=p/[3(1-p)]=y/(1+y)$. The success difference has the sign of $(1+y)^{17}D(y/(1+y))$. After removing $y^2$, its positive constant term exceeds the absolute contribution of all negative terms at $y=1/26$. This proves positivity throughout the interval by integer arithmetic.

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
