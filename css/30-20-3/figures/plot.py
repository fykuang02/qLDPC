"""Plot the projected [[30,20,3]] bilayer and CSS check matrices with Matplotlib."""
import argparse
import json
import os
from collections import defaultdict
from itertools import combinations
from math import ceil, dist, floor
from pathlib import Path
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
CACHE = TemporaryDirectory(prefix=".mpl-cache-", dir=HERE)
os.environ["MPLCONFIGDIR"] = CACHE.name

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Wedge
from matplotlib.lines import Line2D


INK, MUTED, PALE = "#142E41", "#476071", "#E4EBF0"
X, Z, BOTH = "#146B8C", "#AE482B", "#695093"
GREEN = "#067861"


def parse(path):
    data = json.loads(path.read_bytes())
    xy = [tuple(p) for p in data.get("locality", data)["coordinates"]]
    ids = range(len(xy))
    if "checks" in data:
        rows = data["checks"]
    else:
        # Also accept an intermediate layout with low-bit-first column integers.
        rows = {s: [[i for i in ids if labels[i] >> j & 1]
                    for j in range(max(labels).bit_length())]
                for s, labels in (("X", data["x"]), ("Z", data["z"]))}
    sites = defaultdict(list)
    for i, point in enumerate(xy):
        sites[point].append(i)
    if len(xy) != 30 or any(len(pair) != 2 for pair in sites.values()):
        raise ValueError("Expected 30 qubits with two qubits at each site.")
    labels = {s: [sum(1 << j for j, row in enumerate(rows[s]) if i in row)
                  for i in ids] for s in "XZ"}
    swaps = 0
    for pair in sites.values():
        before, after = ([labels[s][i] for i in pair] for s in "XZ")
        if sorted(before) != sorted(after):
            raise ValueError("The two label sets differ at a site.")
        swaps += before != after
    return xy, rows, labels, sites, swaps


def draw(path):
    xy, rows, labels, sites, swaps = parse(path)
    ids = range(len(xy))
    doubled = sum(len(pair) == 2 for pair in sites.values())
    x0, z0 = set(rows["X"][0]), set(rows["Z"][0])
    colors = {i: BOTH if i in x0 & z0 else X if i in x0 else Z if i in z0 else PALE
              for i in ids}
    sep = min(dist(p, q) for p, q in combinations(sites, 2))
    diameter, a, b = max((dist(xy[i], xy[j]), i, j)
                         for side in "XZ" for row in rows[side]
                         for i, j in combinations(row, 2))
    fig = plt.figure(figsize=(17.1, 8.65), facecolor="white")
    fig.text(.037, .920, "[[30,20,3]]   •   Two qubits per site",
             color=INK, fontsize=24, weight="bold")
    fig.text(.037, .864, f"{len(xy)} qubits occupy {len(sites)} sites. "
             f"The X and Z column labels trade places at {swaps} sites. "
             "Each X check covers the same sites as its corresponding Z check.",
             fontsize=13.3, color=MUTED)
    fig.text(.200, .787, "Projected qubit positions", fontsize=16, weight="bold",
             color=INK, ha="center")
    ax = fig.add_axes([.038, .213, .324, .548], aspect="equal")
    # Fit the submitted positions without changing the aspect ratio.
    xs, ys = zip(*sites)
    padding = .46 * sep
    left, right = min(xs) - padding, max(xs) + padding
    low, high = min(ys) - padding, max(ys) + padding
    ax.set_xlim(left, right)
    ax.set_ylim(low, high)
    ax.axis("off")
    for t in range(ceil(left), floor(right) + 1):
        ax.axvline(t, color="#E8EFF3", lw=.9, zorder=0)
    for t in range(ceil(low), floor(high) + 1):
        ax.axhline(t, color="#E8EFF3", lw=.9, zorder=0)
    for p, q in combinations(sites, 2):
        if dist(p, q) / sep <= 1 + 1e-9:
            ax.plot(*zip(p, q), color="#B1C3CE", lw=1.8, zorder=1)
    ax.plot(*zip(xy[a], xy[b]), color=GREEN, lw=2.6, ls=(0, (4, 2.3)), zorder=2)
    for point, pair in sites.items():
        for j, i in enumerate(pair):
            ax.add_patch(Wedge(point, .345 * sep, j*180, (j+1)*180,
                               facecolor=colors[i], edgecolor="white",
                               linewidth=1.3, zorder=3))
            dy = (.137 if j == 0 else -.137) * sep
            ax.text(point[0], point[1]+dy, str(i), ha="center", va="center",
                    color=INK if colors[i] == PALE else "white", fontsize=11.4,
                    weight="bold", zorder=4)
    fig.text(.200, .178, f"{doubled} sites   ·   2 qubits per site",
             fontsize=12.8, ha="center", color=INK, weight="bold")
    fig.text(.200, .131, f"Maximum check diameter   {diameter:.9f}", fontsize=12.3,
             ha="center", color=GREEN)
    fig.text(.200, .093, f"Minimum site spacing   {sep:.9f}", fontsize=12.3,
             ha="center", color=MUTED)

    fig.text(.676, .787, "Check matrices by qubit", fontsize=16, weight="bold",
             color=INK, ha="center")
    mx = fig.add_axes([.390, .283, .575, .474])
    mx.set_xlim(-2.5, len(xy)+4.55)
    mx.set_ylim(13.58, -1.80)
    mx.axis("off")
    def label(x, y, text, color=MUTED, size=10.2, bold=False):
        mx.text(x, y, str(text), fontsize=size, ha="center", va="center", color=color,
                weight="bold" if bold else "normal")
    n = len(xy)
    label(-1.42, -1.04, "Qubit")
    label(n+1.15, -1.04, "Weight")
    label(n+3.57, -1.04, "Sites")
    for i in ids:
        label(i, -1.04, i, INK, 10.6, True)
    for side, offset, accent in [("X", 0., X), ("Z", 7.35, Z)]:
        mx.add_patch(Rectangle((-2.45, offset-.475), n+6.96, .95,
                               color=accent, alpha=.085, lw=0))
        for j, row in enumerate(rows[side]):
            y = offset+j
            label(-1.42, y, side+str(j), accent, 11, True)
            for i in ids:
                on = i in row
                face = (colors[i] if j == 0 else accent) if on else "#CCD9E0"
                mx.scatter(i, y, s=68 if on else 8, color=face, linewidths=0)
            label(n+1.15, y, len(row), INK, 11)
            label(n+3.57, y, len({xy[i] for i in row}), INK, 11)
        label(-1.42, offset+5.18, "Label")
        for i in ids:
            label(i, offset+5.18, labels[side][i], MUTED, 9.65)
    mx.plot([-2.44, n+4.45], [6.25, 6.25], color="#DAE3EA", lw=1)
    fig.text(.676, .269, "Large dots mark 1. The first row supplies the least significant bit of each label.",
             ha="center", color=MUTED, fontsize=12)
    fig.text(.676, .210, "Highlighted checks X0 and Z0", ha="center",
             color=INK, fontsize=13.8, weight="bold")
    key = [(X, "X0 only", len(x0-z0)), (Z, "Z0 only", len(z0-x0)),
           (BOTH, "Both", len(x0&z0)), (PALE, "Neither", n-len(x0|z0))]
    handles = [Line2D([], [], marker="o", ms=11, color=c, ls="",
                      label=f"{desc} ({count})") for c, desc, count in key]
    fig.legend(handles=handles, loc="center", bbox_to_anchor=(.676, .157),
               frameon=False, ncol=4, fontsize=12, columnspacing=1.8,
               handletextpad=.35, labelcolor=INK)
    fig.text(.676, .092, f"Each highlighted check acts on {len(x0)} qubits at "
             f"{len({xy[i] for i in x0})} sites. Their supports share {len(x0&z0)} qubits.",
             ha="center", color=MUTED, fontsize=12)
    fig.text(.5, .028, "Each circle shows two qubits at one site, with the smaller index on top. "
             "Gray edges join nearest sites. The dashed line marks the largest check diameter.",
             color=MUTED, fontsize=11.5, ha="center")
    fig.savefig(HERE/"layout.png", dpi=165, metadata={"Software": "Matplotlib"})
    plt.close(fig)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=HERE.parent/"evidence/submission.json")
    draw(parser.parse_args().input)
