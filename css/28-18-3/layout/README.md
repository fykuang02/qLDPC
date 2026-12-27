# Replaying the 28-site layout

From this directory run `python -B replay.py` with Python 3.10 or later. Only the standard library is required. It reconstructs all 56 components from the [original layout](../data/coordinates.csv) and checks the [competition file](../evidence/submission.json). The ordered X and Z matrices remain fixed. The search history is summarized in the [note](../evidence/submission-note.md).

## Construction

1. Move sites 0, 1, 3, 7, 14 and 21 to intersections of circles of radius 1.000002. For centers A and B, add to their midpoint a perpendicular displacement of length $\sqrt{1.000002^2 - |B-A|^2/4}$. The sign in `MOVES` selects the intersection. A positive sign rotates B−A counterclockwise. Round the point to twelve decimals.
2. Assign physical qubit q to the moved site `ORDER[q]`. This gives [connected.csv](connected.csv). The search used site exchanges and circle intersections, retaining up to seven layouts. A Boolean solver assigned qubits bijectively to sites, forbidding overly distant pairs within a check and requiring every induced check graph to be connected. The stored permutation and six moves suffice for replay.
3. Scale the minimum spacing to 1.00000030, rotate by 0.9760121927910367 radians and translate by (0.11271225187896394, −0.09222787288122847) millionths. Round to twelve decimals. Run `python -B search.py` with NumPy to repeat the final choice among 1,474,560 rigid motions, using seed 281861. The objective was to maximize minimum spacing after six-decimal rounding. Only pairs within 0.0001 of the shortest distance were needed because rounding changes any distance by at most $\sqrt{2}$ millionths.

## Precision study

The routing diagnostic sums minimum spanning tree costs over the ten supports. Each edge of length l has cost $\max(0,\lceil l/s-10^{-9}\rceil-1)$ for minimum spacing s. The estimate depends on exact contacts. It is a lower bound and does not predict the cost of a particular circuit.

| Decimal places | Minimum spacing | Maximum diameter | Total estimate |
|---:|---:|---:|---:|
| 12 | 1.000000300000 | 3.989632793910 | 0 |
| 11 | 1.000000299989 | 3.989632793910 | 0 |
| 10 | 1.000000299930 | 3.989632793962 | 0 |
| 9 | 1.000000299413 | 3.989632794664 | 0 |
| 8 | 1.000000292309 | 3.989632799924 | 112 |
| 7 | 1.000000213594 | 3.989632877526 | 122 |
| 6 | 1.000000141380 | 3.989633251322 | 121 |

At five decimals the minimum spacing drops below one. Preserve the full JSON precision.

## 中文说明

在本目录运行 `python -B replay.py`，仅需 Python 标准库。脚本从原布局重建六个圆交点，按保存的置换分配物理比特，继而缩放、旋转、平移并核对参赛文件的 56 个坐标分量。运行 `python -B search.py` 可用 NumPy 重放最后一步，在 1,474,560 组旋转和平移中选出保留六位小数后最小间距最大的一组。种子为 281861。

上表依次给出保留小数位数、最小间距、最大校验直径和最小生成树路由估计总和。估计值对最近邻接触很敏感，舍入到五位小数会直接违反最小间距要求。复现实验应使用原始十二位小数。估计值为零表示每条校验的支撑在最近邻图中连通，实际电路可能仍需 SWAP。
