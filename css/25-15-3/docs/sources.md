# Sources and attribution

**Feng-Yuan Kuang** · [@fykuang02](https://github.com/fykuang02) · Huazhong University of Science and Technology

## Connection to the QEC Challenge

The starting point is [QEC Challenge, Unitary Foundation](https://github.com/unitaryfoundation/qldpc-challenge), [`codes/25-15-3.json` at commit `176c34a47f79066baee0bd9546ad041ffe96b886`](https://github.com/unitaryfoundation/qldpc-challenge/blob/176c34a47f79066baee0bd9546ad041ffe96b886/codes/25-15-3.json), a binary [[25,15,3]] CSS code. See the [entry page](https://qecchallenge.com/codes/25-15-3.html), [merged PR #16747](https://github.com/unitaryfoundation/qldpc-challenge/pull/16747), [construction note](https://github.com/unitaryfoundation/qldpc-challenge/blob/176c34a47f79066baee0bd9546ad041ffe96b886/notes/25-15-3.md) and [solver certificate](https://github.com/unitaryfoundation/qldpc-challenge/blob/176c34a47f79066baee0bd9546ad041ffe96b886/certs/25-15-3.json). The live page can change. The baseline here is fixed at the merge commit.

| File | What it records |
|---|---|
| [original.json](../data/original.json) | The entry as merged. The original construction note already contains the lower bound on maximum check weight. |
| [compact.json](../data/compact.json) | Official layout after [PR #16832](https://github.com/unitaryfoundation/qldpc-challenge/pull/16832) merged at 14:05:06 UTC on 2026-12-24. This file matches [the revision at merge commit `fb485bed`](https://github.com/unitaryfoundation/qldpc-challenge/blob/fb485bed9a0488d89229039c08444917704fdb77/codes/25-15-3.json) byte for byte. |
| [alternate.json](../data/alternate.json) | The construction studied here. We changed the pairing of the X and Z columns, recomputed the distance witnesses and optimized a new layout. This variant has its own logical error spectrum. |

On 2026-12-25, the [live entry](https://qecchallenge.com/codes/25-15-3.html) displayed a geometric score of **0.0996** and a maximum check diameter of **3.837**. Its [JSON data](https://qecchallenge.com/codes/25-15-3.json) matched all 25 compact coordinates and all ten original checks. The [board index](https://qecchallenge.com/codes/_index.json) listed the CSS entry as `exact`. From the [integer squared distances](../evidence/geometry.json), $g=4kd^2/(nr^4)$ increased from 0.0977284679 to 0.0996490171. The board rounds these values for display.

The first two data files share the same code. They retain their upstream provenance and are distributed under the [Apache License 2.0](../third_party/QEC-Challenge-LICENSE) from the [QEC Challenge repository](https://github.com/unitaryfoundation/qldpc-challenge/blob/176c34a47f79066baee0bd9546ad041ffe96b886/LICENSE). The included third-party license covers the upstream material. It does not grant a separate license for the new research in this repository.

## Evidence and scope

The challenge certificate belongs to the baseline. The [variant solver records](../evidence/local-solvers.json) come from local runs of [the QEC Challenge verification software](https://github.com/fykuang02/qldpc-challenge/tree/04a2832082509985570158c31eb4c922bf11e11a/verify). The JSON witnesses give distance upper bounds. The lower bounds follow from the [proof](proof.en.md), which is independent of the solver records. The challenge's [entry policy](https://github.com/unitaryfoundation/qldpc-challenge/blob/eac869d872d687b1604a4f9754629926e0d586a0/CONTRIBUTING.md#L479-L488) distinguishes changes to an existing layout from different codes at the same parameter point. The variant is an independent research result. We make no claim of challenge certification for it or of priority over the literature.

The construction, searches, verification and exposition used GPT-6 in Codex. The person responsible for this project is Feng-Yuan Kuang.

## Citing this work

Feng-Yuan Kuang, *A binary [[25,15,3]] CSS code with optimal check weight and 160 weight-three logical Paulis*, 2026. [GitHub repository](https://github.com/fykuang02/css-25-15-3). Include the Git commit you used. Machine-readable citation metadata is available in [CITATION.cff](../CITATION.cff).
