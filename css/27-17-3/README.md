# [[27,17,3]] single-layer CSS code

[中文](README.zh-CN.md) · [Collection](../../README.md) · [Construction and proof](note.md) · [Selected JSON](data/candidate.json) · [Additional matrices](variants/README.md) · [Layout replay](layout/README.md) · [Challenge JSON](evidence/submission.json)

**Merged in [#18371](https://github.com/unitaryfoundation/qldpc-challenge/pull/18371) on 27 December 2026.** Feng-Yuan Kuang ([@fykuang02](https://github.com/fykuang02)) selected the [candidate](data/candidate.json) with 230 weight-three logical Paulis. The [official entry](https://qecchallenge.com/codes/27-17-3.html) shows **g = 0.105** and a check diameter of 3.8362. The recorded coordinates give g = 0.104656390 before display rounding. The JSON records witness-based upper bounds. The mathematical argument is in the [note](note.md).

[Local distance checks by MILP and SAT](evidence/local-solvers.json) give exact distance three on both sides.

The [submitted file](https://github.com/unitaryfoundation/qldpc-challenge/blob/0ca43ef02667d2c2b3642d8f4990c5445e5c8a29/codes/27-17-3.json) and [archived copy](evidence/submission.json) have the same contents. Compared with the research input the challenge CLI updated the name and provenance and omitted the redundant interaction radius. The check matrices, ordered coordinates and distance witnesses agree. See the [solver certificate](https://github.com/unitaryfoundation/qldpc-challenge/blob/0ca43ef02667d2c2b3642d8f4990c5445e5c8a29/certs/27-17-3.json) and [research note](https://github.com/unitaryfoundation/qldpc-challenge/blob/0ca43ef02667d2c2b3642d8f4990c5445e5c8a29/notes/27-17-3.md).

**Official checks passed.** On 27 December both [PR checks](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52066571223) and [verification](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52066571237) succeeded. The [original receipt](evidence/official-receipt.json) records [[27,17,3]], a structural pass and 4,236,000 fast trials with no refutation. It found no exact or WL match and classified the point as advancing the single-layer 2D frontier. The PR merged at 06:20:43 UTC on 27 December 2026. The [board index](https://qecchallenge.com/codes/_index.json) lists exact distance 3.

![Single-layer layout and check supports for 27 sites. Five colors identify the exchanged column pairs.](figures/layout-matrices.png)

The solid segment connects the closest sites. The dashed segment spans the largest check diameter. For example, columns 4 and 23 exchange labels 21 and 7. With Matplotlib installed, run `python -B figures/plot.py` here to [regenerate the figure](figures/plot.py).

## Three designs

Each design uses five X and five Z checks. All have at most 13 sites per check. The comparison uses the exact site order of each JSON and one deterministic decoder.

| Design | Max check diameter | Weight-three logical Paulis | B | Successful weight-two errors | Failure at p = 0.01 |
| --- | --- | --- | --- | --- | --- |
| [Candidate](data/candidate.json) | 3.836237421 | 230 | 1,010 | 928 / 3,159 | 0.02172502643548 |
| [Tight](data/tight.json) | 3.835884338 | 235 | 1,010 | 928 / 3,159 | 0.02172502643548 |
| [Initial](data/initial.json) | 3.836240679 | 225 | 993 | 911 / 3,159 | 0.02187145356157 |

B counts distinct syndromes reached by errors of weight at most two. Weight-three logical counts ignore overall phase and count individual Pauli operators outside the stabilizer group.

* **Tight** has the smallest diameter. Both it and the candidate have 100 XXX and 100 ZZZ logical operators of weight three. The candidate has 30 YYY operators, five fewer than Tight. Their success counts agree through weight 11. At weight 12 the candidate corrects 31 additional errors.
* **Initial** has the fewest weight-three logical operators, with 101 XXX, 23 YYY and 101 ZZZ. It corrects 17 fewer weight-two errors. Both other designs have strictly lower failure probability for every 0 < p < 0.75 under the model below.

## Reproduce and decode

Run `python -B scripts/check.py` from this directory with Python 3.10 or later. Only the standard library is needed. It checks the three input hashes, reconstructs the column labels and measures the layouts, and recomputes the [integer spectra](evidence/failure_by_weight.csv), [comparison results](evidence/performance.json) and all three tables. Add `--write` to regenerate the five derived files. This performance calculation is independent of the challenge verification process.

Choose the matching correction table for [Candidate](decoder/lookup_candidate.csv), [Tight](decoder/lookup_tight.csv) or [Initial](decoder/lookup_initial.csv). Bits 0–4 are the five X-check outcomes and bits 5–9 are the Z-check outcomes in file order. A −1 outcome is one. Qubit numbers start at zero. The two bit masks give X and Z components, with both bits set for Y. Syndrome 66 selects Y0 for the candidate and Y1 for Initial.

With perfect measurements, minimize Pauli weight, then the ascending tuple of occupied qubits, then the string of letters with X < Y < Z. Count Y once. Multiplying every selected correction by all 1,024 stabilizers gives all 1,048,576 successful errors per design.

## Exact failure comparison

Each qubit independently experiences X, Y or Z with probability p/3 each. For a pair A, B, let dᵥ be the number of successes for A minus those for B at weight v. The difference in failure probabilities, B minus A, is the sum over v of dᵥ (p/3)ᵛ (1−p)²⁷⁻ᵛ. Expanding 1−p as (1−4p/3) + p/3 gives the integer coefficients stored in `comparisons` for the basis (p/3)ʲ (1−4p/3)²⁷⁻ʲ.

For each comparison with Initial, all nonzero coefficients are positive. For Candidate versus Tight there is exactly one sign change. Substituting t = p/(3−4p) and removing the positive common factor gives a polynomial with exactly one positive root by Descartes’ rule and the endpoint signs. Integer bisection places the crossing in (0.46393042156925023, 0.46393042156925024). For 0 < p < 0.75 the candidate has lower failure below the crossing and Tight above it. All three agree at p = 0 and p = 0.75. At p = 0.01 the candidate’s advantage is only about 5.00 × 10⁻²⁹. The table rounds the two probabilities to the same value.
