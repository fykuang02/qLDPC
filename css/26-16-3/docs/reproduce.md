# Reproduction · 复现说明

Start in `css/26-16-3`. All paths below are relative to that folder. Use Python 3.10+ with assertions enabled. The first four commands require only the standard library.

以下命令从 `css/26-16-3` 运行。前四项仅用标准库。请勿用 `-O` 禁用断言。

```sh
python -B scripts/check.py
python -B runs/compare.py
python -B decoder/decoder.py --variant official 132
python -B decoder/decoder.py --variant alternate 132
```

The first command checks the two matrix pairs, 16 logical pairs per code, geometry, lists of weight-three operators, recovery tables and integer spectra. The second checks the failure comparison, including the rational lower bound for arbitrary tie breaking. The last commands yield `Y0` and `Y3 X4`. See the [decoder guide](../decoder/README.md). The optional `--write` switch of `scripts/check.py` regenerates derived tables.

首条命令校验矩阵、逻辑基、几何与错误谱，第二条检验两套恢复表的全区间比较和任意等重规则下的有理数下界。两种码的综合征位序相同，恢复表必须分别选取。

## Planar geometry · 布局

```sh
python -B runs/replay.py
python -B figures/plot_layouts.py --lang en
python -B figures/plot_layouts.py --lang zh
```

The first command replays site exchanges and displacements, penalizes spacing and diameter violations with L-BFGS-B, then refines promising placements with SLSQP. The board entry uses seed 318 and the first 1,608 steps at target 3.739. The alternative uses seed 169 and 3,193 steps at target 3.855. [Starting coordinates](../runs) are supplied. The last two commands require Matplotlib, with a CJK font for Chinese.

在 Python 3.13.18、NumPy 2.4.6、SciPy 1.17.1 下，两次复跑的最大坐标差均为零。浮点优化在不同平台上可能走不同路径。直接验证已保存坐标的整数距离不依赖优化器。绘图使用 Matplotlib 3.11.0。

## Independent distance checks · 独立距离复验

Use a checkout of [QEC Challenge at 1b2e957](https://github.com/unitaryfoundation/qldpc-challenge/tree/1b2e957b548bca666230c08afce719f3d8643d8b) with the research dependencies installed. Set `QEC` to that checkout's absolute path in a POSIX shell.

```sh
for name in official alternate
do
    python "$QEC/verify/certify.py" "data/$name.json"
    python "$QEC/verify/sat_certify.py" "data/$name.json"
done
```

Both X and Z searches exclude errors of weight below three. These local runs supplement the [mathematical proof](proof.en.md). Only the official construction has an [upstream certificate](../evidence/official-cert.json).
