"""Draw the two-layer [[55,43,3]] layout and CSS check matrices."""
import argparse
import json
import os
from itertools import combinations, product
from math import dist
from pathlib import Path
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
CACHE = TemporaryDirectory(prefix=".mpl-cache-", dir=HERE)
os.environ["MPLCONFIGDIR"] = CACHE.name

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Circle, FancyBboxPatch, Rectangle

INK, MUTED, PALE = "#142E41", "#476071", "#E4EBF0"
BLUE, RUST, PURPLE = "#146B8C", "#AE482B", "#695093"
GREEN = "#067861"


def read_code(path):
    doc = json.loads(path.read_bytes())
    loc = doc["locality"]
    xy = [tuple(point) for point in loc["coordinates"]]
    sites = {}
    for i, point in enumerate(xy):
        sites.setdefault(point, []).append(i)
    if (len(xy) != 55 or loc["layers"] != 2 or any(len(p) != 2 for p in sites)
            or len(sites) != 28 or max(map(len, sites.values())) > 2):
        raise ValueError("Expected 55 qubits at 28 sites in two layers.")
    rows = {s: [set(row) for row in doc["checks"][s]] for s in "XZ"}
    if any(len(rows[s]) != 6 for s in "XZ"):
        raise ValueError("Expected six checks on each side.")
    labels = {s: [sum(1 << j for j, row in enumerate(rows[s]) if i in row)
                  for i in range(len(xy))] for s in "XZ"}
    return xy, sites, rows, labels


def highlight(rows, diam):
    """Include a longest check and balance the four legend categories."""
    longest = max(item[0] for item in diam.values())

    def score(pair):
        i, j = pair
        x, z = rows["X"][i], rows["Z"][j]
        spans = max(diam["X", i][0], diam["Z", j][0]) == longest
        return spans, min(len(x-z), len(z-x), len(x & z), 55-len(x | z)), len(x | z)

    i, j = max(product(range(6), repeat=2), key=score)
    return {"X": i, "Z": j}


def draw_sites(fig, xy, sites, a, b, colors):
    """Each capsule is centered at the actual site, including for singletons."""
    pairs = [(dist(p, q), p, q) for p, q in combinations(sites, 2)]
    spacing = min(pairs)[0]
    ax = fig.add_axes([.028, .227, .354, .526], aspect="equal")
    xs, ys = zip(*sites)
    width = max(xs) - min(xs) + 1.05 * spacing
    height = max(ys) - min(ys) + .70 * spacing
    ax.set_xlim(min(xs) - .525 * spacing, max(xs) + .525 * spacing)
    ax.set_ylim(min(ys) - .35 * spacing, max(ys) + .35 * spacing)
    ax.axis("off")
    for length, p, q in pairs:
        if length <= spacing * (1 + 1e-9):
            ax.plot(*zip(p, q), color="#B1C3CE", lw=1.8, zorder=1)
    ax.plot(*zip(xy[a], xy[b]), color=GREEN, lw=2.6, ls=(0, (4, 2.3)), zorder=2)

    # Keep the printed digits inside their discs at any layout aspect ratio.
    unit_pt = 72 * spacing * min(.354 * fig.get_figwidth() / width,
                                 .526 * fig.get_figheight() / height)
    font = min(12.3, .19 * unit_pt)
    radius, offset = .226 * spacing, .205 * spacing
    for (sx, sy), ids in sites.items():
        half = (len(ids) - 1) * offset
        endpoint = a in ids or b in ids
        frame = FancyBboxPatch(
            (sx - half - radius, sy - radius), 2 * (half + radius), 2 * radius,
            boxstyle=f"round,pad=0,rounding_size={radius}",
            facecolor="white", edgecolor=GREEN if endpoint else "#91AABA", lw=2.3 if endpoint else 1.25, zorder=3)
        ax.add_patch(frame)
        for slot, i in enumerate(ids):
            center = (sx - half + 2 * slot * offset, sy)
            ax.add_patch(Circle(center, .190 * spacing, facecolor=colors[i],
                                edgecolor="none", zorder=4))
            ax.text(*center, str(i), ha="center", va="center", fontsize=font,
                    color=INK if colors[i] == PALE else "white", weight="bold", zorder=5)
    return spacing


def draw(path):
    xy, sites, rows, labels = read_code(path)
    n = len(xy)
    diam = {(s, j): max((dist(xy[u], xy[v]), u, v)
                        for u, v in combinations(sorted(row), 2))
            for s in "XZ" for j, row in enumerate(rows[s])}
    chosen = highlight(rows, diam)
    diameter, a, b, longest = max((*diam[s, chosen[s]], f"{s}{chosen[s]}") for s in "XZ")
    x, z = (rows[s][chosen[s]] for s in "XZ")
    xn, zn = (f"{s}{chosen[s]}" for s in "XZ")
    colors = [PURPLE if i in x & z else BLUE if i in x else RUST if i in z
              else PALE for i in range(n)]

    fig = plt.figure(figsize=(17.2, 8.85), facecolor="white")
    fig.text(.038, .921, "[[55,43,3]]   •   Two-layer CSS code",
             fontsize=24, weight="bold", color=INK)
    fig.text(.038, .864, f"The {n} physical qubits occupy {len(sites)} sites across two layers. "
             "Each numbered disc identifies one qubit and its column in both check matrices.",
             fontsize=13.2, color=MUTED)
    fig.text(.205, .787, "Physical qubits by site", ha="center", weight="bold",
             fontsize=16, color=INK)
    spacing = draw_sites(fig, xy, sites, a, b, colors)
    fig.text(.205, .198, "Each outline marks one site. Paired qubits share",
             ha="center", fontsize=11.7, color=MUTED)
    fig.text(.205, .168, "the same coordinates on different layers.",
             ha="center", fontsize=11.7, color=MUTED)
    fig.text(.205, .122, f"Maximum check diameter   {diameter:.9f}",
             ha="center", fontsize=12.5, weight="bold", color=GREEN)
    fig.text(.205, .081, f"Minimum site spacing   {spacing:.10f}",
             ha="center", fontsize=12.2, color=MUTED)

    fig.text(.681, .787, "Check matrices by qubit", ha="center",
             weight="bold", fontsize=16, color=INK)
    mx = fig.add_axes([.389, .283, .584, .474])
    mx.set_xlim(-3.17, n+7.15)
    mx.set_ylim(15.58, -1.80)
    mx.axis("off")

    def label(i, j, value, color=MUTED, size=10.5, bold=False):
        mx.text(i, j, str(value), fontsize=size, ha="center", va="center",
                family="DejaVu Sans Mono" if size<8 else "DejaVu Sans",
                color=color, weight="bold" if bold else "normal")

    # Separate groups of five so the two-digit column labels are easy to follow.
    for first in range(5, n, 10):
        mx.add_patch(Rectangle((first-.5, -1.55), min(5, n-first), 16.64,
                               facecolor=PALE, alpha=.48, lw=0, zorder=0))
    label(-1.99, -1.04, "Qubit")
    label(n+1.18, -1.04, "Weight", size=9.5)
    label(n+5.04, -1.04, "Diameter", size=9.5)
    for i in range(n):
        label(i, -1.04, i, INK, 7.8, True)
    for s, start, accent in [("X", 0., BLUE), ("Z", 8.35, RUST)]:
        mx.add_patch(Rectangle((-3.12, start+chosen[s]-.475), n+10.12, .95,
                               color=accent, alpha=.085, lw=0))
        for j, row in enumerate(rows[s]):
            y = start+j
            label(-1.99, y, f"{s}{j}", accent, 11, True)
            for i in range(n):
                face = colors[i] if j == chosen[s] else accent
                mx.scatter(i, y, s=68 if i in row else 8,
                           color=face if i in row else "#CCD9E0", linewidths=0)
            label(n+1.18, y, len(row), INK, 11)
            label(n+5.04, y, f"{diam[s,j][0]:.5f}", INK, 10.5)
        label(-1.99, start+6.18, "Label")
        for i in range(n):
            label(i, start+6.18, labels[s][i], MUTED, 7.9)
    mx.plot([-3.12, n+7.0], [7.25, 7.25], color="#DAE3EA", lw=1)
    fig.text(.681, .269, "Large dots mark 1. Row 0 supplies the least significant bit of each label.",
             ha="center", color=MUTED, fontsize=12)
    fig.text(.681, .210, f"Highlighted checks {xn} and {zn}", ha="center",
             color=INK, fontsize=13.8, weight="bold")
    key = [(BLUE, f"{xn} only", len(x-z)), (RUST, f"{zn} only", len(z-x)),
           (PURPLE, "Both", len(x & z)), (PALE, "Neither", n-len(x | z))]
    handles = [Line2D([], [], marker="o", ms=11, color=c, ls="",
                      label=f"{descr} ({count})") for c, descr, count in key]
    fig.legend(handles=handles, loc="center", bbox_to_anchor=(.681, .157),
               frameon=False, ncol=4, fontsize=11.8, columnspacing=1.7,
               handletextpad=.35, labelcolor=INK)
    fig.text(.681, .095, f"{xn} acts on {len(x)} qubits and {zn} on {len(z)}. "
             f"Their supports share {len(x & z)} qubits.",
             ha="center", color=MUTED, fontsize=12)
    fig.text(.5, .025, "Gray edges join nearest sites. "
             f"Green outlines mark the sites of qubits {a} and {b} in {longest}, "
             "a check of maximum diameter.",
             color=MUTED, fontsize=11.6, ha="center")
    fig.savefig(HERE / "layout.png", dpi=165, metadata={"Software": "Matplotlib"})
    plt.close(fig)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=HERE.parent / "evidence/submission.json")
    draw(parser.parse_args().input)
