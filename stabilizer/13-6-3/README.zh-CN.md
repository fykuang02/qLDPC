# 13 比特非 CSS 稳定子码

[English](README.md) · [集中仓库](../../README.zh-CN.md) · [上榜版](evidence/submission.json) · [原始候选码](data/candidate.json) · [原生种子](data/seed.json) · [生成元](data/generators.csv) · [坐标](data/sites.csv)

**PR [#18372](https://github.com/unitaryfoundation/qldpc-challenge/pull/18372) 于北京时间 2026 年 12 月 27 日 14:53:53 合并上榜。** [QEC Challenge 官网](https://qecchallenge.com/codes/13-6-3.html)署名 [@fykuang02](https://github.com/fykuang02)，显示几何分 **g = 0.115**、最大校验直径 **3.4641**。[官网索引](https://qecchallenge.com/codes/_index.json)将码距 **d = 3** 标为精确值 `exact`。

7 个独立校验编码 6 个逻辑比特。参赛文件以重量三逻辑算符 $X_3 Z_4 Z_{10}$ 为见证，记录码距上界 **d ≤ 3**。下方独立的本地穷举也证明了 **d = 3**。两份原始草稿、两份中间构造和正式参赛文件均单独保留。

| 版本 | 最大校验重 | 从种子出发的变换步数 | 核验记录 |
| --- | --- | --- | --- |
| 原生种子 | 10 | 0 | [本地验证报告](evidence/verified-seed.json) |
| 搜索中间样本 w9 | 9 | 1 | [短筛选](data/transform9.json) |
| 搜索中间样本 w8 | 8 | 3 | [短筛选](data/transform8.json) |
| 上榜版 w7 | 7 | 10 | [变换记录](data/transform7.json) · [本地验证报告](evidence/verified-candidate.json) |

## QEC Challenge 参赛记录

合并版本收录了[码文件](https://github.com/unitaryfoundation/qldpc-challenge/blob/62ef38d080e26981a6bae8fa13cb025fc41a8b00/codes/13-6-3.json)、[求解器级证书](https://github.com/unitaryfoundation/qldpc-challenge/blob/62ef38d080e26981a6bae8fa13cb025fc41a8b00/certs/13-6-3.json)和[研究说明](https://github.com/unitaryfoundation/qldpc-challenge/blob/62ef38d080e26981a6bae8fa13cb025fc41a8b00/notes/13-6-3.md)。

[参赛文件](https://github.com/unitaryfoundation/qldpc-challenge/blob/e2659a1049b0fbdda73a11d1762982035e9a3173/codes/13-6-3.json)与[归档副本](evidence/submission.json)一致。选用十步变换版，校验重量依次为 6、6、6、6、7、7、7，单层最大直径 3.464105079，本地几何分 **0.115384154**。所有 127 个非恒等稳定子中仅有 4 个重量不超过 6，无法张成秩为 7 的群。因而对这个固定稳定子群，最大校验重量 7 已最优。

初筛保留的矩阵、坐标、物理比特顺序和见证均未改变。正式版以种子 13067 运行 1,000,000 次 Pauli RIS 搜索。独立的 [741 种轻错误穷举及 HiGHS 复核](evidence/crosscheck.json)排除了重量低于三的逻辑算符。参见[求解器级证书](evidence/submission-cert.json)、[研究说明](evidence/submission-note.md)和[官方验证流程](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52069761589)。

**官方验证已通过。** [官方回执](evidence/official-receipt.json)记录了 3,984,000 次快速搜索，未找到更轻的逻辑错误。指纹与 WL 签名均无重复，判定推进单层二维、校验重量至多 8 的稳定子码前沿。

![四个构造的重量和逻辑算符计数，右侧是最终七行生成元](figures/check-weights.png)

用 Matplotlib 执行 `python -B figures/plot.py` 可[重绘上图](figures/plot.py)。

## 本地精确计数

对每个构造，[脚本](scripts/check.py)生成全部 128 个稳定子，逐个枚举 39 种单错、702 种双错和 7,722 种三错，忽略整体相位。保留与所有生成元对易且不属于稳定子群的算符。重量一和二的计数都为零。两个错误的乘积属于稳定子群时，它们的逻辑作用相同。我们用每个陪集中字典序最小的元素标识逻辑作用。

| 构造 | 非恒等稳定子最小重量 | 重量三逻辑 Pauli 数 | 不同逻辑作用数 |
|---|---:|---:|---:|
| 种子 | 4 | 122 | 100 |
| w9 | 4 | 102 | 94 |
| w8 | 5 | 78 | 77 |
| 上榜版 w7 | 6 | 78 | 77 |

在 w7 中，$Z_0 X_7 Z_{11}$ 与 $Z_2 X_5 X_8$ 的乘积恰好是第一行生成元，因此两者在逻辑比特上的作用相同。

## 复现

在本目录运行 `python -B scripts/check.py`。使用 Python 3.10 或更高版本，只需标准库。脚本重建四份矩阵，核对已知逻辑算符、几何布局和两份 CSV。加上 `--write` 可重新生成 CSV。脚本也会穷举重量一至三的 Pauli 算符。

下标从 0 开始。生成元表最左边的 Pauli 作用于比特 0。整数掩码的第 q 位代表第 q 个比特。X 和 Z 掩码同时置位表示 Y，整体相位忽略。原生种子与候选共用单层布局，最小点距 1.000001，最大校验直径均约为 3.464105079。

## 构造

二元辛矩阵 `(A | B)` 有 7 行。在比特 0 至 7 上，第 0、1 行分别施加全 X、全 Z。第 2 至 4 行在 A 和 B 中分别填入 q 和 αq 的三位二进制列，低位在前，采用满足 α³ = α + 1 的 GF(8) 多项式基。在比特 8 至 12 上，第 3 至 6 行填入 `XZZXI` 循环右移 0 至 3 位的结果。两部分共用第 3、4 行。

每份变换记录都独立从种子出发。对 `[i,j,r,t]`，先在比特 i 和 j 上分别执行 r 次和 t 次局部变换 `(x,z) → (z,x XOR z)`，再以 i 为控制位、j 为目标位执行 CNOT。将 127 个非零行组合按 Pauli 重量排序，同重时按组合掩码的整数值排序，依次保留线性独立的组合。`basis` 中每个掩码的第 h 位选中第 h 行。最终候选的行重依次为 6、6、6、6、7、7、7。

[干跑摘要](evidence/dry-run-summary.json) 记录了 2026 年 12 月 25 日在 QEC Challenge 版本 `1f8598d67d6a78ddf030fe8e3f03f825f5dece06` 上运行 `--fast-trials 0` 的结果，前沿判断限于当时的本地快照。候选见证来自 20,000 次搜索。随后以种子 13068 运行本地验证器，3,020 次试验未发现更轻的逻辑算符。两个中间样本仅做了各 50 次短筛选。草稿署名为 `@fykuang02`，记录的模型与工具为 GPT-6 和 Codex。
