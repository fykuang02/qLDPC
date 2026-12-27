# 26 个物理比特、16 个逻辑比特与 180 个最小重量逻辑算符

**Feng-Yuan Kuang** · 华中科技大学 · [@fykuang02](https://github.com/fykuang02)

[集中仓库](../../README.zh-CN.md) · [English](README.md) · [完整证明](proof.md) · [解码表](decoder/README.md) · [复现](docs/reproduce.md) · [25 比特码](../25-15-3/README.zh-CN.md) · [其他矩阵](variants/README.md)

这两个二元 CSS 码都能纠正任意单比特错误，都只需五行 X 校验与五行 Z 校验。它们的列集合和配对不同。**上榜版的布局更紧凑，备选版同时达到两项可证明的下界。**

1. 对满足 $n\le26,\ k\ge16,\ d\ge3$ 的二元 CSS 码，最大校验重量至少为 **12**，允许简并。
2. 再要求最大校验重量不超过 12，则忽略整体相位后，重量三逻辑 Pauli 算符至少有 **180** 个。备选版恰有 180 个。

## 官方上榜记录

[PR #17197](https://github.com/unitaryfoundation/qldpc-challenge/pull/17197) 于北京时间 2026 年 12 月 25 日 02:32:38 合并。[QEC Challenge 官网](https://qecchallenge.com/codes/26-16-3.html) 显示几何分 **0.109**、最大校验直径 **3.7727**、效率 $kd^2/n=5.53846$。2026 年 12 月 27 日复核时，[官方索引](https://qecchallenge.com/codes/_index.json) 标记为 `exact`，两个基底的距离均为 3。[合并时的码文件](https://github.com/unitaryfoundation/qldpc-challenge/blob/eab53844367a569bcf0650ac54816b04f2a0ae6f/codes/26-16-3.json)和[证书](evidence/official-cert.json)均已保留。

按[官网坐标](https://qecchallenge.com/codes/26-16-3.json)复算，上榜版的 $g=4kd^2/(nr^4)=0.1093526836$。两版共同占用同一竞赛参数点。备选码独立提供[本地 MILP 与 SAT 求解记录](evidence/local-solvers.json)，没有另行投稿。

| 指标 | [上榜版](data/official.json) | [备选版](data/alternate.json) |
|---|---:|---:|
| 最大校验重量 | 12 | 12 |
| 重量三 XXX / YYY / ZZZ | 90 / 23 / 90 | 90 / 0 / 90 |
| 重量三逻辑算符总数 | [203](data/official/weight3.csv) | [**180**](data/alternate/weight3.csv) |
| 重量至多二的综合征数 | **992** | 981 |
| 2,925 种双比特错误中可纠正的种数 | **913** | 902 |
| 最大校验直径 | **3.772723** | 3.975895 |
| 单层几何分，复算 | **0.109353** | 0.088656 |

![两组单层布局使用同一坐标尺度，标出达到最大直径的校验与端点](figures/layout-comparison.png)

## 180 从何而来

每一侧都必须选用 26 个互异非零的五位列标签。重量上限 12 迫使被删的五个标签在每一位上最多只有一个零，因此其中没有异或和为零的三元组。容斥得到两侧各剩 90 个零和三元组。若同一组三个位置同时满足两侧条件，还会多出一个 YYY。备选码消除了全部交集。

## 解码之后的差别

重量三逻辑算符衡量漏检风险。恢复后的整块失败率还取决于不同双比特错误是否给出相同综合征。按[随附的解码表](decoder/README.md)，假定各比特独立退极化、综合征读出无误，计算[完整成功及失败谱](evidence/spectrum.json)得到下表。

| 每比特错误率 | 上榜版整块失败率 | 备选版整块失败率 |
|---|---:|---:|
| 0.1% | 0.0220806% | 0.0221999% |
| 1% | 1.9752092% | 1.9847796% |
| 5% | 30.1776265% | 30.2652801% |

[第五节](proof.md)证明，使用随附的两份恢复表时，上榜版在 $0<p<3/4$ 的整块失败率严格较低。在 $0<p\le1/2$，这一结论对任意联合最小重量恢复的等重选择都成立。这里不主张几何布局、解码性能或电路级性能达到全局最优。

## 使用数据

在本目录运行以下命令，以下四条命令只需要 Python 3.10 或更高版本的标准库。

```sh
python scripts/check.py
python runs/compare.py
python decoder/decoder.py --variant official 132
python decoder/decoder.py --variant alternate 132
```

同一编号 132 在上榜版对应 `Y0`，在备选版对应 `Y3 X4`。请按[上榜版数据](data/official)与[备选版数据](data/alternate)分别使用各自的矩阵、位置表、16 对逻辑算符与解码表。

本工作使用 Codex 中的 GPT-6 辅助研究与写作。引用时请注明本目录的提交号和 [QEC Challenge 的来源版本](docs/sources.md)。
