# Single-layer layouts for 25 qubits

[English PNG](layout-comparison-en.png) · [中文 PNG](layout-comparison.png) · [中文 SVG](layout-comparison.svg)

Run the following commands in this directory with Python and Matplotlib.

```sh
python -B plot_layouts.py --lang en
python -B plot_layouts.py --lang zh
```

The English PNG uses DejaVu Sans, bundled with Matplotlib. The Chinese PNG and SVG require a Chinese font such as Microsoft YaHei or Noto Sans CJK SC to regenerate. The SVG stores text as paths. The reference images were rendered with Python 3.14 and Matplotlib 3.10.8.

The panels use the coordinates in [original.json](../data/original.json), [compact.json](../data/compact.json) and [alternate.json](../data/alternate.json), in that order. The baseline and compact layouts share both check matrices. The variant retains the X checks and changes the Z checks.

The maximum check diameter is the largest Euclidean separation of any pair of qubits in a common X or Z check. Minimum spacing uses all 300 pairs. In each panel, teal marks the 11 qubits in one Z check attaining the maximum diameter. Orange rings mark the farthest pair. The segment shows their separation. All indices start at zero.

## 单层布局对比图

在本目录运行 `python -B plot_layouts.py --lang zh` 生成中文版 PNG 和 SVG。中文绘图需要微软雅黑或 Noto Sans CJK SC 等字体。SVG 已将文字转为路径，阅读时无需安装字体。使用 `--lang en` 可生成英文版 PNG，无需中文字体。

三图依次展示基准布局、紧凑布局和新码。脚本直接读取原坐标，横纵轴均为 −3.2 至 3.2。量子比特编号与校验行号均从 0 开始。

最大校验直径取每条 X、Z 校验支撑内两点欧氏距离的最大值，最小点间距取全体 300 对量子比特的最小距离。每幅图选出一条达到最大直径的 Z 校验。深色圆点表示这条校验的 11 个量子比特，橙环标出最远的一对。橙线仅表示几何距离。图中直径保留 6 位小数，最小点间距保留 10 位。脚本在终端打印 12 位小数供复核。
