# 13-qubit non-CSS stabilizer code

[中文说明](README.zh-CN.md) · [Collection](../../README.md) · [Board entry](evidence/submission.json) · [Original candidate](data/candidate.json) · [Seed](data/seed.json) · [Generators](data/generators.csv) · [Sites](data/sites.csv)

**PR [#18372](https://github.com/unitaryfoundation/qldpc-challenge/pull/18372) merged on 27 December 2026 at 06:53:53 UTC.** The [QEC Challenge entry](https://qecchallenge.com/codes/13-6-3.html) credits [@fykuang02](https://github.com/fykuang02) and displays **g = 0.115** and a maximum check diameter of **3.4641**. The [board index](https://qecchallenge.com/codes/_index.json) lists **d = 3** as `exact`.

Seven independent checks encode six logical qubits. The submission records the upper bound **d ≤ 3** witnessed by $X_3 Z_4 Z_{10}$. The independent local enumeration below also establishes **d = 3**. We retain the two original drafts, two intermediate constructions and the competition file separately.

| Variant | Maximum check weight | Recorded steps from seed | Evidence |
| --- | --- | --- | --- |
| Seed | 10 | 0 | [Local verifier report](evidence/verified-seed.json) |
| Search sample w9 | 9 | 1 | [Short screen](data/transform9.json) |
| Search sample w8 | 8 | 3 | [Short screen](data/transform8.json) |
| Board entry w7 | 7 | 10 | [Transform](data/transform7.json) · [Local verifier report](evidence/verified-candidate.json) |

## QEC Challenge record

The merged revision contains the [code](https://github.com/unitaryfoundation/qldpc-challenge/blob/62ef38d080e26981a6bae8fa13cb025fc41a8b00/codes/13-6-3.json), [solver certificate](https://github.com/unitaryfoundation/qldpc-challenge/blob/62ef38d080e26981a6bae8fa13cb025fc41a8b00/certs/13-6-3.json) and [research note](https://github.com/unitaryfoundation/qldpc-challenge/blob/62ef38d080e26981a6bae8fa13cb025fc41a8b00/notes/13-6-3.md).

The [submitted file](https://github.com/unitaryfoundation/qldpc-challenge/blob/e2659a1049b0fbdda73a11d1762982035e9a3173/codes/13-6-3.json) matches the [archived copy](evidence/submission.json). The ten-move construction has row weights 6, 6, 6, 6, 7, 7, 7, single-layer diameter 3.464105079 and a local geometric score of **0.115384154**. Only four of the 127 nonidentity stabilizers have weight at most six. They cannot generate a rank-seven group. Thus seven is the smallest possible maximum generator weight for this particular group.

The matrices, ordered coordinates and witness agree with the earlier draft. The submission records 1,000,000 Pauli RIS trials at seed 13067. [Enumeration of 741 lighter errors and a separate HiGHS check](evidence/crosscheck.json) excluded every logical Pauli below weight three. See the [solver certificate](evidence/submission-cert.json), [research note](evidence/submission-note.md) and [official verification run](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52069761589).

**Official verification passed.** The [receipt](evidence/official-receipt.json) records 3,984,000 fast trials with no refutation, no fingerprint or WL match and an advance on the single-layer stabilizer board at weight at most eight.

![Weight and logical error counts across four constructions, with the seven submitted generators](figures/check-weights.png)

With Matplotlib installed, run `python -B figures/plot.py` to [reproduce the figure](figures/plot.py).

## Exact local count

For each construction, the [check script](scripts/check.py) builds all 128 stabilizers and enumerates 39 single errors, 702 double errors and 7,722 triples, ignoring global phase. It keeps commuting errors outside the stabilizer group. None survive at weights one or two. At weight three, two errors have the same logical action exactly when their product belongs to the group. We count distinct actions by taking the lexicographically smallest element of each coset.

| Construction | Minimum nonidentity stabilizer weight | Physical logical triples | Distinct logical actions |
|---|---:|---:|---:|
| Seed | 4 | 122 | 100 |
| w9 | 4 | 102 | 94 |
| w8 | 5 | 78 | 77 |
| Board entry w7 | 6 | 78 | 77 |

For example, in w7 the product of $Z_0 X_7 Z_{11}$ and $Z_2 X_5 X_8$ is the first generator. These two errors act identically on the logical qubits.

## Reproduce

From this directory run `python -B scripts/check.py` with Python 3.10 or later. Only the standard library is required. The script reconstructs all four matrices, verifies the supplied witnesses and geometry, and compares the results with the two CSV files. Add `--write` to regenerate the CSV files. It also tests every Pauli of weight one, two and three.

All indices start at zero. In the generator table, the leftmost Pauli acts on qubit 0. Bit q in each integer mask selects qubit q. The two masks encode X and Z components, with Y present in both. Overall phases are ignored. The single-layer layout has minimum spacing 1.000001 and maximum check diameter about 3.464105079 for both the seed and candidate.

## Construction

Use seven rows of a binary symplectic matrix `(A | B)`. On qubits 0–7, rows 0 and 1 apply uniform X and Z. Rows 2–4 contain the low-bit-first columns of q and αq in A and B, using the polynomial basis of GF(8) with α³ = α + 1. On qubits 8–12, rows 3–6 contain the first four cyclic right shifts of `XZZXI`, starting at shift zero. Rows 3 and 4 are shared.

Every transform starts independently from this seed. For a move `[i,j,r,t]`, apply the local map `(x,z) → (z,x XOR z)` r times at i and t times at j, then apply CNOT from i to j. Sort the 127 nonzero row combinations by Pauli weight and then by integer combination mask. Greedily retain independent products. Bit h of each `basis` mask selects row h. The candidate has row weights 6, 6, 6, 6, 7, 7, 7.

The [dry-run summary](evidence/dry-run-summary.json) records a local QEC Challenge run on 2026-12-25 at revision `1f8598d67d6a78ddf030fe8e3f03f825f5dece06` with `--fast-trials 0`. Its novelty result refers to that snapshot. The candidate witness search used 20,000 trials. The local verifier found no lighter logical in a further 3,020 trials with seed 13068. The two intermediate samples have only 50-trial screens. All drafts credit `@fykuang02`, with GPT-6 and Codex recorded in the provenance.
