# [[47,35,3]] bilayer CSS code

[中文](README.zh-CN.md) · [Collection](../../README.md) · [Proof and enumeration](proof.md) · [Checks and coordinates](evidence/submission.json) · [Submission note](evidence/submission-note.md)

Feng-Yuan Kuang · Huazhong University of Science and Technology · [@fykuang02](https://github.com/fykuang02) · Solver

**Competition record**  The [submitted file](https://github.com/unitaryfoundation/qldpc-challenge/blob/3b111a6d20d9f09ed79db154ffc3c0b30ab0f2ce/codes/47-35-3.json) matches this archive. PR [#19465](https://github.com/unitaryfoundation/qldpc-challenge/pull/19465) was merged. The [merged file](https://github.com/unitaryfoundation/qldpc-challenge/blob/b31b024a0ecc3dfb61ca4b37e014c4f8f7fa7263/codes/47-35-3.json) matches the submission. The [official listing](https://qecchallenge.com/codes/47-35-3.html) shows **g = 0.0262** and r = 4.0. The official index classifies distance three as `exact`. The local bilayer geometric score is **0.026179369**.

**[CI passed](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52821318965).** The [official receipt](evidence/official-receipt.json) records 4,596,000 fast RIS trials with no refutation. The orbit-fold trial count was 0. The verifier classified the entry as advancing the bilayer CSS frontier. The analytic distance proof is independent of trial count. Literature priority remains unverified.

This design encodes 35 logical qubits in 47 physical qubits. The [46-qubit layout](../46-34-3/README.md) fills all 23 sites. Adding a singleton raises the minimum check diameter from $\sqrt{13}$ to four on the unit triangular lattice at check cap 20. We redesigned the patch. Every projected check remains connected after deleting any one nearest-neighbor edge.

- Every binary CSS code with $n\le47, k\ge35, d\ge3$ has maximum check weight at least **20**. With this cap there are at least **538** weight-three logical errors. The selected code reaches both bounds. The [proof](proof.md) includes degenerate codes.
- With 23 double sites and one singleton, the selected lattice indices attain minimum check diameter **4**. We increased the spacing slightly for coordinate rounding. Optimality over continuous placements remains open.

![Bilayer layout and both check matrices](figures/layout.png)

## Choosing the layout

$L_3$ and $L_4$ count physical logical errors up to phase, excluding stabilizers. $B_2$ counts correctable doubles among 9,729 two-qubit Pauli errors under minimum-weight recovery. The bilayer score is $g=kd^2/(nr^4)$ for maximum projected check diameter $r$. Edge counts sum the nearest-neighbor edges across all checks after merging coincident sites in each check. Failure probabilities assume independent depolarization at 1% physical error probability and ideal operations and readout.

| Version | $L_3$ | $L_4$ | $B_2$ | Diameter $r$ | Local $g$ | Edges | Failure |
|---|---:|---:|---:|---:|---:|---:|---:|
| [Initial](data/initial.json) | 539 | 6,892 | 3,448 | 4.58266735 | 0.015196353 | 264 | 5.60724826% |
| [Selected matrices, wider patch](data/connected.json) | 538 | 6,852 | 3,541 | 4.58266735 | 0.015196353 | 381 | 5.54173044% |
| [Paired control, most doubles](data/recovery.json) | 538 | 6,852 | 3,515 | 4.58266735 | 0.015196353 | 369 | 5.56004725% |
| [Paired control, fewer weight-four errors](data/dense.json) | 538 | 6,837 | 3,474 | 4.58266735 | 0.015196353 | 381 | 5.58893145% |
| [Compact match before exchanges](data/outer.json) | 539 | 6,883 | 3,493 | 4.00008000 | 0.026178092 | 434 | 5.57554609% |
| [Fewest weight-four errors](data/compact.json) | 538 | 6,829 | 3,518 | 4.00008000 | 0.026178092 | 423 | 5.55793377% |
| [Alternative with more edges](data/edges.json) | 538 | 6,850 | 3,539 | 4.00008000 | 0.026178092 | 430 | 5.54313942% |
| [Selected matrices before refinement](data/before.json) | 538 | 6,852 | 3,541 | 4.00008000 | 0.026178092 | 400 | 5.54173044% |
| [Six decimal places](data/precision.json) | 538 | 6,852 | 3,541 | 4.00000052 | 0.026180173 | 415 | 5.54173044% |
| [Selected](data/selected.json) | **538** | 6,852 | **3,541** | 4.00003120 | **0.026179369** | 415 | 5.54173044% |

## Selection and stability

Among designs attaining both algebraic bounds we prioritized diameter, connectivity after edge deletion, spacing after rounding and then double recovery. Relative to the first sample, the selected code corrects 93 more doubles and has 40 fewer weight-four logical errors. The compact alternative with 6,829 weight-four errors corrects 23 fewer doubles. Another alternative has fifteen more edges and corrects two fewer doubles.

For the same matrices, changing the patch reduces the projected diameter from about 4.583 to 4.00003 and raises the edge count from 381 to 415. The six-place basis scores slightly higher but fails spacing at five places. The selected coordinates pass at every precision from three to ten places. Retain all ten for routing.

## Why the diameter increases

Sites farther apart than the target diameter cannot share a check. At diameter $\sqrt{13}$ the [double-site enumeration](scripts/search/lens.py) returned 93 shapes. [Adding a singleton](scripts/search/extend.py) gives 2,901 extensions. We assign permitted rows to each site, then [match](scripts/search/hall.py) its qubits to distinct labels. Even allowing all 63 nonzero labels, no extension works. The [verification](scripts/search/envelope.py) requires a decision for each case.

At diameter four we tried 169 centers in a fundamental parallelogram and chose the nearest 24 sites, considering every tie. Marking a singleton with a far neighbor and identifying symmetries gave [999 marked shapes](scripts/search/patches.py). We sampled two with sixteen and seventeen far pairs. The latter has 55 unit edges. Its constrained sites are nine doubles and the singleton.

## Matching and grouped exchanges

The [control](scripts/search/pair.py) uses a label set invariant under exchanging the two three-bit halves. It permutes 22 pairs and three fixed labels separately. Ten seeds each tested 16,000 permutations, varying whether pairs of weight at most two or just pairs of weight one stayed in their own groups. Including repeats and symmetries, 47,978 of 2,392,064 matches reached 538.

The [compact search](scripts/search/match.py) begins with two [feasible starts](scripts/search/shapes.py). At seeds 473211 through 473220 generate 256 assignments each, using 160 proposed swaps per assignment. Add 100 to the seed and make 2,000,000 draws, selecting X and Z independently and shuffling internal Z labels. Reversing Z order at a double site adds $uv^\mathsf{T}$ to the cross parity matrix, where $u,v$ are the differences on the two sides. Solve 36 linear equations for 23 orientation bits. The 2,621 commuting matches have minimum weight-three count 539.

Keep up to twelve matches per seed with $L_3\le545$, yielding 120 starts. [Two transpositions](scripts/search/exchange.py) preserve commutation when both pairs have the same differences on both sides. [Three transpositions](scripts/search/six.py) work when the differences agree on one side and sum to zero on the other. We also imposed all distance exclusions. At 538 weight-three logicals the five stages attained 3,515, 3,522, 3,531, 3,541 and 3,541 correctable doubles.

The selected path starts at seed 473216, draw 588902 from zero, orientation word 7221556. After 137 two-pair and 197 three-pair moves, $(L_3,L_4,B_2)$ went from $(540,6888,3466)$ to $(538,6852,3541)$.

| Start | First batch | Second batch | Third batch |
|---|---:|---:|---:|
| Random | 6/24 | 6/48 | 5/48 |
| Preassigned, penalty 250 | 24/24 | 48/48 | 48/48 |
| Preassigned, penalty 15,000 | 24/24 | 48/48 | 48/48 |

The table counts runs reaching squared check diameter at most sixteen on lattice indices. Seeds 480018 and 480105 used 18,000 and 23,000 proposals respectively, with local descent. Nearest-neighbor edges rose from 400 to 415.

## Checks and reproduction

The [weight spectra](data/spectra.json) follow from the stabilizer weight distributions. The [ten recovery tables](data/decoder-tables.json) use syndrome index $H_Xv+64H_Zu$ for $X^uZ^v$, with row zero as the low bit on each side. Ties use support order followed by letter order X, Y, Z. Each syndrome leader times the 4,096 stabilizers gives all successful errors in that syndrome. For successful counts $a_j$ by weight, the failure probability is

$$P_{\rm fail}=1-\sum_{j=0}^{47}a_j(p/3)^j(1-p)^{47-j}.$$

Run the following from this directory with assertions enabled. The first two checks use only the standard library. The replay script rebuilds the ten archived examples. With `--full` it repeats all 20 matching streams, five stages of grouped exchanges, the diameter test on 2,901 extensions and the three layout comparisons for the selected matrices, omitting other exploratory layouts. Tested with Python 3.13.18, NumPy 2.4.6 and Numba 0.68.1. Full replay also requires python-sat. The plot requires Matplotlib.

```sh
python -B scripts/check.py
python -B scripts/decoder.py
python -B scripts/search/replay.py
python -B scripts/search/replay.py --full
python -B figures/plot.py
```

The challenge surrogate ran 2.1 million trials per side. Both the [HiGHS certificate](evidence/submission-cert.json) and the [separate SAT result](evidence/sat.json) confirm distance three on each side. GPT-6 in Codex assisted with research, programming and writing.
