# 单层二维 [[18,8,3]] CSS 码

[English](README.md) · [集中仓库](../../README.zh-CN.md) · [下界与完整分类](proof.zh-CN.md) · [参赛矩阵与坐标](evidence/submission.json)

Feng-Yuan Kuang · 华中科技大学 · [@fykuang02](https://github.com/fykuang02) · 求解者

**竞赛记录**　PR [#18579](https://github.com/unitaryfoundation/qldpc-challenge/pull/18579) 于 2026 年 12 月 28 日合并。[官网记录](https://qecchallenge.com/codes/18-8-3-c.html)显示 **g = 0.198**，r = 3.0。[合并版本](https://github.com/unitaryfoundation/qldpc-challenge/blob/01ea06b382203b5d740ccf777709ca1a5c8334b9/codes/18-8-3-c.json)、[投稿文件](https://github.com/unitaryfoundation/qldpc-challenge/blob/7b8f077df229a3bc76aaa4405e487dc839b7f1ac/codes/18-8-3-c.json)与本仓库归档一致。单层分区的本地几何分为 **0.197530852**。

**[官方验证通过](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52264868471)。** [验证回执](evidence/official-receipt.json)记录了 4,074,000 次 RIS 快速搜索，未发现重量小于 3 的逻辑错误。指纹与 WL 签名均无重复，官方判定该码推进了单层二维、校验重量不超过 8 分区的前沿。此码的实际最大校验重量为 7。

参赛版用 18 个物理比特编码 8 个逻辑比特。X 和 Z 校验各有 5 行，十个校验的重量均为 7，均可沿最近邻边连通。对于 $n\le18$、$k\ge8$、$d\ge3$ 的二元 CSS 码，最大校验重量最小为 7。在这个上限下，重量三逻辑 Pauli 数至少为 **56**。下列六个版本均达到这一界。计数时逐个计算物理算符，排除稳定子并忽略整体相位。

![18 个物理比特的二维布局与两组校验矩阵](figures/layout.png)

## 选码依据

我们在半径为 2 的三角格六边形中去掉一个点，要求各校验的最近邻图连通且直径不超过 3 个理想格距。在此基础上依次选择重量四逻辑数少、可纠正双错多、桥边少的版本。若删去一条边会使某个校验图断开，该边就是桥边。表中桥边数按十个校验图分别计算后求和。

| 版本 | 重量四逻辑数 | 可纠正双错数，共 1,377 种 | 生成树额外跳数 | 桥边数 | 本地 g | p = 1% 时的失败率 |
|---|---:|---:|---:|---:|---:|---:|
| [SAT 初始解](data/initial.json) | 292 | 664 | 4 | 未全连通 | 0.197531 | 0.74649% |
| [参赛版](data/selected.json) | **288** | 670 | 0 | 35 | 0.197531 | 0.74083% |
| [紧凑布局双错最多版](data/compact-max.json) | 292 | **672** | 0 | 36 | 0.197531 | 0.73895% |
| [紧凑布局桥边最少版](data/fewest-bridges.json) | 300 | 662 | 0 | **27** | 0.197531 | 0.74837% |
| [重量四逻辑数最少版](data/alternative.json) | **278** | 684 | 0 | 37 | 0.094675 | 0.72763% |
| [双错最多版](data/recovery-max.json) | 280 | **688** | 0 | 44 | 0.094675 | 0.72386% |

[完整枚举](proof.zh-CN.md)覆盖同时达到最大重量与重量三下界的全部对易配对。消去部分对称性后保留 1,261,500 组赋值。若不加布局限制，重量四逻辑数最少为 278，可纠正双错最多为 688 种，两个最优值由不同的码实现。若要求重量四逻辑数为 278，则最多可纠正 684 种双错。

紧凑布局共有 980 组连通赋值，对应 85 组有序矩阵。其中八组达到重量四逻辑数的条件下界 288，均可纠正 670 种双错。参赛版共 74 条校验图边，其中 35 条为桥边。不同赋值仍可能表示等价码。任意平面布局上的几何分是否还能提高，仍待研究。

两个较大布局的最大理想校验直径为 $\sqrt{13}$。我们先按重量四逻辑数升序、可纠正双错数降序排列，平局时保留枚举顺序。重量四最少版和双错最多版分别取从零开始编号的第 0 和第 19 组赋值，在 37 点三角格上通过交换位置找到连通布局。[研究记录](evidence/submission-note.md)给出构造过程和初始 SAT 搜索方法。

## 坐标与验证

参赛坐标的最大校验直径为 $r=3.000000048000$，最小间距为 $1.000000015999$。几何分按 $g=4kd^2/(nr^4)$ 计算。通过旋转格子并略微放大，在小数点后 4 至 12 位逐一舍入时，最小间距均不低于 1。要保持额外跳数为零，**请保留至少九位小数**。舍入到六位时最小间距仍合格，但按竞赛容差会增加 36 个额外跳数。路由统计仅反映布局特征，实际电路性能还需单独评估。

每个五位整数表示一列，最低位对应第零行。[MILP 证书](evidence/submission-cert.json)和[独立 SAT 复核](evidence/sat.json)均确认码距恰为 3。此前两条双层记录 [Gideon Lee 的 18-8-3](https://github.com/unitaryfoundation/qldpc-challenge/blob/7e915c517fa74f159a8fc894b05b190cc8757488/codes/18-8-3.json) 和 [@Ming-yuan-Liang 的 18-8-3-b](https://github.com/unitaryfoundation/qldpc-challenge/blob/7e915c517fa74f159a8fc894b05b190cc8757488/codes/18-8-3-b.json) 均无重量七稳定子。本次投稿有十个，因而在局域 Clifford 变换和比特置换下与它们均不等价。

## 恢复表与解码

假设综合征读取无误，每个比特独立经历退极化噪声，I、X、Y、Z 的概率分别为 $1-p,p/3,p/3,p/3$。每个综合征选取一个最小重量恢复算符。平局时先按支撑集字典序，再按 X、Y、Z 顺序选择。对于 $X^uZ^v$，[恢复表](data/recovery.json)索引为 $H_Xv+32H_Zu$，两半综合征各读作一个五位整数。每个表项给出 X 和 Z 位掩码。

将 1,024 个恢复算符分别乘以每个稳定子，恰好枚举全部可纠正错误。记 $a_w$ 为可纠正的重量 $w$ 错误数，则

$$P_{\rm fail}=1-\sum_{w=0}^{18}a_w(p/3)^w(1-p)^{18-w}.$$

**在这六张恢复表下，对于所有 $0<p\le0.10$，可纠正双错越多，失败率越低。** 按可纠正双错数降序排列，对相邻两版取成功计数之差作为多项式 $D(x)$ 的系数。令 $y=p/(3-4p)$，则 $x=p/[3(1-p)]=y/(1+y)$。成功率差与 $(1+y)^{18}D(y/(1+y))$ 同号。除去因子 $y^2$ 后，正的常数项大于所有负项在 $y=1/26$ 处的绝对值之和。用整数算术即可验证整个区间上的严格排序。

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
