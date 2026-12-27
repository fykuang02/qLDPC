# [[27,17,3]] 单层 CSS 码

[English](README.md) · [码库首页](../../README.zh-CN.md) · [构造与证明](note.md) · [选定版 JSON](data/candidate.json) · [其他矩阵](variants/README.md) · [布局复现](layout/README.md) · [竞赛提交文件](evidence/submission.json)

**2026 年 12 月 27 日通过 PR [#18371](https://github.com/unitaryfoundation/qldpc-challenge/pull/18371) 合并上榜。** Feng-Yuan Kuang（[@fykuang02](https://github.com/fykuang02)）选用了有 230 个重量三逻辑 Pauli 的[候选版](data/candidate.json)，[官网](https://qecchallenge.com/codes/27-17-3.html)显示几何分 **0.105**，最大校验直径 3.8362。按原始坐标复算的几何分为 0.104656390。JSON 中的码距按见证上界记录，数学论证见[研究说明](note.md)。

[本地 MILP 和 SAT 复核](evidence/local-solvers.json)均给出两个方向的精确码距为 3。

[参赛文件](https://github.com/unitaryfoundation/qldpc-challenge/blob/0ca43ef02667d2c2b3642d8f4990c5445e5c8a29/codes/27-17-3.json)与[归档副本](evidence/submission.json)逐字节一致。相较于本地研究版，官方工具更新了名称和来源字段，省去了可由坐标复算的半径字段。校验矩阵、有序坐标和码距见证均保持一致。另见[求解器证书](https://github.com/unitaryfoundation/qldpc-challenge/blob/0ca43ef02667d2c2b3642d8f4990c5445e5c8a29/certs/27-17-3.json)与[研究说明](https://github.com/unitaryfoundation/qldpc-challenge/blob/0ca43ef02667d2c2b3642d8f4990c5445e5c8a29/notes/27-17-3.md)。

**官方验证已通过。** 12 月 27 日，[PR 检查](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52066571223)和[主验证](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52066571237)均成功。主验证的[原始回执](evidence/official-receipt.json)确认参数为 [[27,17,3]]，结构检查通过，距离搜索执行了 4,236,000 次快速试验，未找到重量低于 3 的逻辑算符。回执未发现指纹或 WL 签名重复，将该码判为推进单层二维分区前沿的候选。PR 于北京时间 2026 年 12 月 27 日 14:20:43 合并，[官网索引](https://qecchallenge.com/codes/_index.json)将码距标为精确值 3。

![27 个物理比特的位置及两组校验矩阵。五种颜色表示五组列交换。](figures/layout-matrices.png)

左图圆内为物理比特编号，实线连接最近的一对比特，虚线给出同一校验中的最大距离。右图大点表示矩阵元素 1，列标签按第 0 行为最低位换算成十进制数。例如第 4 和 23 列交换了标签 21 和 7。在本目录安装好 Matplotlib 后，运行 `python -B figures/plot.py` 即可[重画此图](figures/plot.py)。

## 三版取舍

三版各有 5 行 X 校验和 5 行 Z 校验，最大校验重均为 13。以下计算保留各自 JSON 的物理比特顺序，采用相同的确定性解码规则。

| 版本 | 最大校验直径 | 重量三逻辑 Pauli 数 | B | 双错成功数 | p = 0.01 时的失败率 |
| --- | --- | --- | --- | --- | --- |
| [选定版](data/candidate.json) | 3.836237421 | 230 | 1,010 | 928 / 3,159 | 0.02172502643548 |
| [紧凑版](data/tight.json) | 3.835884338 | 235 | 1,010 | 928 / 3,159 | 0.02172502643548 |
| [初始版](data/initial.json) | 3.836240679 | 225 | 993 | 911 / 3,159 | 0.02187145356157 |

B 指重量不超过 2 的错误覆盖的不同综合征数。重量三逻辑算符按具体 Pauli 逐个计数，忽略整体相位，排除稳定子。

* **紧凑版**直径最小。它与选定版各有 100 个 XXX 和 100 个 ZZZ 重量三逻辑算符。选定版只有 30 个 YYY，少了 5 个。两版的成功数到重量 11 都相同，在重量 12 时选定版多纠正 31 个错误。
* **初始版**的重量三逻辑算符最少，包括 101 个 XXX、23 个 YYY 和 101 个 ZZZ。它能纠正的双错少 17 个。下述模型中，在 0 < p < 0.75 的整个区间，另两版的失败率都严格低于初始版。

## 复验和查表

用 Python 3.10 或更高版本在本目录执行 `python -B scripts/check.py`，只需标准库。脚本核对三个输入文件的哈希，重建列标签、测量布局，并复算[各重量的整数谱](evidence/failure_by_weight.csv)、[比较结果](evidence/performance.json)与三份解码表。加上 `--write` 可重建这五份派生文件。本脚本只比较性能，不负责竞赛资格核验。

分别使用[选定版](decoder/lookup_candidate.csv)、[紧凑版](decoder/lookup_tight.csv)或[初始版](decoder/lookup_initial.csv)查表。综合征第 0 至 4 位对应 JSON 中的 5 行 X 校验，第 5 至 9 位对应 5 行 Z 校验，测量值 −1 记作 1。物理比特下标从 0 开始。两个整数掩码分别表示 X、Z 分量，同一位都置 1 表示 Y。综合征 66 在选定版对应 Y0，在初始版对应 Y1。

假设测量无误。解码先最小化 Pauli 重量，Y 只计一次。并列时先按升序支撑下标元组排序，再按 X < Y < Z 比较字母串。将每个修正与全部 1,024 个稳定子相乘，得到每版全部 1,048,576 个成功错误模式。

## 失败率的精确比较

假设各比特独立退极化，X、Y、Z 的概率各为 p/3。比较 A、B 两版时，记 dᵥ 为重量 v 下 A 的成功数减 B 的成功数。B 的失败率减 A 的失败率，等于对 dᵥ (p/3)ᵛ (1−p)²⁷⁻ᵛ 求和。将 1−p 展开为 (1−4p/3) + p/3，得到基函数 (p/3)ʲ (1−4p/3)²⁷⁻ʲ 的整数系数，保存在 `comparisons` 中。

另两版各自对初始版的比较中，非零系数全为正。选定版与紧凑版之间的比较只有一次符号变化。令 t = p/(3−4p)，除去公共正因子后，根据笛卡尔符号法则和两端异号可知恰有一个正根。整数二分将交叉点夹在 0.46393042156925023 与 0.46393042156925024 之间。在 0 < p < 0.75 内，交叉前选定版失败率更低，交叉后至 p = 0.75 之前紧凑版更低。在 p = 0 和 0.75 两个端点，三版表现相同。p = 0.01 时选定版的优势仅约 5.00 × 10⁻²⁹，表中两值经舍入后相同。
