# 单层二维 [[19,9,3]] CSS 码

[English](README.md) · [集中仓库](../../README.zh-CN.md) · [数学证明](proof.zh-CN.md) · [矩阵与坐标](evidence/submission.json)

Feng-Yuan Kuang · 华中科技大学 · [@fykuang02](https://github.com/fykuang02) · 求解者

**竞赛记录**　PR [#18568](https://github.com/unitaryfoundation/qldpc-challenge/pull/18568) 于 2026 年 12 月 28 日合并。[官网记录](https://qecchallenge.com/codes/19-9-3-d.html)显示 **g = 0.118**，r = 3.4641。[合并版本](https://github.com/unitaryfoundation/qldpc-challenge/blob/e9897031c8e7cb76ea85368ba5ca40d1bd410331/codes/19-9-3-d.json)、[投稿文件](https://github.com/unitaryfoundation/qldpc-challenge/blob/2d879f8513a6e11a5108cb6013c9cea5179243e5/codes/19-9-3-d.json)与本仓库归档一致。单层分区的本地几何分为 **0.118420991**。

**[官方验证通过](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52257607739)。** [验证回执](evidence/official-receipt.json)记录了 4,092,000 次 RIS 快速搜索，未发现重量小于 3 的逻辑错误。指纹与 WL 签名均无重复，官方判定该码推进了单层二维、校验重量 8 分区的前沿。

选定版用 19 个物理比特编码 9 个逻辑比特。对 $n\le19$、$k\ge9$、$d\ge3$ 的二元 CSS 码，包括简并码，我们证明了[三个逐层下界](proof.zh-CN.md)。最大校验重量至少为 **8**。将最大重量限制在 8 时，重量三逻辑 Pauli 至少有 **62** 个。两项均取等时，重量四逻辑 Pauli 至少有 **358** 个。选定版和备选版都达到这三个下界。这里按物理 Pauli 算符计数，忽略整体相位并排除稳定子。

![19 个物理比特的单层布局和十个校验图](figures/layout.png)

## 选码依据

| 版本 | 重量三逻辑数 | 重量四逻辑数 | 可纠正双错数，共 1,539 种 | 生成树额外跳数 | p = 1% 时的失败率 |
|---|---:|---:|---:|---:|---:|
| [SAT 初始解](data/initial.json) | 62 | 382 | 732 | 3 | 0.84104% |
| [选定版](data/selected.json) | 62 | **358** | **759** | **0** | **0.81584%** |
| [备选版](data/alternative.json) | 62 | **358** | 755 | **0** | 0.81958% |

X 和 Z 校验各有 5 行，秩均为 5，十行的重量都为 8。每个五位整数表示一列，最低位对应第零行。每侧恰有 31 组三列异或为零的组合，两侧没有共同的三元组。[MILP 证书](evidence/submission-cert.json)和 [SAT 复核](evidence/sat.json)均确认码距恰为 3。

405 次尝试得到 [13 组初始解](data/seed-labels.json)。从表中初始解出发，经过 18 次 Z 列成对交换，再分别变换 X、Z 校验基，得到选定版。[109 个连通布局](data/connected-sample.json)对应 87 组有序矩阵，其中 103 个布局达到重量四下界。我们在这 103 个布局中先选可纠正双错最多者，平局时优先保留桥边更少的版本。不同有序矩阵仍可能表示等价码。另有代数构造可纠正 760 种双错，但在已测试的布局中未能使所有校验连通。详见[搜索记录](evidence/submission-note.md)。

若删除一条边会使某个校验的最近邻图断开，这条边就是桥边。对十个校验图分别计数再求和，选定版有 **87 条边，其中 39 条为桥边**。若在上述 103 个布局中优先减少桥边，则备选版有 **97 条边，其中 25 条为桥边**。选定版多纠正 4 种双错，备选版少 14 条桥边。两版的稳定子重量谱完全相同。

三个版本的最大校验直径均为 $r=3.464102066728$，最小间距为 $1.000000129809$，几何分 $g=4kd^2/(nr^4)$ 相同。按竞赛路由容差，选定版与备选版的十个校验均能沿最近邻边连通。坐标**请保留六位小数**。将选定版舍入至五位小数会使最小间距降到 0.999994212483。几何布局和解码表现均未证明全局最优。

## 与此前三个参赛码比较

| CSS 码 | 布局 | 最大校验重量 | 重量三逻辑数 | 重量四逻辑数 | 可纠正双错数 | 重量八稳定子数 |
|---|---|---:|---:|---:|---:|---:|
| [19-9-3](https://github.com/unitaryfoundation/qldpc-challenge/blob/9a89fa19101f89b813f153e024405e6ad23de6e9/codes/19-9-3.json) | 单层 | 10 | 99 | 396 | 666 | 27 |
| [19-9-3-b](https://github.com/unitaryfoundation/qldpc-challenge/blob/9a89fa19101f89b813f153e024405e6ad23de6e9/codes/19-9-3-b.json) | 无布局限制 | 9 | 66 | 384 | 704 | 6 |
| [19-9-3-c](https://github.com/unitaryfoundation/qldpc-challenge/blob/9a89fa19101f89b813f153e024405e6ad23de6e9/codes/19-9-3-c.json) | 无布局限制 | 8 | 67 | 354 | 719 | 7 |
| 选定版 | 单层 | 8 | 62 | 358 | 759 | 16 |

第一条由 @mathysrennela 提交，另两条来自 @enk100 和 Eliya Nachmani。局域 Clifford 变换和比特置换保持稳定子重量不变，末列即可区分选定版与这三条记录。第三条记录的重量四逻辑数为 354，其重量三逻辑数为 67，超出了上述条件下界的适用范围。[比较脚本](scripts/check_comparison.py)使用表中链接所指的矩阵。

## 固定恢复表下的精确比较

假设综合征读出无误，各比特独立经历退极化噪声，I、X、Y、Z 的概率依次为 $1-p,p/3,p/3,p/3$。每个综合征选择一个最小重量恢复算符。平局时先按支撑集的字典序，再按 X、Y、Z 顺序选择。[恢复表](data/recovery.json)用 X、Z 两个位掩码记录恢复算符。对于 $X^uZ^v$，将两半综合征各读作五位整数，索引为 $H_Xv+32H_Zu$。

将 1,024 个恢复算符分别与 1,024 个稳定子相乘，可恰好枚举所有能纠正的错误。若 $a_w$ 为可纠正的重量 $w$ 错误数，解码失败率为

$$1-\sum_{w=0}^{19}a_w(p/3)^w(1-p)^{19-w}.$$

**在这组恢复规则下，当 $0<p\le0.5288877768$ 时，选定版的失败率严格低于另两版。** 在 $0<p<3/4$ 内，选定版与备选版仅在 $(0.5288877768,0.5288877769)$ 内相交一次，与初始版仅在 $(0.6273988880,0.6273988881)$ 内相交一次。

取 $D(x)=\sum_w(a_w^{\rm selected}-a_w^{\rm other})x^w$，其中 $x=p/[3(1-p)]$，两版的成功率差即 $(1-p)^{19}D(x)$。令 $y=p/(3-4p)>0$，则 $x=y/(1+y)$。两次比较得到的多项式 $(1+y)^{19}D(y/(1+y))$ 均只有一次系数变号。用笛卡尔符号法则并以整数运算核对区间端点，即可确认交点的唯一性和位置。

## 复现

在本目录使用 Python 3.10 或更高版本执行下列命令。三项检查仅使用标准库，请保留断言。

```sh
python -B scripts/check.py
python -B scripts/check_comparison.py
python -B scripts/decoder.py
```

[主脚本](scripts/check.py)枚举 5,550 组可行列集合，核对矩推导、连通样本排序和参赛文件。[解码脚本](scripts/decoder.py)重建恢复表并核对交点区间。可选的 [SAT 重放](scripts/replay_sat.py)需要 `python-sat==1.9.dev15`，[绘图脚本](figures/plot.py)使用 Matplotlib。研究、程序和文档使用 Codex 中的 GPT-6 辅助完成。
