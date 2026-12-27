# Two [[26,16,3]] CSS codes and a tight bound of 180 weight-three logical Paulis

**Feng-Yuan Kuang** · Huazhong University of Science and Technology · [@fykuang02](https://github.com/fykuang02)

[Collection](../../README.md) · [中文](README.zh-CN.md) · [Proof](docs/proof.en.md) · [Decoder](decoder/README.md) · [Reproduction](docs/reproduce.md) · [25-qubit study](../25-15-3/README.md) · [Additional matrices](variants/README.md)

Both codes correct any single-qubit Pauli error and use five checks of each type. They use different column sets and pairings. The board entry is more compact. The alternative attains two bounds simultaneously.

1. Any binary CSS code with $n\le26,\ k\ge16,\ d\ge3$ has maximum check weight at least **12**, allowing degeneracy.
2. Under the additional constraint of maximum check weight 12, there are at least **180** weight-three logical Paulis up to global phase. The alternative has exactly 180.

## The QEC Challenge entry

[PR #17197](https://github.com/unitaryfoundation/qldpc-challenge/pull/17197) merged on 24 December 2026 at 18:32:38 UTC. On 27 December the [entry page](https://qecchallenge.com/codes/26-16-3.html) showed geometric efficiency **0.109**, maximum check diameter **3.7727** and $kd^2/n=5.53846$. The [index](https://qecchallenge.com/codes/_index.json) listed the CSS code as `exact` with both distances equal to three. See the [merged code](https://github.com/unitaryfoundation/qldpc-challenge/blob/eab53844367a569bcf0650ac54816b04f2a0ae6f/codes/26-16-3.json) and [solver certificate](evidence/official-cert.json).

Recomputing $4kd^2/(nr^4)$ from the [published coordinates](https://qecchallenge.com/codes/26-16-3.json) gives **0.1093526836**. The alternative occupies the same challenge parameter point. Its [MILP and SAT results](evidence/local-solvers.json) are local evidence. Only the board entry was submitted.

| Quantity | [Board entry](data/official.json) | [Alternative](data/alternate.json) |
|---|---:|---:|
| Maximum check weight | 12 | 12 |
| Weight-three XXX / YYY / ZZZ | 90 / 23 / 90 | 90 / 0 / 90 |
| Total weight-three logical Paulis | [203](data/official/weight3.csv) | [**180**](data/alternate/weight3.csv) |
| Syndromes reached through weight two | **992** | 981 |
| Correctable double errors out of 2,925 | **913** | 902 |
| Maximum check diameter | **3.772723** | 3.975895 |
| Recomputed single-layer geometric score | **0.109353** | 0.088656 |

![Two layouts on the same scale, highlighting a check and its farthest pair](figures/layout-comparison-en.png)

## Where 180 comes from

Each side needs 26 distinct nonzero five-bit columns. With maximum weight 12, the five omitted columns have at most one zero in each bit position, excluding any zero-sum triple among them. Inclusion-exclusion leaves 90 zero-sum triples per side. Every triple shared by both sides adds one all-Y logical Pauli. The alternative eliminates this intersection.

## After recovery

The number of undetected triples and the probability of block failure after recovery measure different events. Under independent depolarization, perfect syndrome readout and the [supplied recovery tables](decoder/README.md), summing the [integer spectra](evidence/spectrum.json) gives the following probabilities.

| Per-qubit error rate | Board entry | Alternative |
|---|---:|---:|
| 0.1% | 0.0220806% | 0.0221999% |
| 1% | 1.9752092% | 1.9847796% |
| 5% | 30.1776265% | 30.2652801% |

The board entry has strictly lower failure probability for $0<p<3/4$ with the supplied tables. This remains true for $0<p\le1/2$ with arbitrary minimum-weight tie breaking. [Section 5](docs/proof.en.md) proves both claims. We make no global claim about geometry, decoder performance or circuit-level noise.

## Use the data

From this directory, run the following with Python 3.10 or later. These commands use the standard library.

```sh
python scripts/check.py
python runs/compare.py
python decoder/decoder.py --variant official 132
python decoder/decoder.py --variant alternate 132
```

Syndrome 132 maps to `Y0` in the first table and `Y3 X4` in the second. The [official](data/official) and [alternative](data/alternate) data directories each contain the matrices, physical layout, 16 logical pairs and weight-three supports.

The research and exposition used GPT-6 in Codex. Cite the commit containing this directory and the [pinned QEC Challenge sources](docs/sources.md).
