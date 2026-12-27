# Reproducing the construction and comparison

[English overview](../README.md) · [中文说明](../README.zh-CN.md) · [Proof](proof.en.md) · [Data sources](sources.md)

From the collection root, run `cd css/25-15-3` once. Use this directory for the commands below. The algebra, syndrome table, spectrum, integer geometry check and permutation search require Python 3.10 or later and only its standard library. Leave assertions enabled. The numerical layout search and figure rendering are optional.

## 1. Verify the released files

```sh
python scripts/check.py
```

The check derives both codes from the orbit maps, verifies commutation and the listed logical witnesses, and compares the derived files against the release. It independently runs [three decoder tests](../decoder/test_decoder.py). The largest enumerations are the 64,876 Pauli errors of weights zero through three and the 1,048,576 correctable errors per decoder across all weights. The latter set consists of the 1,024 chosen recoveries multiplied by the 1,024 stabilizers.

The canonical input files are [original.json](../data/original.json), [compact.json](../data/compact.json) and [alternate.json](../data/alternate.json). The variant is `alternate.json`. Qubit indices are zero-based. Rows and columns of [HX.csv](../data/HX.csv) and [HZ.csv](../data/HZ.csv) are in check and physical-qubit order. These two CSVs contain no header. Label bit zero is row zero. [sites.csv](../data/sites.csv) joins the labels and positions.

[logical_pairs.csv](../data/logical_pairs.csv) gives one choice of 15 logical X/Z pairs for the variant. We greedily extend the two independent stabilizer bases with pure weight-three logicals in increasing support order, then use binary elimination on the overlap matrix to dualize the Z representatives. The X of pair $i$ anticommutes only with the Z of pair $i$ among the paired Z representatives. The Z representatives after elimination need not have minimum weight. Each mask is an integer with bit $q$ set for physical site $q$.

The regeneration commands below overwrite the corresponding derived files.

```sh
python decoder/decoder.py --build
python scripts/check.py --write
```

## 2. Use the decoder

```sh
python decoder/decoder.py 193
python decoder/decoder.py --bits 1000001100
```

Both commands give `Y0`. Syndrome bits are ordered X0 through X4, then Z0 through Z4, **least significant bit first**. A measurement of −1 sets the corresponding bit. X checks read the Z component of the error. Z checks read its X component. A Y contributes to both. Ties are broken first by the ordered support tuple and then by the Pauli letters X, Y, Z in that order.

For example, `Y0 Z1` and `X0 Z2` both give syndrome 195. The table selects `Y0 Z1`. If the true error was `X0 Z2`, recovery leaves the nontrivial logical `Z0 Z1 Z2`. See the [full table](../decoder/lookup.csv) and [Chinese usage guide](../decoder/README.md).

The spectrum file uses `submitted` for the baseline, including its compact layout, and `alternate` for the variant. Arrays are indexed by weight. For each weight $j$, the entry `failed_by_weight[j]` counts physical errors that fail after the specified recovery. Its contribution to block failure is that count times $(p/3)^j(1-p)^{25-j}$. The reported probabilities are evaluated using rational arithmetic before conversion to floating point.

## 3. Reproduce the search over pairings

```sh
python scripts/orbits.py
python scripts/rank.py
```

The first script considers all $5!\,5^5=375{,}000$ permutations commuting with the five-bit rotation. It counts 13,900 commuting CSS pairs and 7,440 with no shared zero-sum triple. The second script computes syndrome coverage $B$ twice for every one of these 7,440 cases and regenerates [rank.json](../evidence/rank.json). The `best_maps` field maximizes $B$ **before geometric constraints**.

Our variant is among the 12 disjoint pairings that differ from the baseline at just ten positions, the minimum in this rotation family. It has $B=964$ and a feasible single-layer layout. The unrestricted search within the disjoint rotation family also found 600 pairings with $B=968$ and 200 with $B=973$. We tested placement for a sample of six and sixteen of these pairings, respectively. The smallest diameters found in those exploratory runs were approximately 4.0254 and 4.0852, both above four. This is insufficient to rule out feasible placements. We make no optimality claim about $B$.

## 4. Verify or replay the geometry

The included [geometry report](../evidence/geometry.json) uses integer coordinates in units of $10^{-9}$. Each triple is a squared integer distance followed by the two attaining qubit indices. Divide its first element by $10^{18}$ before taking the square root. The script checks all 300 distances and every pair belonging to a common generator. The constraints are minimum site spacing at least one and maximum check diameter $r$ at most four. The single-layer score is $4kd^2/(nr^4)$.

To repeat the stochastic optimization, install NumPy and SciPy in a separate environment. The replay was tested using Python 3.14.0, NumPy 2.4.3 and SciPy 1.17.1.

```sh
python scripts/optimize_layout.py compact
python scripts/optimize_layout.py alternate
```

Both searches start at the baseline coordinates. The compact search uses seed 884 for 5,902 proposals. The variant uses 3,500 proposals with seed 101, followed by 6,500 with seed 442. Site swaps and perturbations are followed by L-BFGS-B minimization of constraint violations. SLSQP refines promising placements under the exact pairwise spacing and diameter constraints. The script writes its trial coordinates to `runs/` and compares them against the released data. Numerical library versions may change the search path. The deterministic geometry checks require no optimizer. [Figure instructions](../figures/README.md) are separate.

## 5. Optional solver cross-check

The [recorded local runs](../evidence/local-solvers.json) used the [QEC Challenge verification software](https://github.com/fykuang02/qldpc-challenge/tree/04a2832082509985570158c31eb4c922bf11e11a) with its research and certification dependencies. From that checkout, pass the absolute path to [the variant](../data/alternate.json) in `css/25-15-3/data/alternate.json` as the input to `python verify/certify.py` and `python verify/sat_certify.py`. Both sides should exclude weights below three. The two weight-three witnesses finish the distance proof. No GitHub account or solver is required to run the core checks above.
