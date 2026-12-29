# [[28,16,4]] bilayer CSS code

[中文](README.zh-CN.md) · [Collection](../../README.md) · [Analytic proof](proof.md) · [Double-error enumeration](lifting.md) · [Matrices and coordinates](evidence/submission.json) · [Search note](evidence/submission-note.md)

Feng-Yuan Kuang · Huazhong University of Science and Technology · [@fykuang02](https://github.com/fykuang02) · Solver

**Competition record**  PR [#19107](https://github.com/unitaryfoundation/qldpc-challenge/pull/19107) was merged. The [merged file](https://github.com/unitaryfoundation/qldpc-challenge/blob/f1ddc73544c746e9dcd3d929bdbfad9f2094bc9a/codes/28-16-4.json) and the [submitted file](https://github.com/unitaryfoundation/qldpc-challenge/blob/628323870a6e6a5d00d92db786ac85dc87cae63f/codes/28-16-4.json) match this archive. The [official listing](https://qecchallenge.com/codes/28-16-4.html) shows **g = 0.113** and r = 3.0001. The local bilayer geometric score is **0.112867069**.

**[CI passed](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52593244133).** The [receipt](evidence/official-receipt.json) records 4,254,000 fast RIS trials with no refutation. The verifier found no exact or WL match and classified the entry as advancing the bilayer CSS frontier in the weight-nine-and-above division.

This design encodes sixteen logical qubits in 28 physical qubits at distance four. It adds two logical qubits for two additional physical qubits compared with the [26-qubit design](../26-14-4/README.md). At the same physical length the [distance-three version](../28-18-3/README.md) encodes eighteen logical qubits.

![Two qubits per site at fourteen sites, both check matrices and two highlighted checks](figures/layout.png)

## Why must nine four-sets coincide?

For the previous length we could make the two families of zero-sum four-sets disjoint. Here each check matrix has 707 sets of four columns summing to zero, and **at least nine sets must occur on both sides**. Every overlap creates an extra YYYY logical. The smallest possible weight-four count is therefore $707+707+9=1423$.

The [analytic proof](proof.md) covers binary CSS codes with $n\le 28$, $k\ge 16$ and $d\ge 4$, including degenerate codes. These conditions force $n=28$, $k=16$, $d=4$ and check ranks six on both sides. We count physical representatives separately, ignoring global phase and excluding stabilizers.

| Quantity | Bound or forced value | Selected code |
|---|---:|---:|
| Maximum check weight | At least 14 | 14 |
| Total check weight | At least 152 | 152 |
| Weight-four logical count $L_4$ | At least 1,423 | 1,423 |
| Weight-five count $L_5$ at $L_4=1423$ | Exactly 2,400 | 2,400 |
| Correctable doubles at $L_4=1423$ under ideal readout | At most 2,684 of 3,402 | 2,684 |

The last bound uses [finite enumeration](lifting.md). We minimized the weight-four count first and then maximized the number of correctable doubles. Compared with the first pairing we removed 36 weight-four logicals, added 144 weight-five logicals and gained 75 correctable double errors. We make no unconditional claim of optimality for the weight-five count or the geometry.

Each side has four checks of weight twelve and two of weight fourteen. The zero-based X witness acts on 0, 15, 18, 24 and the Z witness on 0, 11, 19, 27. We ran one million surrogate trials per side. The challenge tool flagged a peer with twenty million trials. The [HiGHS certificate](evidence/submission-cert.json), the [independent SAT run](evidence/sat.json) and the column argument all give exact distance four on both sides.

## Choosing the pairing

In suitable row bases each column consists of one constant bit, a nonzero three-bit quotient label and two plane bits. We first imposed a common order-three symmetry. Of 110,481,408 candidates, 279,792 commuted and 6,768 had only nine shared four-sets. The first of these reached 351 distinct YY syndromes.

We then dropped this symmetry, reduced the incidence tables of the seven quotient labels to 15 representatives and completed the two low bits on each side using the equality conditions for the character sums. Among 121,923 normalized configurations, **302** reached 354 distinct YY syndromes, the conditional maximum. Configurations may include equivalent codes. For the chosen design, 333 YY syndromes occur once, eighteen twice and three three times.

## Layout comparison

| Design | $L_4$ | $L_5$ | Correctable doubles | Bridges / edges | Local score | Failure at $p=0.01$ |
|---|---:|---:|---:|---:|---:|---:|
| [Initial pairing](data/initial.json) | 1,459 | 2,256 | 2,609 | 15 / 171 | 0.054096051 | 0.94617546% |
| [First minimum at weight four](data/minimum.json) | 1,423 | 2,400 | 2,681 | 8 / 184 | 0.054096051 | 0.88477082% |
| [Maximum doubles at that minimum](data/connected.json) | 1,423 | 2,400 | 2,684 | 10 / 182 | 0.063487726 | 0.88221265% |
| [Fixed 14 sites](data/packed.json) | 1,423 | 2,400 | 2,684 | 0 / 222 | 0.112867069 | 0.88221265% |
| [Higher score](data/precision.json) | 1,423 | 2,400 | 2,684 | 0 / 235 | 0.112874721 | 0.88221265% |
| **[Selected](data/selected.json)** | **1,423** | **2,400** | **2,684** | **0 / 235** | **0.112867069** | **0.88221265%** |

We first tried lattice searches and continuous fitting from 24 single-layer and 204 bilayer starts. No single-layer trial met radius four. We then fixed fourteen sites on a triangular lattice with one qubit on each layer per site. Joining pairs farther apart than three gives two disjoint complete bipartite graphs, each with two vertices in one part and four in the other. A check must avoid containing both endpoints of any such long pair.

For each of the 302 pairings we enumerated assignments to these parts, requiring a basis of four weight-twelve and two weight-fourteen rows on each side. This yielded 7,139 assignments. We annealed within parts for 6,000 steps per assignment, took the best placement per configuration and tried all qubit swaps for the best six. Seed 294716 gave 235 nearest-neighbor edges across the twelve checks. Count edges separately per check, treating coincident qubits as one vertex. A bridge is an edge whose deletion disconnects that graph. The selected layout has all twelve graphs connected with no bridges and zero extra tree hops. Circuit fault tolerance remains untested.

### Why choose coordinates with a slightly lower score?

The last two designs share their checks and lattice indices. In the selected design map $(i,j)$ to $[i(999279,38414)+j(466372,884608)]/10^6$. This gives minimum nonzero spacing 1.000017077473 and maximum check diameter 3.000051233990. The bilayer score is $g=4kd^2/(4nr^4)$.

For the higher-scoring coordinates, five-decimal rounding reduces the minimum spacing to about 0.9999942, below the threshold. The selected coordinates give 1.0000184, 1.0000079 and 1.0000171 at four, five and six decimal places respectively. **Keep six decimals for connectivity checks.** Rounding can change which edges qualify as nearest neighbors even if the spacing remains valid.

## Decoding and reproduction

The [six recovery tables](data/recovery.json) assume perfect syndrome readout. For an error $X^u Z^v$ the index is $H_Xv+64H_Zu$, reading each part as a six-bit integer with row zero in the low bit. Entries contain X and Z masks. Choose a minimum-weight representative, breaking ties by lexicographic support order and then X, Y, Z.

Multiplying each of the 4,096 recovery operators by all 4,096 stabilizers enumerates every successfully corrected error once. Let $a_j$ denote the number of successes at weight $j$. The table gives rounded values of the exact sum for independent depolarizing noise, excluding gate and measurement errors.

$$P_{\rm fail}=1-\sum_{j=0}^{28}a_j(p/3)^j(1-p)^{28-j}.$$

Run from this directory with Python 3.10 or newer and assertions enabled. The first two commands use only the standard library.

```sh
python -B scripts/check.py
python -B scripts/decoder.py
python -B scripts/search/enumerate_css.py
python -B scripts/search/replay.py
python -B figures/plot.py
```

The [replay](scripts/search/replay.py) repeats the order-three search and full pairing enumeration, then reconstructs the six designs from their seeds. Add `--all-layouts` to rerun the final 7,139 assignments. The replay skips other exploratory starts. Tested with Python 3.13.18, NumPy 2.4.6 and Numba 0.68.1. The exploratory fits used SciPy 1.17.1. Plotting requires Matplotlib. GPT-6 in Codex assisted with research, code and writing.
