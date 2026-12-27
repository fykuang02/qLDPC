# Sources and version history

Feng-Yuan Kuang · Huazhong University of Science and Technology · [@fykuang02](https://github.com/fykuang02)

## Board entry

[QEC Challenge, Unitary Foundation](https://github.com/unitaryfoundation/qldpc-challenge), [`codes/26-16-3.json`](https://github.com/unitaryfoundation/qldpc-challenge/blob/eab53844367a569bcf0650ac54816b04f2a0ae6f/codes/26-16-3.json) at commit `eab53844367a569bcf0650ac54816b04f2a0ae6f`. [PR #17197](https://github.com/unitaryfoundation/qldpc-challenge/pull/17197) merged at 18:32:38 UTC on 24 December 2026. The corresponding [note](https://github.com/unitaryfoundation/qldpc-challenge/blob/eab53844367a569bcf0650ac54816b04f2a0ae6f/notes/26-16-3.md) and [solver certificate](https://github.com/unitaryfoundation/qldpc-challenge/blob/eab53844367a569bcf0650ac54816b04f2a0ae6f/certs/26-16-3.json) are fixed at the same revision.

[The archived entry](../data/official.json) and [certificate](../evidence/official-cert.json) match their upstream files byte for byte. Their upstream [Apache 2.0 license](../third_party/QEC-Challenge-LICENSE) is included. On 27 December 2026 the [entry page](https://qecchallenge.com/codes/26-16-3.html) reported a geometric score of 0.109. The [public JSON](https://qecchallenge.com/codes/26-16-3.json) matched all checks and coordinates. Recalculation gives 0.10935268359517615. The [board index](https://qecchallenge.com/codes/_index.json) reports exact distance, supported by a solver-level certificate.

## Alternative

[The alternative](../data/alternate.json) is a separate construction by the same contributor. Its local [solver records](../evidence/local-solvers.json) use the [QEC Challenge verifier](https://github.com/unitaryfoundation/qldpc-challenge/tree/1b2e957b548bca666230c08afce719f3d8643d8b/verify). It has no separate board listing.

The only change to the archived research draft was to replace the earlier diameter bound 3.981775904299625 in `locality.interaction_radius` with the measured diameter 3.9758949613312997. The coordinates, matrices and witnesses are unchanged. [Integer distances](../checks/geometry.json) are computed from the coordinates.

| Version | SHA-256 |
|---|---|
| Original local draft | `e62095de389c65cd3983ce48913fd375a92e1455eb77e7ef944aa44d5cc0f85b` |
| Distributed alternative | `320c030722ad67568b42b71324fc13449943558b2de5e2d91a43faee3db360b6` |

## Citation

Feng-Yuan Kuang, *Two [[26,16,3]] CSS codes and a tight bound of 180 weight-three logical Paulis*, 2026, [qLDPC, css/26-16-3](https://github.com/fykuang02/qLDPC/tree/main/css/26-16-3). Include the Git commit used and credit the challenge record above. Research, verification and writing were assisted by GPT-6 in Codex.
