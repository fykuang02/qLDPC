# [[32,20,4]] bilayer CSS code

[中文](README.zh-CN.md) · [Collection](../../README.md) · [Analytic proof](proof.md) · [Lattice bound](lattice.md) · [Matrices and coordinates](evidence/submission.json) · [Search note](evidence/submission-note.md)

Feng-Yuan Kuang · Huazhong University of Science and Technology · [@fykuang02](https://github.com/fykuang02) · Solver

**Competition record**  The [submitted file](https://github.com/unitaryfoundation/qldpc-challenge/blob/7117b077ac004023770bfc229e46756826d91594/codes/32-20-4-b.json) matches this archive. PR [#19305](https://github.com/unitaryfoundation/qldpc-challenge/pull/19305) was merged. The [merged file](https://github.com/unitaryfoundation/qldpc-challenge/blob/a6f780ba7186b92be43efcf1ea9ec70f9478516c/codes/32-20-4-b.json) matches the submission. The [official listing](https://qecchallenge.com/codes/32-20-4-b.html) shows **g = 0.0592** and r = 3.6057. The official index classifies distance four as `exact`. The local bilayer geometric score is **0.059162470**.

**[CI passed](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52667257091).** The [official receipt](evidence/official-receipt.json) records 4,326,000 fast RIS trials with no refutation. The verifier classified the entry as advancing the bilayer CSS frontier. The receipt flags a shared WL signature with `32-20-4.json`. The [row-space check](scripts/compare.py) gives an X/Z intersection dimension of one here and two in the existing entry. A qubit permutation or exchange of the two sides preserves that dimension. The receipt also flags sampling depth. The analytic distance proof is independent of trial count. Literature priority remains unverified.

This design encodes twenty logical qubits in 32 physical qubits at distance four. Each of 16 planar sites holds two qubits on separate layers. All twelve checks have weight 16. Projecting each check onto its sites gives a nearest-neighbor graph that stays connected after any single edge deletion.

![Site labels at left and the two check matrices with diameters at right](figures/layout.png)

## Sharp bounds

Our [proof](proof.md) covers binary CSS codes with at most 32 physical qubits, at least 20 logical qubits and distance at least four. It allows degenerate codes and redundant checks. The maximum check weight is at least **16**, the total check weight at least **192** and the number of physical weight-four logical Paulis at least **2,480**. Under perfect syndrome readout, recovery can correct at most **3,534 of 4,464** double errors. The cubic and quintic designs attain all four bounds. We count physical representatives separately and ignore global phase.

Work in $\mathbb F_{32}$ modulo $t^5+t^2+1$. For $x=0,\ldots,31$ take the six-bit labels $32+x$ and $32+x^e$ and change the row basis independently on each side. Each side has 1,240 zero-sum four-sets. For $e=3$ and $5$ the two families are disjoint, eliminating every mixed weight-four logical. Equality at $L_4=2480$ determines the [entire logical weight distribution](data/spectra.json), so changing the pairing cannot further reduce $L_5$ while keeping $L_4$ minimal.

The [existing unrestricted CSS entry by @mathysrennela](https://github.com/unitaryfoundation/qldpc-challenge/blob/dbd3b361c63cfc24e0abc45ee9a2d1b05fa59025/codes/32-20-4.json) has the same parameters. Our [comparison](scripts/compare.py) gives 2,760 weight-four logicals, 3,840 weight-five logicals and 3,324 correctable double errors for that design. The bilayer construction has 280 fewer weight-four logicals, corrects 210 more doubles and has 1,120 more weight-five logicals. These weight distributions rule out equivalence by qubit permutation and single-qubit Clifford operations.

## Six reproducible designs

$B_2$ counts double errors corrected by minimum-weight recovery. We count edges and bridges on the projected sites separately for each check, then add the twelve counts. Removing a bridge disconnects its graph. All geometric scores below are local calculations. The last column gives the failure probability at 1% depolarizing noise per qubit.

| Design | Power | Seed | $L_4$ | $L_5$ | $B_2$ | Edges | Bridges | Score | Failure |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| [Identity](data/initial.json) | 1 | 320100 | 3720 | 0 | 3069 | 290 | 0 | 0.059162470 | 1.54330671% |
| [Cubic start](data/cubic.json) | 3 | 320300 | 2480 | 4960 | 3534 | 304 | 0 | 0.059162470 | 1.16241498% |
| [Quintic start](data/quintic.json) | 5 | 320500 | 2480 | 4960 | 3534 | 294 | 0 | 0.059162470 | 1.16241498% |
| [Compact](data/compact.json) | 5 | 321535 | 2480 | 4960 | 3534 | 241 | 17 | **0.063162727** | 1.16241498% |
| [Precision](data/precision.json) | 3 | 323342 | 2480 | 4960 | 3534 | 367 | 0 | 0.059171567 | 1.16241498% |
| [**Selected**](data/selected.json) | 3 | 323342 | 2480 | 4960 | 3534 | **367** | **0** | 0.059162470 | 1.16241498% |

Of thirty powers, 25 satisfied commutation and twenty reached the logical count bound. In 12,000 single-layer samples per nonlinear power, none admitted a full basis within diameter four. We tested 156 bilayer placements on two triangular patches, then ran 48 further starts of 20,000 swap attempts per nonlinear power. At each move we chose fresh check bases using connectivity, bridges and edge counts. Finally we tested every one-swap neighbor of eight promising designs per power.

All six layouts have zero extra routing hops. Continuous fitting achieved the best score at diameter 3.547193, leaving 17 bridges. Rounding the precision design to five decimals drops the minimum spacing to 0.999994. The selected placement has maximum diameter **3.605690329** and spacing **1.000038566**. It preserves unit spacing at four, five and six decimals. Keep all six to reproduce the graph. The bilayer score is $g=10/r^4$ for maximum check diameter $r$.

Our [lattice argument](lattice.md) gives a lower bound of $\sqrt{12}$ on diameter for disjoint four-set families at 16 doubly occupied sites of an ideal unit triangular lattice. The selected design has ideal lattice diameter $\sqrt{13}$. This leaves a gap. The bound excludes general continuous coordinates, and the graph diagnostic makes no circuit-level noise prediction.

## Decoding and reproduction

The [six recovery tables](data/recovery.json) each have 4,096 entries. For an error $X^u Z^v$, read $H_Xv$ and $H_Zu$ as integers with row zero in the low bit and use index $H_Xv+64H_Zu$ to look up the X and Z masks. Choose a minimum-weight representative, breaking ties by lexicographic support order and then X, Y, Z. Multiply each recovery by all 4,096 stabilizers to count the successes $a_j$ at each weight. The table assumes independent depolarizing noise, perfect readout and ideal operations.

$$P_{\rm fail}=1-\sum_{j=0}^{32} a_j(p/3)^j(1-p)^{32-j}.$$

Run from this folder with assertions enabled. The first two commands use only the standard library. To repeat the unrestricted comparison, run `python -B scripts/compare.py PATH_TO_EXISTING_32-20-4.json`.

```sh
python -B scripts/check.py
python -B scripts/decoder.py
python -B scripts/search/replay.py
python -B figures/plot.py
```

The [replay](scripts/search/replay.py) checks all thirty powers and reconstructs the six archived designs from their seeds, including basis selection and coordinate fitting. It skips other exploratory starts. Tested with Python 3.13.18, NumPy 2.4.6, Numba 0.68.1 and SciPy 1.17.1. Plotting requires Matplotlib. One million trials per side found weight-four witnesses. The [HiGHS certificate](evidence/submission-cert.json) and [independent SAT record](evidence/sat.json) both rule out lighter logicals. GPT-6 in Codex assisted with research, code and writing.
