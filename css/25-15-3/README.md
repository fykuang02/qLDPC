# A [[25,15,3]] CSS code with 160 weight-three logical Paulis

[All codes](../../README.md) · [中文总览](../../README.zh-CN.md) · [Next code · 26-16-3](../26-16-3/README.md)

**Feng-Yuan Kuang** · Huazhong University of Science and Technology · [@fykuang02](https://github.com/fykuang02)

[中文说明](README.zh-CN.md) · [Proof](docs/proof.en.md) · [中文证明](proof.md) · [Code data](data/alternate.json) · [Decoder](decoder/lookup.csv) · [Reproduction](docs/reproduce.md)

We encode 15 logical qubits in 25 physical qubits using five X and five Z checks. Each check acts on 11 qubits. **Two bounds are tight.**

1. Among binary CSS codes with $n\le25$, $k\ge15$ and $d\ge3$, the smallest possible maximum check weight is **11**.
2. Within that class, if every check has weight at most 11, at least **160** weight-three Pauli errors commute with all checks and act nontrivially on the encoded state. Our [variant](data/alternate.json) attains this minimum.

We count physical Pauli operators up to global phase. At weight three they also have distinct logical actions. The [proof](docs/proof.en.md) covers degenerate CSS codes and does not assume the rotational symmetry used to find the example.

## What changed from our QEC Challenge entry?

**[PR #16832](https://github.com/unitaryfoundation/qldpc-challenge/pull/16832) merged on December 24, 2026.** The [official QEC Challenge entry 25-15-3](https://qecchallenge.com/codes/25-15-3.html) now uses the [compact layout](data/compact.json). On December 25 the board showed **$g=0.0996$**, $r=3.837$ and exact distance three. The [published coordinates](https://qecchallenge.com/codes/25-15-3.json) give $g=0.0996490171$ at higher precision, a 1.97% increase over [our original submission #16747](https://github.com/unitaryfoundation/qldpc-challenge/pull/16747).

The [merged update](https://github.com/unitaryfoundation/qldpc-challenge/blob/fb485bed9a0488d89229039c08444917704fdb77/codes/25-15-3.json) changed only site positions in the code data. **The variant presented here is a different code.** It keeps the X checks and pairs ten of their columns with different Z labels. The challenge's distance certificate applies to the baseline in both layouts. We give a separate proof and [local solver results](evidence/local-solvers.json) for the variant.

| Quantity | Original #16747 | On the board #16832 | Variant |
|---|---:|---:|---:|
| Maximum check weight | 11 | 11 | 11 |
| Weight-three XXX / YYY / ZZZ logicals | 80 / 15 / 80 | 80 / 15 / 80 | **80 / 0 / 80** |
| Syndromes reached at weight at most two | 944 | 944 | **964** |
| Correctable weight-two errors out of 2,700 | 868 | 868 | **888** |
| Largest check diameter | 3.855744 | **3.837030** | 3.842590 |
| Single-layer geometric score | 0.097728 | **0.099649** | 0.099074 |

![Three equal-scale layouts. The highlighted points belong to a maximum-diameter Z check in each layout.](figures/layout-comparison-en.png)

The compact layout gives the smallest diameter among these three examples. Its minimum site spacing exceeds one by only $2.32\times10^{-9}$. Use the full [coordinates](data/compact.json) for calculations.

## Why 160?

Each check matrix must use the 25 distinct five-bit columns of weights one, two and three. Each side contains exactly 80 triples of positions whose column XOR is zero. They give the 80 pure Z and 80 pure X logicals. Every triple shared by the two sides contributes one additional YYY logical. The baseline shares 15 triples. **Our pairing makes the two triple sets disjoint.**

Use the five-bit labels in increasing order for $H_X$, least significant bit first. For $H_Z$, apply a permutation $P$ specified on the five orbits of left rotation $R$ by

$$
(P(1),P(3),P(5),P(7),P(11))=(6,2,5,14,11),\qquad P(Rx)=R P(x).
$$

For example, the X logical on sites 7, 17 and 20 has zero syndrome because the Z labels are 17, 7 and 22, whose XOR vanishes. No stabilizer has this weight. All 160 supports are in [weight3.csv](data/weight3.csv).

## What improves after decoding?

Assume independent depolarizing noise, perfect syndrome measurements and joint minimum-weight Pauli recovery. At a physical error probability of 1%, the exact block failure probability for our fixed tie rule falls from **1.81028% to 1.79270%**. The [analysis](docs/proof.en.md) proves a strict advantage over the baseline throughout $0<p\le1/2$, even if the two decoders resolve ties differently.

The drop from 175 to 160 is an 8.57% reduction in the count of minimum-weight logical Paulis. The small-noise quadratic coefficient of block failure decreases by 1.09%. These metrics answer different questions. Our optimality statements concern check weight and the logical count. We do not claim optimal decoding performance, a globally minimal diameter or a circuit-level advantage.

## Reproduce the result

Use Python 3.10 or later with its standard library. From the collection root, enter this code's directory first.

```sh
cd css/25-15-3
python scripts/check.py
python decoder/decoder.py 193
```

`check.py` reconstructs the matrices and 15 logical pairs, checks the error counts and geometry, and runs the decoder tests. `decoder.py` looks up syndrome 193 and returns `Y0`.

| Files | Contents |
|---|---|
| [X matrix](data/HX.csv) · [Z matrix](data/HZ.csv) · [Sites](data/sites.csv) | Two headerless 5 × 25 binary matrices and the column labels and coordinates |
| [Logical pairs](data/logical_pairs.csv) · [Weight-three logicals](data/weight3.csv) | One symplectic basis and all minimum-weight logical Paulis |
| [Decoder](decoder/decoder.py) · [Table](decoder/lookup.csv) | A joint minimum-weight correction for each of the 1,024 syndromes |
| [Spectrum](evidence/spectrum.json) · [Bound](evidence/uniform-bound.json) · [Geometry](evidence/geometry.json) | Full weight counts, rational endpoint bound and exact squared lengths |
| [Search report](docs/reproduce.md) · [Sources](docs/sources.md) | Exhaustive pairing search, numerical layout replay and data provenance |

## Citation

Feng-Yuan Kuang, *A binary [[25,15,3]] CSS code with optimal check weight and 160 weight-three logical Paulis*, 2026. The data, figures and software in this directory come from [the original repository at `7f19fa3`](https://github.com/fykuang02/css-25-15-3/tree/7f19fa3c389696756b65bb2234cebebf82cd96b0). See [CITATION.cff](CITATION.cff).

The baseline is [QEC Challenge, Unitary Foundation](https://github.com/unitaryfoundation/qldpc-challenge), [`codes/25-15-3.json` @ `176c34a`](https://github.com/unitaryfoundation/qldpc-challenge/blob/176c34a47f79066baee0bd9546ad041ffe96b886/codes/25-15-3.json). The research and exposition used GPT-6 in Codex. [Attribution and scope](docs/sources.md).
