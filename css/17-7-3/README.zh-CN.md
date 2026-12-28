# 单层二维 [[17,7,3]] CSS 码

[English](README.md) · [集中仓库](../../README.zh-CN.md) · [下界与完整分类](proof.zh-CN.md) · [参赛矩阵与坐标](evidence/submission.json)

Feng-Yuan Kuang · 华中科技大学 · [@fykuang02](https://github.com/fykuang02) · 求解者

**竞赛记录**　PR [#18593](https://github.com/unitaryfoundation/qldpc-challenge/pull/18593) 于 2026 年 12 月 28 日合并。[官网记录](https://qecchallenge.com/codes/17-7-3.html)显示 **g = 0.183**，r = 3.0。[合并版本](https://github.com/unitaryfoundation/qldpc-challenge/blob/b8efcab5e9337b3dfc8c91b7152a05219c3dfbc4/codes/17-7-3.json)、[投稿文件](https://github.com/unitaryfoundation/qldpc-challenge/blob/4ab2e955574561ccfd9ec7a9482d1651b84ed7b8/codes/17-7-3.json)与本仓库归档一致。单层分区的本地几何分为 **0.183006524**。

**[官方验证通过](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52283549448)。** [验证回执](evidence/official-receipt.json)记录了 4,056,000 次 RIS 快速搜索，未发现重量小于 3 的逻辑错误。指纹与 WL 签名均无重复，官方判定该码推进了单层二维、校验重量不超过 8 分区的前沿。此码的实际最大校验重量为 7。

参赛版用 17 个物理比特编码 7 个逻辑比特。X、Z 各有五条校验，每条重量为 7，均沿最近邻边连通。与[已有的 15 比特单层码](https://github.com/unitaryfoundation/qldpc-challenge/blob/eebb71246476f60e581a91d97cf1c75a8a3975eb/codes/15-7-3.json)相比，增加两个物理比特，在相同逻辑比特数和码距下将最大校验重量从 8 降到 7。

![17 个格点的位置、标签和两组 CSS 校验矩阵](figures/layout.png)

## 哪些指标达到了最优

考虑 $n\le17$、$k\ge7$、$d\ge3$ 的二元 CSS 码，允许简并。最大校验重量的最小值为 **7**。取到这个下界时，重量三逻辑错误至少有 **36** 种。再取到这一界时，重量四逻辑错误至少有 **228** 种，可纠正的双错最多有 **713** 种。这里按物理 Pauli 算符计数，忽略整体相位，统计逻辑错误时排除稳定子。[证明](proof.zh-CN.md)给出了对易矩阵的有限分类。

较宽版同时达到这四个界。若再限定为半径 2 的三角格六边形删去两个点、校验沿最近邻连通且直径至多为 3 个格距，可纠正的双错最多为 **710** 种。参赛版达到这个条件上界。投稿时我们选择了几何分更高的紧凑布局，任意平面坐标下的几何最优性尚未证明。

## 五版比较

五版的重量三逻辑错误均为 36 种。$B_2$ 统计 1,224 种双错中可纠正的种数。桥边指删除后会使单条校验的最近邻图断开的边，十张图分别计数后求和。失败率按下文的恢复规则取 $p=0.01$。

| 版本 | 重量四逻辑数 | $B_2$ | 生成树额外跳数 | 桥边数 / 边数 | 本地几何分 | 失败率 |
|---|---:|---:|---:|---:|---:|---:|
| [SAT 初始版](data/initial.json) | 242 | 689 | 2 | 未全部连通 | 0.183007 | 0.57156553% |
| [紧凑参赛版](data/selected.json) | **228** | **710** | 0 | 22 / 84 | 0.183007 | 0.55156507% |
| [较宽备选版](data/alternative.json) | **228** | **713** | 0 | 24 / 81 | 0.102941 | 0.54870786% |
| [桥边最少版](data/fewest-bridges.json) | 248 | 686 | 0 | 11 / 87 | 0.183007 | 0.57442273% |
| [六条校验无桥边版](data/robust.json) | 236 | 699 | 0 | 15 / 95 | 0.183007 | 0.56204150% |

紧凑布局枚举得到 50,952 个连通布局，其中有 572 个同时达到 $L_4=228$ 和 $B_2=710$。参赛版的 22 条桥边是这 572 个布局中的最小值。最后两版展示优先减少桥边或增加无桥边校验时，逻辑错误计数和双错恢复能力的变化。

## 坐标与证书

每个列标签是一个五位整数，最低位对应第一行校验。[投稿说明](evidence/submission-note.md)给出格点索引、旋转角和缩放系数。使用归档的十二位小数坐标时，最短间距为 1.000000015999，最大校验直径为 $r=3.000000048001$，本地几何分按 $g=4kd^2/(nr^4)$ 计算。坐标舍入至 4 至 12 位小数时都满足最小间距。**要维持零额外跳数，请保留 9 至 12 位小数。** 在竞赛容差下，保留 6 位会增加 32 跳。这些数值仅用于布局诊断，不能直接推断电路噪声下的表现。

[HiGHS 证书](evidence/submission-cert.json)和[独立 SAT 检查](evidence/sat.json)均确认两侧码距恰为 3。从零开始编号，X 见证作用在 1、6、11，Z 见证作用在 1、4、5。

## 恢复表与解码

假设综合征读取无误，每个比特独立经历退极化噪声，I、X、Y、Z 的概率分别为 $1-p,p/3,p/3,p/3$。每个综合征选取一个最小重量恢复算符。平局时先按支撑集字典序，再按 X、Y、Z 顺序选择。对于 $X^uZ^v$，[恢复表](data/recovery.json)索引为 $H_Xv+32H_Zu$，两半综合征各读作一个五位整数。每个表项给出 X 和 Z 位掩码。

将 1,024 个恢复算符分别乘以每个稳定子，恰好枚举全部可纠正错误。记 $a_w$ 为可纠正的重量 $w$ 错误数，则

$$P_{\rm fail}=1-\sum_{w=0}^{17}a_w(p/3)^w(1-p)^{17-w}.$$

**在这五张恢复表下，对于所有 $0<p\le0.10$，可纠正双错越多，失败率越低。** 按可纠正双错数降序排列，对相邻两版取成功计数之差作为多项式 $D(x)$ 的系数。令 $y=p/(3-4p)$，则 $x=p/[3(1-p)]=y/(1+y)$。成功率差与 $(1+y)^{17}D(y/(1+y))$ 同号。除去因子 $y^2$ 后，正的常数项大于所有负项在 $y=1/26$ 处的绝对值之和。用整数算术即可验证整个区间上的严格排序。

## 复现

在本目录使用 Python 3.10 或更高版本运行下列命令。三项检查仅需标准库，请保留断言。

```sh
python -B scripts/check_bounds.py
python -B scripts/layout.py
python -B scripts/decoder.py
```

如需重跑完整分类与布局枚举，执行 [compact.py](scripts/compact.py)，它在同一进程中调用 [classify.py](scripts/classify.py)。[SAT 重放](scripts/replay_sat.py)重建初始解，[绘图脚本](figures/plot.py)重绘参赛版布局。

```sh
python -B scripts/compact.py
python -B scripts/replay_sat.py
python -B figures/plot.py
```

完整复现在 Python 3.13、NumPy 2.4.6、Numba 0.68.1、python-sat 1.9.dev15 和 Matplotlib 环境中通过。研究、程序和文档使用 Codex 中的 GPT-6 辅助完成。
