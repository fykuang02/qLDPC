# 单层 [[20,10,3]] CSS 码

[English](README.md) · [集中仓库](../../README.zh-CN.md) · [最优性证明](proof.zh-CN.md) · [矩阵与坐标](evidence/submission.json)

Feng-Yuan Kuang · 华中科技大学 · [@fykuang02](https://github.com/fykuang02) · 求解者

**竞赛记录**　PR [#18452](https://github.com/unitaryfoundation/qldpc-challenge/pull/18452) 于 2026 年 12 月 28 日合并。[官网记录](https://qecchallenge.com/codes/20-10-3-c.html)显示 **g = 0.106**，r = 3.6056。[合并版本](https://github.com/unitaryfoundation/qldpc-challenge/blob/ca0421293de7a11b389fbd9d0e34b8b4b0d9d1bd/codes/20-10-3-c.json)、[投稿文件](https://github.com/unitaryfoundation/qldpc-challenge/blob/30e25e6f914b6638dca2b96794346d8f20ac313c/codes/20-10-3-c.json)与本仓库归档一致。单层分区的本地几何分为 **0.106508820**。

**[官方验证通过](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52164396355)。** [验证回执](evidence/official-receipt.json)记录了 4,110,000 次 RIS 快速搜索，未发现重量小于 3 的逻辑错误。指纹与 WL 签名均无重复，官方判定该码推进了单层二维、校验重量 8 分区的前沿。

20 个物理比特编码 10 个逻辑比特。对于 $n\le20$、$k\ge10$、$d\ge3$ 的二元 CSS 码，选定版依次达到了[三个紧下界](proof.zh-CN.md)。最大校验重量最小为 **8**。在此重量上限下，重量三逻辑 Pauli 数至少为 **80**。前两项均取等时，重量四逻辑 Pauli 数至少为 **451**。这里逐个计算物理 Pauli 算符，忽略整体相位，排除稳定子。

![20 个物理比特的单层布局与十行校验矩阵](figures/layout.png)

## 三个版本如何取舍

| 版本 | 重量三逻辑错误 | 重量四逻辑错误 | 可纠正双错，共 1,710 种 | 最小生成树额外跳数 | p = 1% 时的失败率 |
|---|---:|---:|---:|---:|---:|
| [初始 SAT 解](data/initial.json) | 80 | 475 | 729 | 7 | 1.00925% |
| [选定版](data/selected.json) | 80 | **451** | **761** | **0** | **0.97968%** |
| [备选版](data/alternative.json) | 80 | **451** | 757 | **0** | 0.98337% |

X 和 Z 各五行校验，每行重量为八，合计秩为十。每列用一个五比特整数表示，最低位对应第零行。两侧各有 40 个异或和为零的三元组，支撑没有重合。[MILP 证书](evidence/submission-cert.json)与 [SAT 检验](evidence/sat.json)都确认精确码距为三。

归档包含 [52 组起始标签](data/seed-labels.json)以及 [132 个连通布局](data/connected-sample.json)，对应 62 组有序矩阵。不同列次序可能表示等价码。94 个布局达到重量四下界。我们在其中先选可纠正双错最多的方案，平局时优先选择桥边少的布局。从种子 `13_0_78` 出发，经过 14 次成对交换 Z 列得到选定矩阵。搜索中另一组矩阵可纠正 765 种双错，但有 459 种重量四逻辑错误。我们优先选取三个下界同时取等的版本。[研究说明](evidence/submission-note.md)记录了检索方法和局限。

一行校验的最近邻图中，删去后会使该图断开的边称为桥边。十行分别计数，选定版的 98 条边中有 23 条桥边。在同一批 94 个布局中，备选版的桥边最少，99 条边中有 22 条桥边。它比选定版少一条桥边，代价是少纠正四种双错。这两版的稳定子重量分布完全相同，说明只看该分布无法确定双错纠正数。

三版的最大校验直径均为 $r=3.605551745617$，最小间距均为 $1.000000129809$。几何分按 $4kd^2/(nr^4)$ 计算。按照竞赛工具的路由容差，选定版与备选版的所有校验均可沿最近邻连通，无需额外跳数。**坐标请保留六位小数**，选定版舍入到五位时，最小间距降至 0.999994212483。几何布局和解码表现尚无全局最优性证明。

## 与已有同参数码的区别

[@enk100 和 Eliya Nachmani 的非受限分区 GALA 码](https://github.com/unitaryfoundation/qldpc-challenge/blob/9a89fa19101f89b813f153e024405e6ad23de6e9/codes/20-10-3-b.json)参数与最大校验重量相同，也有 80 种重量三逻辑错误。该码有 **65** 个重量 12 的稳定子，选定版只有 **64** 个。比特置换与局部 Clifford 门保持这个数量，故二者在这些操作下不等价。[对比脚本](scripts/check_comparison.py)还算出已有参照码包含 455 种重量四逻辑错误，可纠正 747 种双错。

## 退极化噪声下的精确比较

假设综合征测量无误，各比特独立发生退极化噪声。I、X、Y、Z 的概率分别为 $1-p,p/3,p/3,p/3$。每个综合征选最低重量的恢复算符，平局时先按支撑的字典序，再按 X、Y、Z 的次序选取。[解码表](data/recovery.json)用 X、Z 两个位掩码保存恢复算符。对于 $X^uZ^v$，把 $H_Xv$ 和 $H_Zu$ 分别读成五比特整数，以前者加上后者的 32 倍作为索引。

1,024 个恢复算符分别乘以 1,024 个稳定子，得到全部可纠正的错误。令 $a_w$ 为其中重量 $w$ 的个数，失败率为

$$1-\sum_{w=0}^{20}a_w(p/3)^w(1-p)^{20-w}.$$

使用上述解码规则时，**在整个 $0<p<3/4$ 区间，选定版的失败率都低于初版与备选版**。令 $D(x)=\sum_w(a_w^{\rm selected}-a_w^{\rm other})x^w$，其中 $x=p/[3(1-p)]$。成功率差为 $(1-p)^{20}D(x)$。令 $y=p/(3-4p)>0$，则 $x=y/(1+y)$。两组比较中的多项式 $(1+y)^{20}D(y/(1+y))$ 从二次到十七次的系数都严格为正，其余系数为零。[解码复核程序](scripts/decoder.py)使用整数运算核验了全部系数。

## 复现

在本目录下使用 Python 3.10 或更高版本运行以下命令，保留断言。三项检查只依赖标准库。

```sh
python -B scripts/check.py
python -B scripts/check_comparison.py
python -B scripts/decoder.py
```

[构造复核](scripts/check.py)枚举所有合法列集，验证四阶矩证明，重建并排序连通样本，核对竞赛文件。安装 `python-sat==1.9.dev15` 后可[重放初始 SAT 解](scripts/replay_sat.py)。安装 Matplotlib 后可[重绘布局](figures/plot.py)。研究、代码和文档由 Codex 中的 GPT-6 协助完成。
