"""Plot two single-layer qubit layouts in a shared Euclidean frame."""

import argparse
import json
import math
import os
from itertools import combinations
from pathlib import Path
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data"
_mpl_cache = TemporaryDirectory(dir=HERE, prefix=".mpl-cache-")
os.environ["MPLCONFIGDIR"] = _mpl_cache.name

import matplotlib as mpl

mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.lines import Line2D
from matplotlib.patches import Circle


def chinese_font(bold=False):
    candidates = [
        "Microsoft YaHei",
        "Noto Sans CJK SC",
        "Source Han Sans SC",
        "PingFang SC",
        "WenQuanYi Zen Hei",
        "SimHei",
    ]
    for name in candidates:
        try:
            path = fm.findfont(
                fm.FontProperties(family=name, weight="bold" if bold else "normal"),
                fallback_to_default=False,
            )
            return fm.FontProperties(fname=path)
        except ValueError:
            continue
    raise RuntimeError(
        "The Chinese labels require a Chinese font, e.g. Microsoft YaHei or Noto Sans CJK SC"
    )


mpl.rcParams.update(
    {
        "svg.fonttype": "path",
        "svg.hashsalt": "css26-geometric-comparison",
        "font.family": "DejaVu Sans",
        "axes.unicode_minus": True,
    }
)
W, H = 13.0, 8.05
INK, MUTED = "#142E41", "#476071"
BLUE, DARK_BLUE = "#006F82", "#00596A"
ORANGE, LIGHT = "#D54F19", "#E9EFF3"
GRID, AXIS = "#E5EBEE", "#BBCAD2"

LABELS = {
    "zh": {
        "title": "26 个量子比特的单层布局",
        "legend": ("所示 Z 校验的支撑", "其余量子比特", "最大直径及端点"),
        "panels": ("上榜版", "最少重量三逻辑算符版"),
        "diameter": "最大校验直径  r",
        "spacing": "单层几何分  g",
        "scale": "两图采用相同尺度，刻度间隔为 1。量子比特与校验行均从 0 开始编号。每幅图标出一条达到最大直径的 Z 校验。",
        "changes": "两版各有 5 行 X 校验和 5 行 Z 校验。图中橙色线段连接同一校验内距离最远的两个比特。",
    },
    "en": {
        "title": "Single-layer layouts for 26 qubits",
        "legend": ("Z check support", "Other qubits", "Maximum diameter"),
        "panels": ("Board entry", "Minimum triples"),
        "diameter": "Max. check diameter  r",
        "spacing": "Geometric score  g",
        "scale": "Both panels use a unit grid and zero-based indices. The highlighted Z check attains the maximum diameter.",
        "changes": "Each code has five X and five Z checks. The orange line connects a farthest pair within a check.",
    },
}


def layout(name):
    doc = json.loads((DATA / f"{name}.json").read_text(encoding="utf-8-sig"))
    pts = doc["locality"]["coordinates"]
    assert doc["locality"]["layers"] == 1 and len(pts) == 26 and all(len(p) == 2 for p in pts)

    def pairs(row):
        for a, b in combinations(row, 2):
            yield math.dist(pts[a], pts[b]), a, b

    spacing = min(pairs(range(len(pts))))[0]
    diameters = {
        (side, i): max(pairs(row))
        for side, rows in doc["checks"].items()
        for i, row in enumerate(rows)
    }
    # Draw a maximizing Z check, including when there is an X/Z tie.
    r = max(d[0] for d in diameters.values())
    side, i = max((key for key in diameters if key[0] == "Z"), key=lambda key: diameters[key][0])
    d, a, b = diameters[side, i]
    if abs(d - r) > 1.0e-12:
        raise ValueError(f"{name}: maximum Z-check diameter differs from overall maximum")
    print(f"{name:10s} r={r:.12f}   spacing={spacing:.12f}   Z[{i}]   ({a},{b})")
    return pts, doc["checks"][side][i], i, a, b, r, spacing


def draw(lang="zh"):
    labels = LABELS[lang]
    if lang == "zh":
        cn_regular, cn_bold = chinese_font(), chinese_font(True)
    fig = plt.figure(figsize=(W, H), facecolor="white")

    def caption(x, y, text, size=12, color=INK, bold=False, align="left", cn=True):
        options = (
            {"fontproperties": cn_bold if bold else cn_regular}
            if cn and lang == "zh"
            else {"fontweight": "bold" if bold else "normal"}
        )
        fig.text(x / W, y / H, text, ha=align, va="center", color=color, fontsize=size, **options)

    def rule(x, x2, y, color=GRID, width=0.9):
        fig.add_artist(
            Line2D(
                (x / W, x2 / W),
                (y / H, y / H),
                color=color,
                linewidth=width,
                transform=fig.transFigure,
                solid_capstyle="round",
            )
        )

    def key(x, y, kind, txt):
        color = {"member": BLUE, "other": LIGHT, "span": ORANGE}[kind]
        if kind == "span":
            rule(x - 0.12, x + 0.12, y, color, 1.8)
        for v in [x - 0.12, x + 0.12] if kind == "span" else [x]:
            fig.add_artist(
                Line2D(
                    [v / W],
                    [y / H],
                    transform=fig.transFigure,
                    marker="o",
                    markerfacecolor="white" if kind == "span" else color,
                    markeredgecolor=AXIS if kind == "other" else color,
                    markeredgewidth=1.3,
                    ms=5.8 if kind == "span" else 10,
                )
            )
        caption(x + (0.25 if kind == "span" else 0.16), y, txt, 11, MUTED)

    caption(0.49, 7.65, labels["title"], 20, bold=True)
    centers = (6.65, 8.95, 10.83) if lang == "zh" else (6.20, 8.45, 10.39)
    for x, kind, legend in zip(centers, ("member", "other", "span"), labels["legend"]):
        key(x, 7.63, kind, legend)
    rule(0.49, 12.51, 7.28, AXIS)
    rows = zip(("official", "alternate"), labels["panels"])
    for panel, (name, title) in enumerate(rows):
        pts, support, row, a, b, r, s = layout(name)
        x = 0.83 + panel * 6.25
        side = 4.85
        caption(x, 7.05, f"({chr(97 + panel)})", 13, BLUE, True, cn=False)
        caption(x + 0.39, 7.05, title, 14, bold=True)
        caption(x + side, 7.05, f"Z[{row}]    ({a}, {b})", 11.2, MUTED, align="right", cn=False)
        ax = fig.add_axes([x / W, 1.98 / H, side / W, side / H])
        ax.set(xlim=(-3.5, 3.5), ylim=(-3.5, 3.5), aspect="equal")
        ax.set_xticks(range(-3, 4))
        ax.set_yticks(range(-3, 4))
        ax.tick_params(length=0, pad=5, labelsize=9.1, colors=MUTED)
        for spine in ax.spines.values():
            spine.set_linewidth(0.85)
            spine.set_color(AXIS)
        for t in range(-3, 4):
            for line in (ax.axvline, ax.axhline):
                line(t, zorder=0, lw=0.8, color=AXIS if t == 0 else GRID)
        x1, y1 = pts[a]
        x2, y2 = pts[b]
        ax.plot([x1, x2], [y1, y2], zorder=1, color=ORANGE, lw=2.2)
        for k, (u, v) in enumerate(pts):
            member = k in support
            edge = DARK_BLUE if member else "#B9CAD4"
            if k in (a, b):
                ax.add_patch(
                    Circle((u, v), 0.301, lw=1.9, edgecolor=ORANGE, facecolor="white", zorder=3)
                )
            ax.add_patch(
                Circle(
                    (u, v),
                    0.234,
                    linewidth=0.9,
                    edgecolor=edge,
                    facecolor=BLUE if member else LIGHT,
                    zorder=4,
                )
            )
            ax.text(
                u,
                v,
                str(k),
                ha="center",
                va="center",
                fontsize=10.4,
                weight="bold" if member else "medium",
                zorder=5,
                color="white" if member else INK,
            )
        caption(x, 1.64, labels["diameter"], 12, bold=True)
        caption(x + side, 1.64, f"{r:.6f}", 15.8, BLUE, True, align="right", cn=False)
        caption(x, 1.22, labels["spacing"], 11.3, MUTED)
        caption(x + side, 1.22, f"{4 * 16 * 9 / (26 * r**4):.8f}", 12, MUTED, align="right", cn=False)
    rule(0.49, 12.51, 0.89, AXIS)
    caption(0.49, 0.55, labels["scale"], 11, MUTED)
    caption(0.49, 0.25, labels["changes"], 11, MUTED)
    stem = HERE / ("layout-comparison" if lang == "zh" else "layout-comparison-en")
    if lang == "zh":
        fig.savefig(stem.with_suffix(".svg"), metadata={"Date": None, "Title": labels["title"]})
        svg = stem.with_suffix(".svg")
        lines = svg.read_text(encoding="utf-8").splitlines()
        svg.write_text("".join(line.rstrip() + "\n" for line in lines), encoding="utf-8", newline="\n")
    fig.savefig(stem.with_suffix(".png"), dpi=240)
    plt.close(fig)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--lang", choices=tuple(LABELS), default="zh", help="Label language (default zh)"
    )
    draw(parser.parse_args().lang)
