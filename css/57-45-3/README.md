# Bilayer CSS code [[57,45,3]]

[中文](README.zh-CN.md) · [Collection](../../README.md) · [Proofs](proof.md) · [Matrices and coordinates](evidence/submission.json) · [Submission note](evidence/submission-note.md)

Feng-Yuan Kuang · Huazhong University of Science and Technology · [@fykuang02](https://github.com/fykuang02) · Solver

**Competition record**  The [submitted file](https://github.com/unitaryfoundation/qldpc-challenge/blob/014db681ebf126b89671a1f084caf8475c3b7bac/codes/57-45-3.json) matches this archive. PR [#19774](https://github.com/unitaryfoundation/qldpc-challenge/pull/19774) is open for review. The official listing is pending. The local bilayer geometric score is **0.016110754**.

**[CI passed](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/53036891319).** The [official receipt](evidence/official-receipt.json) records 4,776,000 fast RIS trials with no refutation. The orbit-fold trial count was 0. The verifier classified the entry as advancing the bilayer CSS frontier. The analytic distance proof is independent of trial count. Literature priority remains unverified.

This design encodes 45 logical qubits in 57 physical qubits. The [56-qubit code](../56-44-3/README.md) fills 28 two-layer sites. The new code uses a 29th site for one qubit. A single extra pair of nonzero check columns would break commutation, so we rebuilt the matching.

- For binary CSS codes with $n\le57,k\ge45,d\ge3$ the minimum maximum check weight is **27**. With this cap, at least **960** weight-three logical Pauli errors occur. This design meets both bounds.
- At both minima we prove $L_4\ge14944$ and $B_2\le3924$. The selected design has **15,190** weight-four logicals and corrects **3,912** doubles while preserving all single corrections. The two secondary optima remain open.
- The ideal squared diameter is **21**, minimal on the 12 sampled triangular patches for this column set. Each of the twelve projected checks is connected by nearest neighbors without bridges. The continuous optimum remains open.

![Bilayer layout and check matrices](figures/layout.png)

## Design comparison

$L_3,L_4$ count physical Pauli errors that act as nontrivial logicals, up to phase. $B_2$ counts recoverable doubles out of 14,364. The local geometric score is $g=kd^2/(nr^4)$ with $r$ the largest projected check diameter. Edge counts sum over checks after merging coincident sites. Failure probabilities assume independent 1% depolarizing noise with ideal operations and readout.

| Design | $L_3$ | $L_4$ | $B_2$ | Diameter $r$ | Local $g$ | Edges | Bridges | Failure |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| [Initial control](data/initial.json) | 981 | 15,151 | 3,866 | 5.29158094 | 0.009062299 | 434 | 18 | 8.67061928% |
| [Connected control](data/connected.json) | 981 | 15,151 | 3,866 | 5.29158094 | 0.009062299 | 601 | 0 | 8.67061928% |
| [Symmetric, most doubles](data/recovery.json) | 961 | 15,219 | 3,880 | 5.19622933 | 0.009746012 | 564 | 0 | 8.66169945% |
| [Symmetric, lower weight four](data/dense.json) | 961 | 15,199 | 3,858 | 5.29158094 | 0.009062299 | 577 | 0 | 8.67571632% |
| [Selected path start](data/outer.json) | 961 | 15,217 | 3,859 | 4.58264352 | 0.016110754 | 594 | 0 | 8.67507919% |
| [Lower weight-four alternative](data/compact.json) | 960 | 15,147 | 3,894 | 4.58264352 | 0.016110754 | 593 | 0 | 8.65277962% |
| [Alternate placement](data/edges.json) | 960 | 15,190 | 3,912 | 4.58264352 | 0.016110754 | 593 | 0 | 8.64131127% |
| [Free placement, same matrices](data/before.json) | 960 | 15,190 | 3,912 | 5.00007400 | 0.011367748 | 580 | 0 | 8.64131127% |
| [Six decimals](data/precision.json) | 960 | 15,190 | 3,912 | 4.58257629 | 0.016111699 | 598 | 0 | 8.64131127% |
| [Selected](data/selected.json) | 960 | 15,190 | 3,912 | 4.58264352 | 0.016110754 | 598 | 0 | 8.64131127% |

The [compact alternative](data/compact.json) has 43 fewer weight-four logicals and gives up 18 double corrections. Both designs meet the two lower bounds with bridge-free layouts of the same diameter. We prioritized double recovery at that diameter. From the [starting match](data/outer.json) to the selected one, decoder failure fell from 8.67507919% to 8.64131127%.

The [free placement control](data/before.json) uses the selected matrices. Preplacing boundary sites reduced the ideal squared diameter from 25 to 21 and raised the local score by **41.72%**. Both placements have zero extra routing hops. All 188 boundary-based placements including refinements reached 21 without bridges. Annealing for 21,500 steps with seed 576103 followed by 28,500 with seed 576151 gave 598 nearest-neighbor edges. Another compact layout of the same code has 593.

The [six-decimal basis](data/precision.json) improves the score by about 0.00587%, but rounding to five places lowers the minimum spacing to 0.99999421. The chosen basis retains unit spacing at three through ten places. Use all ten to reproduce routing. For lattice coordinates $(i,j)$ the physical point is

$$10^{-10}\left((i,j)\begin{pmatrix}9498000859&3129047733\\2039165603&9790033895\end{pmatrix}+(997805,60124)\right).$$

## Construction and checks

1. The [weight bound](proof.md) requires maximum row weight at least 27. We use all nonzero six-bit columns of weights one through four plus the all-ones label. The two families of 480 zero-sum triples have no common support.
2. [Symmetric matching](scripts/search/pair.py) exchanges the upper and lower three bits. Ten seeds with 1,800 permutations each gave 2,359,296 commuting orientations. Among the 2,976 matchings reaching the observed minimum of 961 weight-three errors, the best recovery covered 3,880 doubles.
3. [Patch screening](scripts/search/patches.py) takes the nearest 29 sites to each sampled center, including tie choices. Bit counts excluded squared diameter 16 on all 12 patches. The [SAT check](scripts/search/allsites.py) at 19 found no solution over 348 placements of the singleton for this column set. At 21 we kept [three configurations](scripts/search/shapes.json) with [solutions](scripts/search/assign57.py) for three orders of the labels.
4. [Constrained matching](scripts/search/match.py) used seeds 573300 through 573317 with 1,350,000 samples each. Solving 36 binary equations for 28 orientations gave 94,403 commuting matchings. We kept 180 starts. [Mixed exchanges](scripts/search/mixed.py) swap two, three or four disjoint pairs. The label differences agree on one side and sum to zero on the other, preserving commutation. Five stages reached 3,897, 3,905, 3,910, 3,912 and 3,912 correctable doubles.
5. [Further exchanges](scripts/search/expand.py) from four leading states and then three distinct leaders gave no increase. The selected path began at seed 573316, zero-based sample 476167, orientation word 70432606. Its 104 two-pair, 152 three-pair and 29 four-pair moves changed $(L_3,L_4,B_2)$ from $(961,15217,3859)$ to $(960,15190,3912)$.

The [weight enumerators](data/spectra.json) come from the stabilizer spectrum. The [ten decoder tables](data/decoder-tables.json) use syndrome $H_X v+64 H_Z u$ for $X^u Z^v$, with row zero as the low bit on each side. Ties use lexicographic support order followed by X, Y, Z. Multiplying each recovery by all 4,096 stabilizers gives the successful errors. If $a_j$ is their count at weight $j$, then

$$P_{\rm fail}=1-\sum_{j=0}^{57}a_j(p/3)^j(1-p)^{57-j}.$$

## Reproduction

Run from this directory with assertions enabled. The first two commands use only the standard library. The default replay rebuilds the ten placements and checks the exchange paths alongside the independent checker. The full run recreates the starting assignments and repeats patch screening, matching and exchange rounds. Exploratory annealing runs outside the archived paths are omitted. Tested with Python 3.13.18, NumPy 2.4.6 and Numba 0.68.1. Full replay also needs python-sat. Plotting needs Matplotlib.

```sh
python -B scripts/check.py
python -B scripts/decoder.py
python -B scripts/search/replay.py
python -B scripts/search/replay.py --full
python -B figures/plot.py
```

The witnesses survived 2,100,000 trials per side. The [HiGHS certificate](evidence/submission-cert.json) and [SAT result](evidence/sat.json) confirm distance three on both sides. GPT-6 in Codex assisted with research, code and writing.
