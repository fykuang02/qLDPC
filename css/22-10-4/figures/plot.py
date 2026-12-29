"""Draw the single-layer [[22,10,4]] CSS layout and both check matrices."""
import argparse
import json
import os
from itertools import combinations, product
from math import ceil, dist, floor
from pathlib import Path
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
CACHE = TemporaryDirectory(prefix=".mpl-cache-", dir=HERE)
os.environ["MPLCONFIGDIR"] = CACHE.name

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Circle, Rectangle

INK, MUTED, PALE = "#142E41", "#476071", "#E4EBF0"
BLUE, RUST, PURPLE = "#146B8C", "#AE482B", "#695093"
GREEN = "#067861"


def read_code(path):
    doc = json.loads(path.read_bytes())
    loc = doc["locality"]
    xy = [tuple(p) for p in loc["coordinates"]]
    if (len(xy) != 22 or len(set(xy)) != 22 or loc["layers"] != 1
            or any(len(p) != 2 for p in xy)):
        raise ValueError("Expected 22 distinct sites in one plane.")
    rows = {s: [set(row) for row in doc["checks"][s]] for s in "XZ"}
    if any(len(rows[s]) != 6 for s in "XZ"):
        raise ValueError("Expected six checks on each side.")
    labels = {s: [sum(1 << j for j, row in enumerate(rows[s]) if i in row)
                  for i in range(len(xy))] for s in "XZ"}
    return xy, rows, labels


def highlight(rows):
    """Choose a pair with clear examples of both exclusive and shared sites."""
    def score(pair):
        i, j = pair
        x, z = rows["X"][i], rows["Z"][j]
        return min(len(x-z), len(z-x), len(x & z)), len(x | z)
    i, j = max(product(range(6), repeat=2), key=score)
    return {"X": i, "Z": j}


def draw(path):
    xy, rows, labels = read_code(path)
    n = len(xy)
    chosen = highlight(rows)
    x, z = (rows[s][chosen[s]] for s in "XZ")
    xn, zn = (f"{s}{chosen[s]}" for s in "XZ")
    colors = [PURPLE if i in x & z else BLUE if i in x else RUST if i in z
              else PALE for i in range(n)]
    pairs = [(dist(xy[i], xy[j]), i, j) for i, j in combinations(range(n), 2)]
    spacing = min(pairs)[0]
    diam = {(s, j): max((dist(xy[u], xy[v]), u, v)
                        for u, v in combinations(sorted(row), 2))
            for s in "XZ" for j, row in enumerate(rows[s])}
    diameter, a, b = max(diam.values())
    weight = max(len(row) for side in rows.values() for row in side)

    fig = plt.figure(figsize=(16.5, 8.65), facecolor="white")
    fig.text(.038, .921, "[[22,10,4]]   •   Single-layer CSS code",
             fontsize=24, weight="bold", color=INK)
    fig.text(.038, .864, f"Each of the {n} qubits occupies a distinct site. "
             f"The heaviest check acts on {weight} qubits. "
             "The site numbers match the columns of both check matrices.",
             fontsize=13.2, color=MUTED)
    fig.text(.208, .787, "Physical qubits", ha="center", weight="bold",
             fontsize=16, color=INK)
    ax = fig.add_axes([.033, .206, .350, .554], aspect="equal")
    xs, ys = zip(*xy)
    pad = .37 * spacing
    left, right = min(xs)-pad, max(xs)+pad
    bottom, top = min(ys)-pad, max(ys)+pad
    ax.set_xlim(left, right)
    ax.set_ylim(bottom, top)
    ax.axis("off")
    for k in range(ceil(left), floor(right)+1):
        ax.axvline(k, color="#E8EFF3", lw=.9, zorder=0)
    for k in range(ceil(bottom), floor(top)+1):
        ax.axhline(k, color="#E8EFF3", lw=.9, zorder=0)
    for length, i, j in pairs:
        if length / spacing <= 1 + 1e-9:
            ax.plot(*zip(xy[i], xy[j]), color="#B1C3CE", lw=1.8, zorder=1)
    ax.plot(*zip(xy[a], xy[b]), color=GREEN, lw=2.6, ls=(0, (4, 2.3)), zorder=2)
    for i, point in enumerate(xy):
        ax.add_patch(Circle(point, .235 * spacing, facecolor=colors[i],
                            edgecolor="white", linewidth=1.3, zorder=3))
        ax.text(*point, str(i), ha="center", va="center", fontsize=11.2,
                color=INK if colors[i] == PALE else "white", weight="bold", zorder=4)
    fig.text(.208, .162, f"Maximum check diameter   {diameter:.9f}",
             ha="center", fontsize=12.5, weight="bold", color=GREEN)
    fig.text(.208, .112, f"Minimum site spacing   {spacing:.10f}",
             ha="center", fontsize=12.4, color=MUTED)

    fig.text(.684, .787, "Check matrices by qubit", ha="center",
             weight="bold", fontsize=16, color=INK)
    mx = fig.add_axes([.399, .283, .570, .474])
    mx.set_xlim(-2.38, n+5.93)
    mx.set_ylim(15.58, -1.80)
    mx.axis("off")

    def label(i, j, value, color=MUTED, size=10.5, bold=False):
        mx.text(i, j, str(value), fontsize=size, ha="center", va="center",
                color=color, weight="bold" if bold else "normal")

    label(-1.32, -1.04, "Qubit")
    label(n+.94, -1.04, "Weight")
    label(n+4.16, -1.04, "Diameter")
    for i in range(n):
        label(i, -1.04, i, INK, 10.6, True)
    for s, start, accent in [("X", 0., BLUE), ("Z", 8.35, RUST)]:
        mx.add_patch(Rectangle((-2.35, start+chosen[s]-.475), n+7.96, .95,
                               color=accent, alpha=.085, lw=0))
        for j, row in enumerate(rows[s]):
            y = start+j
            label(-1.32, y, f"{s}{j}", accent, 11, True)
            for i in range(n):
                face = colors[i] if j == chosen[s] else accent
                mx.scatter(i, y, s=68 if i in row else 8,
                           color=face if i in row else "#CCD9E0", linewidths=0)
            label(n+.94, y, len(row), INK, 11)
            label(n+4.16, y, f"{diam[s,j][0]:.5f}", INK, 10.5)
        label(-1.32, start+6.18, "Label")
        for i in range(n):
            label(i, start+6.18, labels[s][i], MUTED, 10.2)
    mx.plot([-2.34, n+5.55], [7.25, 7.25], color="#DAE3EA", lw=1)
    fig.text(.684, .269, "Large dots mark 1. Row 0 supplies the least significant bit of each label.",
             ha="center", color=MUTED, fontsize=12)
    fig.text(.684, .210, f"Highlighted checks {xn} and {zn}", ha="center",
             color=INK, fontsize=13.8, weight="bold")
    key = [(BLUE, f"{xn} only", len(x-z)), (RUST, f"{zn} only", len(z-x)),
           (PURPLE, "Both", len(x & z)), (PALE, "Neither", n-len(x | z))]
    handles = [Line2D([], [], marker="o", ms=11, color=c, ls="",
                      label=f"{descr} ({count})") for c, descr, count in key]
    fig.legend(handles=handles, loc="center", bbox_to_anchor=(.684, .157),
               frameon=False, ncol=4, fontsize=11.8, columnspacing=1.7,
               handletextpad=.35, labelcolor=INK)
    fig.text(.684, .095, f"{xn} acts on {len(x)} qubits and {zn} on {len(z)}. "
             f"Their supports share {len(x & z)} qubits.",
             ha="center", color=MUTED, fontsize=12)
    fig.text(.5, .031, "Gray edges join nearest sites. "
             f"The dashed line connects qubits {a} and {b}, a pair that attains "
             "the largest diameter across all twelve checks.",
             color=MUTED, fontsize=11.6, ha="center")
    fig.savefig(HERE / "layout.png", dpi=165, metadata={"Software": "Matplotlib"})
    plt.close(fig)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=HERE.parent / "evidence/submission.json")
    draw(parser.parse_args().input)
