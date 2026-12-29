# qLDPC

**Small quantum codes, planar layouts and decoding** · [中文首页](README.zh-CN.md)

Feng-Yuan Kuang · Huazhong University of Science and Technology · [@fykuang02](https://github.com/fykuang02)

This collection asks how much we can encode with a small number of checks, and what changes when we optimize the layout or the decoder. Our distance-three CSS codes use five X and five Z checks. The distance-four [[20,8,4]], [[22,10,4]], [[24,12,4]] and [[26,14,4]] codes use six of each. The separate 13-qubit study uses general stabilizers.

## Code index

Follow a length to find the matrices, coordinates, evidence and reproduction instructions. Board scores use QEC Challenge display precision. The latest additions were checked on 30 December 2026. All other scores in this repository are local calculations unless explicitly identified as board records.

| Study | Maximum check weight | Weight-three logical Paulis | QEC Challenge record |
|---|---:|---|---|
| [17 physical, 7 logical](css/17-7-3/README.md) | 7 | **36** in all five designs | [#18593](https://github.com/unitaryfoundation/qldpc-challenge/pull/18593) · [CI passed](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52283549448) · [g = 0.183](https://qecchallenge.com/codes/17-7-3.html) |
| [18 physical, 8 logical](css/18-8-3/README.md) | 7 | **56** in all six designs | [#18579](https://github.com/unitaryfoundation/qldpc-challenge/pull/18579) · [CI passed](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52264868471) · [g = 0.198](https://qecchallenge.com/codes/18-8-3-c.html) |
| [19 physical, 9 logical](css/19-9-3/README.md) | 8 | **62** in all three designs | [#18568](https://github.com/unitaryfoundation/qldpc-challenge/pull/18568) · [CI passed](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52257607739) · [g = 0.118](https://qecchallenge.com/codes/19-9-3-d.html) |
| [20 physical, 8 logical, distance 4](css/20-8-4/README.md) | 8 | **0**, with a minimum of **330** at weight four | [#18604](https://github.com/unitaryfoundation/qldpc-challenge/pull/18604) · [CI passed](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52289928988) · [g = 0.151](https://qecchallenge.com/codes/20-8-4-c.html) |
| [20 physical, 10 logical](css/20-10-3/README.md) | 8 | **80** in all three designs | [#18452](https://github.com/unitaryfoundation/qldpc-challenge/pull/18452) · [CI passed](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52164396355) · [g = 0.106](https://qecchallenge.com/codes/20-10-3-c.html) |
| [21 physical, 11 logical](css/21-11-3/README.md) | 9 | **88** in all three designs | [#18442](https://github.com/unitaryfoundation/qldpc-challenge/pull/18442) · [CI passed](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52157086618) · [g = 0.112](https://qecchallenge.com/codes/21-11-3.html) |
| [22 physical, 10 logical, distance 4](css/22-10-4/README.md) | 10 | **0**, with a minimum of **504** at weight four | [#19038](https://github.com/unitaryfoundation/qldpc-challenge/pull/19038) · [CI passed](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52562170017) · [g = 0.172](https://qecchallenge.com/codes/22-10-4.html) |
| [22 physical, 12 logical](css/22-12-3/README.md) | 10 | **100** in all three designs | [#18430](https://github.com/unitaryfoundation/qldpc-challenge/pull/18430) · [CI passed](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52149490159) · [g = 0.116](https://qecchallenge.com/codes/22-12-3-b.html) |
| [23 physical, 13 logical](css/23-13-3/README.md) | 10 | **122** in all three designs | [#18416](https://github.com/unitaryfoundation/qldpc-challenge/pull/18416) · [CI passed](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52134927428) · [g = 0.12](https://qecchallenge.com/codes/23-13-3-b.html) |
| [24 physical, 12 logical, distance 4](css/24-12-4/README.md) | 10 | **0**, with a minimum of **732** at weight four | [#19059](https://github.com/unitaryfoundation/qldpc-challenge/pull/19059) · [CI passed](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52575470361) · [g = 0.125](https://qecchallenge.com/codes/24-12-4-c.html) |
| [24 physical, 14 logical](css/24-14-3/README.md) | 11 | **136** in all three designs | [#18424](https://github.com/unitaryfoundation/qldpc-challenge/pull/18424) · [CI passed](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52142183367) · [g = 0.124](https://qecchallenge.com/codes/24-14-3-b.html) |
| [25 physical, 15 logical](css/25-15-3/README.md) | 11 | 175 on board · **160** alternative | [g = 0.0996](https://qecchallenge.com/codes/25-15-3.html) · [#16747](https://github.com/unitaryfoundation/qldpc-challenge/pull/16747) · [layout #16832](https://github.com/unitaryfoundation/qldpc-challenge/pull/16832) |
| [26 physical, 14 logical, distance 4](css/26-14-4/README.md) | 12 | **0**, with a minimum of **1,030** at weight four | [#19078](https://github.com/unitaryfoundation/qldpc-challenge/pull/19078) · [CI passed](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52583200591) · [g = 0.106](https://qecchallenge.com/codes/26-14-4.html) |
| [26 physical, 16 logical](css/26-16-3/README.md) | 12 | 203 on board · **180** alternative | [g = 0.109](https://qecchallenge.com/codes/26-16-3.html) · [#17197](https://github.com/unitaryfoundation/qldpc-challenge/pull/17197) |
| [27 physical, 17 logical](css/27-17-3/README.md) | 13 | 230 selected · 235 tight · 225 initial | [#18371](https://github.com/unitaryfoundation/qldpc-challenge/pull/18371) · [g = 0.105](https://qecchallenge.com/codes/27-17-3.html) |
| [28 physical, 18 logical](css/28-18-3/README.md) | 14 | 270 | [#18373](https://github.com/unitaryfoundation/qldpc-challenge/pull/18373) · [g = 0.0913](https://qecchallenge.com/codes/28-18-3.html) · [CI passed](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52070279155) |
| [29 physical, 19 logical](css/29-19-3/README.md) | 15 | 330 initial · **258** selected bilayer | [#18407](https://github.com/unitaryfoundation/qldpc-challenge/pull/18407) · [CI passed](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52123050917) · [g = 0.0858](https://qecchallenge.com/codes/29-19-3.html) |
| [30 physical, 20 logical](css/30-20-3/README.md) | 15 | 392 initial · **280** selected and connected | [#18412](https://github.com/unitaryfoundation/qldpc-challenge/pull/18412) · [CI passed](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52128003954) · [g = 0.0838](https://qecchallenge.com/codes/30-20-3.html) |
| [13 physical, 6 logical](stabilizer/13-6-3/README.md) | 10 → 7 | 122 seed · 78 on board, 77 classes | [#18372](https://github.com/unitaryfoundation/qldpc-challenge/pull/18372) · [g = 0.115](https://qecchallenge.com/codes/13-6-3.html) · [CI passed](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52069761589) |

### What is optimal?

The [distance-four proof](css/20-8-4/proof.md) covers binary CSS codes with at most 20 physical qubits, at least eight logical qubits and distance at least four, including degenerate codes. The minimum maximum check weight is **8**. At that cap the minimum number of weight-four logical Paulis is **330**. The [competition design](css/20-8-4/README.md) attains both bounds and corrects **1,392** of 1,710 doubles under ideal syndrome readout and minimum-weight recovery.

The [22-qubit proof](css/22-10-4/proof.md) covers binary CSS codes with at most 22 physical qubits, at least ten logical qubits and distance at least four, including degenerate codes. Our [selected design](css/22-10-4/README.md) attains three lower bounds. Its maximum check weight is **10**, its total check weight is **108** and it has **504** physical weight-four logical Paulis. Any minimum-weight recovery corrects **1,679** of 2,079 doubles under ideal syndrome readout.

The [24-qubit proof](css/24-12-4/proof.md) covers binary CSS codes with at most 24 physical qubits, at least twelve logical qubits and distance at least four, including degenerate codes. The [selected design](css/24-12-4/README.md) attains the minimum maximum check weight **10**, total check weight **120** and weight-four logical count **732**. Under ideal syndrome readout, minimum-weight recovery corrects the maximum **1,994 of 2,484** doubles. All twelve checks are connected by nearest-neighbor edges.

The [26-qubit proof](css/26-14-4/proof.md) covers binary CSS codes with at most 26 physical qubits, at least fourteen logical qubits and distance at least four, including degenerate codes. The [bilayer design](css/26-14-4/README.md) attains the minimum maximum check weight **12**, total check weight **140** and weight-four logical count **1,030**. At that weight-four minimum, it also reaches the smallest possible weight-five count of **1,640**. Minimum-weight recovery corrects the maximum **2,337 of 2,925** doubles under perfect readout.

The [17-qubit](css/17-7-3/proof.md), [18-qubit](css/18-8-3/proof.md), [19-qubit](css/19-9-3/proof.md), [20-qubit distance-three](css/20-10-3/proof.md), [21-qubit](css/21-11-3/proof.md), [22-qubit](css/22-12-3/proof.md), [23-qubit](css/23-13-3/evidence/submission-note.md), [24-qubit](css/24-14-3/evidence/submission-note.md), [25-qubit](css/25-15-3/docs/proof.en.md), [26-qubit](css/26-16-3/docs/proof.en.md), [27-qubit](css/27-17-3/note.md), [28-qubit](css/28-18-3/evidence/submission-note.md), [29-qubit](css/29-19-3/evidence/submission-note.md) and [30-qubit](css/30-20-3/evidence/submission-note.md) arguments prove tight bounds on maximum check weight. Each bound applies to binary CSS codes with distance at least three, at most the stated physical length and at least the stated logical dimension, including degenerate codes. Under the corresponding check cap, **36, 56, 62, 80, 88, 100, 122, 136, 160, 180 and 280** are also sharp lower bounds on the number of weight-three logical Paulis at 17, 18, 19, 20, 21, 22, 23, 24, 25, 26 and 30 qubits, respectively. We count physical Paulis up to global phase, excluding stabilizers.

At [17 qubits](css/17-7-3/README.md), the competition design and a wider alternative both minimize logical quadruples at **228** given check weight seven and 36 logical triples. The competition design recovers **710** doubles, the maximum for connected checks of diameter at most three lattice units on the two-hole hexagon. With more space the alternative reaches the algebraic maximum of **713** under the same weight and triple constraints.

At [18 qubits](css/18-8-3/README.md), with maximum check weight seven and 56 logical triples, two different designs achieve the minimum of **278** logical quadruples and the maximum of **688** recoverable doubles. On a radius-two triangular hexagon with one site removed, the competition entry minimizes logical quadruples at **288** among connected checks of diameter at most three lattice units under the same conditions.

At [19 qubits](css/19-9-3/README.md), maximum check weight eight and 62 logical triples imply at least **358** weight-four logical Paulis. Both connected designs meet the bound. The selected version corrects 759 double errors. The alternative corrects 755 with 14 fewer bridges across its check graphs.

At [20 qubits](css/20-10-3/README.md), imposing maximum check weight eight and 80 weight-three logical Paulis forces at least **451** weight-four logical Paulis. Two connected designs attain this bound and correct 761 and 757 double errors. Under ideal syndrome readout and the specified recovery tables, the selected version beats both alternatives throughout the depolarizing interval $0<p<3/4$.

The three [21-qubit designs](css/21-11-3/README.md) have the same geometric score. The selected code improves double-error recovery from 797 to 826 and connects all ten checks at nearest-neighbor spacing. The alternative reduces the number of bridges in the ten check graphs from 38 to 24 at a cost of ten recoverable double errors.

At 22 qubits, attaining maximum check weight ten and 100 weight-three logical Paulis forces at least **685** weight-four logical Paulis. Both [connected designs](css/22-12-3/README.md) attain this bound with the same stabilizer weight enumerator, yet correct 889 and 887 double errors respectively.

Fewer logical triples alone need not improve decoding. At 26 qubits, with perfect syndrome measurements and the documented recovery tables, the board entry corrects 913 of 2,925 weight-two errors. The alternative corrects 902. At 27 qubits, the selected design and the tight layout both correct 928 of 3,159. We chose five fewer logical triples at a cost of about 0.037% in geometric efficiency. The [comparison](css/27-17-3/README.md) gives the exact dependence on depolarizing noise. The layouts are numerical search results.

## Reproduce

Run with Python 3.10 or later and assertions enabled. The default check uses only the standard library.

```sh
python -B scripts/check_all.py
```

The [collection check](scripts/check_all.py) first verifies 14 research layouts at lengths 25 through 28 across 13 distinct ordered CSS matrix pairs. It also reconstructs the [submitted 28-qubit layout](css/28-18-3/layout/README.md) from its original coordinates. The two submitted 25-qubit placements share their checks. Matrix differences do not establish inequivalence. Additional [26-qubit](css/26-16-3/variants/README.md) and [27-qubit](css/27-17-3/variants/README.md) matrices retain one representative placement each. The check prints the number B of syndromes reached through weight two, largest check diameter r and planar score $g=4kd^2/(nr^4)$ for these single-layer layouts. It then runs the individual studies, including 29 distance-three designs at lengths 17 through 24, five distance-four designs each at lengths 20, 22, 24 and 26 and the bilayer layouts at lengths 29 and 30. Numerical [layout replay](css/27-17-3/layout/README.md) and external solver reruns are optional.

## Sources and attribution

Use [CITATION.cff](CITATION.cff) and include the commit and code directory. For board results, cite the linked entry and PR separately. The [original 25-qubit archive](https://github.com/fykuang02/css-25-15-3/tree/7f19fa3c389696756b65bb2234cebebf82cd96b0) remains available. The [QEC Challenge repository](https://github.com/unitaryfoundation/qldpc-challenge) supplies the submission rules and verification tools. GPT-6 in Codex assisted with the research, software and documentation.
