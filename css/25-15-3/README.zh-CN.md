# 25 个物理比特、15 个逻辑比特与 160 个最小重量逻辑算符

[返回码库总览](../../README.zh-CN.md) · [English overview](../../README.md) · [下一个码 · 26-16-3](../26-16-3/README.md)

**Feng-Yuan Kuang** · 华中科技大学 · [@fykuang02](https://github.com/fykuang02)

[English](README.md) · [完整数学证明](proof.md) · [校验矩阵与坐标](data/alternate.json) · [解码表](decoder/lookup.csv) · [复现说明](docs/reproduce.md)

我们构造了一个二元 CSS 量子纠错码，参数为 $[[25,15,3]]$，可纠正任意单比特 Pauli 错误。它只用五个 X 校验和五个 Z 校验，每个校验都作用在 11 个物理比特上。

**这个码在两个指标上同时达到理论下界。**

1. 在满足 $n\le25,\ k\ge15,\ d\ge3$ 的二元 CSS 码中，最大校验重量至少为 **11**。
2. 在上述范围内进一步要求每条校验重量不超过 11，则所有与校验对易、但对逻辑态有非平凡作用的重量三 Pauli 算符至少有 **160** 个。我们的新码恰有 160 个。

计数忽略整体相位。证明允许简并码，也不要求其他码具有循环对称性。同样的参数约束还迫使 $n=25,\ k=15,\ d_X=d_Z=3$。详见[构造、计数与纠错界](proof.md)。

## 从参赛码出发

**[PR #16832](https://github.com/unitaryfoundation/qldpc-challenge/pull/16832) 已于北京时间 2026 年 12 月 24 日 22:05 合并。** [QEC Challenge 官方条目 25-15-3](https://qecchallenge.com/codes/25-15-3.html) 已采用[紧凑布局](data/compact.json)。12 月 25 日复核时，官网显示**几何分 $g=0.0996$**、最大校验直径 $r=3.837$，码距仍为精确认证的 3。

用[官网公开坐标](https://qecchallenge.com/codes/25-15-3.json)复算得到 $g=0.0996490171$，比[初次上榜的 PR #16747](https://github.com/unitaryfoundation/qldpc-challenge/pull/16747) 提高约 1.97%。[合并后的码文件](https://github.com/unitaryfoundation/qldpc-challenge/blob/fb485bed9a0488d89229039c08444917704fdb77/codes/25-15-3.json) 仅调整 25 个物理比特的坐标，原校验矩阵和码距见证均保持不变。

**本目录的新码保留原来的 X 矩阵，重新配对了 10 个位置的 Z 列。** 它有独立的[解析证明](proof.md)及[本地 MILP 和 SAT 结果](evidence/local-solvers.json)。官方条目的认证属于原码。新码没有作为另一个竞赛条目上榜。

| 指标 | [初版 #16747](data/original.json) | [上榜紧凑版 #16832](data/compact.json) | [独立研究版](data/alternate.json) |
|---|---:|---:|---:|
| 最大校验重量 | 11 | 11 | 11 |
| 重量三 XXX / YYY / ZZZ | 80 / 15 / 80 | 80 / 15 / 80 | **80 / 0 / 80** |
| 重量至多二的错误覆盖的综合征数 | 944 | 944 | **964** |
| 2,700 种双比特错误中可纠正的种数 | 868 | 868 | **888** |
| 最大校验直径 | 3.855744 | **3.837030** | 3.842590 |
| 单层几何分 | 0.097728 | **0.099649** | 0.099074 |

![原布局、原码紧凑布局和新码在统一尺度下的 25 个物理比特位置](figures/layout-comparison.png)

紧凑布局在三者中直径最小，新码的重量三逻辑算符最少。两套新坐标的最小点间距只比 1 大约 $2.3\times10^{-9}$，计算时应保留原文件精度。

## 160 从何而来

最大校验重量为 11 时，两侧必须各自用完 25 个重量为一、二、三的五位非零标签。每侧恰有 80 个三列异或为零的支撑，分别产生 80 个纯 Z 和 80 个纯 X 逻辑算符。如果同一组三个比特在两侧都满足条件，还会多出一个 YYY。原码有 15 个这样的交集，新码将它们全部消除。

具体地，按整数升序把标签排成 $H_X$ 的列，最低位对应第一行。令 $R$ 表示五位循环左移一位，按以下规则写出同一位置的 $H_Z$ 列。

$$
(P(1),P(3),P(5),P(7),P(11))=(6,2,5,14,11),\qquad P(Rx)=R P(x).
$$

例如编号 7、17、20 上的 XXX 算符对应 Z 列标签 17、7、22，三者异或为零。任一非平凡稳定子至少重 11，因此它一定是逻辑算符。可下载[完整的 160 项清单](data/weight3.csv)。

## 对纠错的实际意义

假设各比特独立退极化，总错误率为 $p$，每种非单位 Pauli 的概率为 $p/3$。综合征测量无误，解码采用联合最小重量恢复。恢复后只要任意一个逻辑比特上仍有非平凡作用，就算整块失败。

| 每比特物理错误率 | 原码整块失败率 | 新码整块失败率 |
|---|---:|---:|
| 0.1% | 0.0201184% | 0.0199013% |
| 1% | 1.8102761% | 1.7926996% |
| 5% | 28.3397163% | 28.1719582% |

表中采用固定的等重选择规则，按[完整错误谱](evidence/spectrum.json)精确求和。重量三逻辑算符的数量减少 8.57%，整块失败率低噪声展开的二阶系数减少 1.09%。[第六节](proof.md)还证明，在整个 $0<p\le1/2$ 区间，即便两种码的解码器分别处理等重情形，新码的整块失败率依然严格较低。

这里比较的是两种指定码。我们没有证明几何布局、综合征覆盖或任意噪声下的失败率全局最优。带噪测量、电路级噪声和分离式 X/Z 解码均需另行分析。

## 使用数据

从码库根目录进入本码目录后运行复核和解码命令。核心复核只需 Python 3.10 或更高版本的标准库。

```sh
cd css/25-15-3
python scripts/check.py
python decoder/decoder.py 193
```

`check.py` 重建矩阵和 15 对逻辑算符，复核重量谱与精确几何距离，并运行解码回归测试。`decoder.py` 查得综合征 193 对应的恢复算符 `Y0`。

- [X 矩阵](data/HX.csv)和 [Z 矩阵](data/HZ.csv) 均为无表头的 5 × 25 二元矩阵。物理比特从 0 编号。[位置表](data/sites.csv)给出每个位置的列标签和坐标。
- [逻辑基](data/logical_pairs.csv)给出 15 对满足标准对易关系的逻辑 X、Z 算符，支撑和整数掩码均已列出。
- [解码说明](decoder/README.md)解释了 1,024 个综合征的位序、查表方法和同综合征纠错失败的例子。
- [复现说明](docs/reproduce.md)给出 375,000 个循环等变配对的穷举和两种布局搜索的运行方式。

## 引用

本工作由 Feng-Yuan Kuang 整理并负责，研究与写作使用了 Codex 中的 GPT-6。本目录的数据、图和程序取自[原仓库版本 `7f19fa3`](https://github.com/fykuang02/css-25-15-3/tree/7f19fa3c389696756b65bb2234cebebf82cd96b0)。原码来源为 [QEC Challenge, Unitary Foundation](https://github.com/unitaryfoundation/qldpc-challenge) 的 [`codes/25-15-3.json` @ `176c34a`](https://github.com/unitaryfoundation/qldpc-challenge/blob/176c34a47f79066baee0bd9546ad041ffe96b886/codes/25-15-3.json)。详见[来源说明](docs/sources.md)和 [CITATION.cff](CITATION.cff)。
