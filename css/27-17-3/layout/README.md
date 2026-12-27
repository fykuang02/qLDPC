# Reproduce the 27-qubit layout

Run here with Python, NumPy and SciPy. The reference run used Python 3.14, NumPy 2.4.3 and SciPy 1.17.1. Both commands run offline and leave the input files unchanged.

```sh
python -B replay.py
python -B replay.py --full
```

The first command starts from the [nine-decimal coordinates](top1010230.csv), one qubit per row in zero-based order. It reads the check supports from the [candidate](../data/candidate.json). SLSQP minimizes the largest squared check diameter subject to unit minimum spacing. The script rescales the optimum to minimum spacing 1.000002, rounds to twelve decimals, then compares all 54 components against the candidate. The reference run matched 54 of 54 values exactly, with minimum spacing 1.000001999999 and maximum diameter 3.836237420502.

The second command also replays the search that produced the checkpoint.

| Stage | Seed | Steps | Soft diameter target |
|---|---:|---:|---:|
| Anneal swaps and point displacements | 121 | 1,596 | 3.82 |
| Perturb near-active pair constraints | 503 | 85 | 3.695 |
| Refine with the selected check supports | 1,010,230 | 1 | 3.704 |

The initial [coordinates](sited27.csv) and [column labels](sited27.json) define an earlier geometric seed. The first two stages use those labels. The last stage uses the selected candidate matrices directly. The separate combinatorial search for these labels is outside this replay.

Each stage employs L-BFGS-B on squared spacing and diameter violations and SLSQP for constrained refinement. The step counts include the selected moves at zero-based iterations 1595, 84 and 0. These are prefixes of the original search runs. The full replay checks all 54 checkpoint components before the final refinement. Floating-point solvers may follow different paths across library versions. The comparison is exact and reports any discrepancy.

## 中文说明

在本目录运行 `python -B replay.py`，从九位小数初值复现最后一次坐标精修。加上 `--full` 可从早期布局重放三段几何搜索，种子及迭代次数见上表。前两段沿用初始列标签，第三段直接采用主候选的校验矩阵。脚本只重放几何过程。

脚本在九位小数中间结果和最终坐标处分别逐项核对。参考环境下，两次比较的 54 个分量全部相等。最后一次优化把最小间距放大到 1.000002，保留十二位小数，以便坐标再舍入到六位小数后仍满足间距限制。该布局尚未证明全局最优。
