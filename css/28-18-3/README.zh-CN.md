# 单层 [[28,18,3]] CSS 码

[English](README.md) · [集中仓库](../../README.zh-CN.md) · [参赛码](evidence/submission.json) · [校验证书](evidence/submission-cert.json) · [投稿说明](evidence/submission-note.md) · [重放优化](layout/README.md)

**PR [#18373](https://github.com/unitaryfoundation/qldpc-challenge/pull/18373) 于北京时间 2026 年 12 月 27 日 14:53:58 合并上榜。** [QEC Challenge 官网](https://qecchallenge.com/codes/28-18-3.html)署名 [@fykuang02](https://github.com/fykuang02)，显示几何分 **g = 0.0913**、最大校验直径 **3.9896**。[官网索引](https://qecchallenge.com/codes/_index.json)将码距 **d = 3** 标为精确值 `exact`。按参赛坐标复算，几何分为 **g = 0.091345104**。

这个码用 28 个物理比特编码 18 个逻辑比特。两种布局使用相同的校验矩阵、比特编号和码距见证。[PR 提交文件](https://github.com/unitaryfoundation/qldpc-challenge/blob/2aa4e19c22d4d31730c889a7488aa0229d9882b7/codes/28-18-3.json)与[归档副本](evidence/submission.json)逐字节一致。合并版本收录了[码文件](https://github.com/unitaryfoundation/qldpc-challenge/blob/3fb20bd306568d50f7a7071682b6f01457868469/codes/28-18-3.json)、[求解器级证书](https://github.com/unitaryfoundation/qldpc-challenge/blob/3fb20bd306568d50f7a7071682b6f01457868469/certs/28-18-3.json)和[研究说明](https://github.com/unitaryfoundation/qldpc-challenge/blob/3fb20bd306568d50f7a7071682b6f01457868469/notes/28-18-3.md)。

**[官方验证通过](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52070279155)。** [官方回执](evidence/official-receipt.json)记录了 4,254,000 次 RIS 快速搜索，未发现重量小于 3 的逻辑错误。指纹与 WL 签名均无重复，官方判定该码推进了单层二维、校验重量 9 及以上分区的前沿。

| 本地复算 | [原布局](data/candidate.json) | [参赛布局](evidence/submission.json) |
|---|---:|---:|
| 两侧精确码距 | 3 | 3 |
| 最大校验直径 | 3.989639576279 | 3.989632793910 |
| 最小点间距 | 1.000002000 | 1.000000300 |
| 几何分 | 0.091344482817 | 0.091345103961 |
| 最近邻点对数 | 34 | 46 |
| 最小生成树路由估计总和 | 19 | **0** |
| 单条校验的最大路由估计 | 4 | **0** |

![新旧布局及 X4 校验最近邻连通性对比](figures/layout-comparison.png)

六个点移至等半径圆的交点后，我们重新分配了物理比特的位置。10 条校验在各自支撑内全部实现最近邻连通。最小生成树给出的 SWAP 数量下界降至零，实际综合征提取电路的代价仍需单独验证。几何分提高约 0.00068%，这部分来自缩小点间距余量。没有全局几何最优性证明。

**请保留完整坐标精度。** 参赛文件保留十二位小数。逐档舍入到六至十二位，全部满足最小间距与直径限制。九至十二位时路由估计为零，六位时升至 121。详见[精度实验](layout/README.md)。使用 Matplotlib 运行 `python -B figures/plot.py` 可[重绘对照图](figures/plot.py)。

正式版采用种子 281803 和 281804 各做 1,000,000 次见证搜索。HiGHS 和 [CryptoMiniSat](evidence/sat.json) 分别排除了两侧重量小于三的逻辑错误。每侧五行校验重量依次为 13、13、13、14、14。[研究说明](evidence/submission-note.md)证明对物理比特数至多 28、逻辑比特数至少 18、码距至少 3 的二元 CSS 码，最大校验重量至少为 14，允许简并。

## 构造与证明

每个整数表示一列五位二进制数，最低位对应第一行。X 侧先将 1 至 31 中汉明重量不超过三的整数升序排列，再依次追加 30、29、27。Z 侧交换四对**列标签** (11, 27)、(13, 21)、(20, 28)、(26, 29)。[列标签文件](data/labels.json)给出完整序列。物理比特从 0 开始编号。

在二元域上记 $Q(v)=vv^T$。31 个非零五位列的外积和为零，因为每一位出现 16 次，每一对位同时出现 8 次。这里删去了 15、23、31 三列。在 Z 侧交换标签 $a,b$ 会给 $H_XH_Z^T$ 增加 $Q(a\oplus b)$。四次交换恰好抵消删列的影响，

$$Q(16)+Q(24)+Q(8)+Q(7)=Q(15)+Q(23)+Q(31).$$

因此两侧校验对易。每侧均包含五个单位列，秩均为五。列非零且各不相同，因而重量一、二的非平凡错误都可被检测。候选文件给出了重量三的 X 逻辑算符支撑 (0, 21, 22) 和 Z 逻辑算符支撑 (3, 7, 11)。

## 重放原布局与核对参赛版

[精修前坐标](data/labels.csv)与[原版精修坐标](data/coordinates.csv)按列顺序排列，每行一对。先以点间距至少为 1 作约束，用 SLSQP 最小化最大校验直径的平方，再将最小间距放大到 1.000002，坐标保留十二位小数。舍入到六位小数后的最小间距为 1.00000138，最大校验直径为 3.98963993。尚未证明该布局全局最优。

在本目录用 Python 3.10 或更新版本执行第一条命令，可重建校验矩阵并核对数据文件。第二条命令核对参赛布局，第三条命令重做原版的坐标精修，并对参赛文件重跑两套精确码距检验。请使用[固定版本的挑战仓库](https://github.com/unitaryfoundation/qldpc-challenge/tree/0ca43ef02667d2c2b3642d8f4990c5445e5c8a29)及其包含研究依赖的 Python 环境，将示例路径替换为该仓库的位置。

```sh
python scripts/reproduce.py
python -B layout/replay.py
python scripts/reproduce.py --layout --challenge /path/to/qldpc-challenge
```

初次见证搜索每侧各运行 20,000 次，种子分别为 281803 和 281804。候选文件记录见证给出的码距上界。本地 HiGHS 混合整数规划与 CryptoMiniSat 可满足性求解各自排除了两侧更轻的逻辑算符。复现脚本读取已有见证，重新运行这两项精确检验。
