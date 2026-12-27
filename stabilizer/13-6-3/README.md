# 13-qubit non-CSS stabilizer code

[中文说明](README.zh-CN.md) · [Candidate](data/candidate.json) · [Seed](data/seed.json) · [Generators](data/generators.csv) · [Sites](data/sites.csv)

**Local research candidate, not submitted.** The seven independent checks encode six logical qubits. A weight-three logical operator $X_3 Z_4 Z_{10}$ witnesses **d ≤ 3**. An independent local enumeration below proves **d = 3**. The archived witness-based reports are unchanged. The original draft files retain the QEC Challenge metadata field `origin` set to `submission`. It records how the drafts were assembled.

| Variant | Maximum check weight | Recorded steps from seed | Evidence |
| --- | --- | --- | --- |
| Seed | 10 | 0 | [Local verifier report](evidence/verified-seed.json) |
| Search sample w9 | 9 | 1 | [Short screen](data/transform9.json) |
| Search sample w8 | 8 | 3 | [Short screen](data/transform8.json) |
| Candidate w7 | 7 | 10 | [Transform](data/transform7.json) · [Local verifier report](evidence/verified-candidate.json) |

## Exact local count

For each construction, the [check script](scripts/check.py) builds all 128 stabilizers and enumerates 39 single errors, 702 double errors and 7,722 triples, ignoring global phase. It keeps commuting errors outside the stabilizer group. None survive at weights one or two. At weight three, two errors have the same logical action exactly when their product belongs to the group. We count distinct actions by taking the lexicographically smallest element of each coset.

| Construction | Minimum nonidentity stabilizer weight | Physical logical triples | Distinct logical actions |
|---|---:|---:|---:|
| Seed | 4 | 122 | 100 |
| w9 | 4 | 102 | 94 |
| w8 | 5 | 78 | 77 |
| Candidate w7 | 6 | 78 | 77 |

For example, in w7 the product of $Z_0 X_7 Z_{11}$ and $Z_2 X_5 X_8$ is the first generator. These two errors act identically on the logical qubits.

## Reproduce

From this directory run `python -B scripts/check.py` with Python 3.10 or later. Only the standard library is required. The script reconstructs all four matrices, verifies the supplied witnesses and geometry, and compares the results with the two CSV files. Add `--write` to regenerate the CSV files. It also tests every Pauli of weight one, two and three.

All indices start at zero. In the generator table, the leftmost Pauli acts on qubit 0. Bit q in each integer mask selects qubit q. The two masks encode X and Z components, with Y present in both. Overall phases are ignored. The single-layer layout has minimum spacing 1.000001 and maximum check diameter about 3.464105079 for both the seed and candidate.

## Construction

Use seven rows of a binary symplectic matrix `(A | B)`. On qubits 0–7, rows 0 and 1 apply uniform X and Z. Rows 2–4 contain the low-bit-first columns of q and αq in A and B, using the polynomial basis of GF(8) with α³ = α + 1. On qubits 8–12, rows 3–6 contain the first four cyclic right shifts of `XZZXI`, starting at shift zero. Rows 3 and 4 are shared.

Every transform starts independently from this seed. For a move `[i,j,r,t]`, apply the local map `(x,z) → (z,x XOR z)` r times at i and t times at j, then apply CNOT from i to j. Sort the 127 nonzero row combinations by Pauli weight and then by integer combination mask. Greedily retain independent products. Bit h of each `basis` mask selects row h. The candidate has row weights 6, 6, 6, 6, 7, 7, 7.

The [dry-run summary](evidence/dry-run-summary.json) records a local QEC Challenge run on 2026-12-25 at revision `1f8598d67d6a78ddf030fe8e3f03f825f5dece06` with `--fast-trials 0`. Its novelty result refers to that snapshot. The candidate witness search used 20,000 trials. The local verifier found no lighter logical in a further 3,020 trials with seed 13068. The two intermediate samples have only 50-trial screens. All drafts credit `@fykuang02`, with GPT-6 and Codex recorded in the provenance.
