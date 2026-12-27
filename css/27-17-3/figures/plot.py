"""Draw the layout and the column exchanges, from the submitted data."""
import json
import os
from itertools import combinations
from math import dist
from pathlib import Path
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
CACHE = TemporaryDirectory(prefix=".mpl-cache-", dir=HERE)
os.environ["MPLCONFIGDIR"] = CACHE.name

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle


def draw():
    doc = json.loads((HERE.parent / "evidence/submission.json").read_bytes())
    xy = doc["locality"]["coordinates"]
    rows = doc["checks"]
    ids = range(len(xy))
    x, z = [[sum(1 << r for r, row in enumerate(rows[side]) if i in row)
             for i in ids] for side in "XZ"]
    pairs = [(i, x.index(z[i])) for i in ids if x[i] != z[i] and i < x.index(z[i])]
    assert len(pairs) == 5 and all(z[i] == x[j] and z[j] == x[i] for i, j in pairs)
    palette = ["#146B8C", "#AF482A", "#7251A2", "#067861", "#995589"]
    tint = {i: c for pair, c in zip(pairs, palette) for i in pair}
    near, i, j = min((dist(xy[a], xy[b]), a, b) for a, b in combinations(ids, 2))
    far, u, v = max((dist(xy[a], xy[b]), a, b)
                    for row in rows["X"] + rows["Z"] for a, b in combinations(row, 2))
    ink, muted = "#142E41", "#476071"
    fig = plt.figure(figsize=(15.4, 7.75), facecolor="white")
    fig.text(.038, .921, "[[27,17,3]]   •   Five column exchanges", fontsize=24,
             color=ink, weight="bold")
    fig.text(.038, .866, "Site numbers are shared by the layout and both matrices.  "
             "Each color identifies a pair of sites whose column labels trade places.",
             fontsize=13, color=muted)
    geo = fig.add_axes([.035, .149, .344, .633], aspect="equal")
    geo.set_xlim(-3.2, 3.2)
    geo.set_ylim(-3.2, 3.2)
    geo.set_axis_off()
    geo.set_title("Physical qubits", fontsize=16, color=ink, pad=9, weight="bold")
    for loc in range(-3, 4):
        geo.axhline(loc, color="#EDF1F4", lw=.85, zorder=0)
        geo.axvline(loc, color="#EDF1F4", lw=.85, zorder=0)
    for a, b, style, color in [(u, v, "--", "#A53724"), (i, j, "-", "#17405E")]:
        geo.plot(*zip(xy[a], xy[b]), color=color, lw=2, ls=style, zorder=1)
    for a, point in enumerate(xy):
        geo.add_patch(Circle(point, .215, facecolor=tint.get(a, "#E4EBF0"),
                             edgecolor="white", lw=1.1, zorder=2))
        geo.text(*point, str(a), ha="center", va="center", fontsize=11,
                 color="white" if a in tint else ink, weight="bold")
    fig.text(.207, .10, f"Closest pair   ({i}, {j})     {near:.6f}", ha="center",
             fontsize=12, color="#17405E")
    fig.text(.207, .057, f"Check diameter   ({u}, {v})     {far:.6f}", ha="center",
             fontsize=12, color="#A53724")

    ax = fig.add_axes([.415, .305, .553, .473])
    ax.set_xlim(-1.9, 26.7)
    ax.set_ylim(13.4, -1.75)
    ax.axis("off")
    ax.set_title("Check supports by site", fontsize=16, color=ink, pad=10, weight="bold")
    ax.text(-.90, -1.09, "Site", ha="right", va="center", color=muted, fontsize=10)
    for a in ids:
        accent = tint.get(a, muted)
        ax.text(a, -1.09, str(a), ha="center", va="center", fontsize=10,
                color=accent, weight="bold" if a in tint else "normal")
        for start, side, labels in [(0, "X", x), (7.3, "Z", z)]:
            if a in tint:
                ax.add_patch(Rectangle((a-.47, start-.49), .94, 5.98,
                                       facecolor=accent, alpha=.10, lw=0))
            for h, row in enumerate(rows[side]):
                on = a in row
                if a == 0:
                    ax.text(-.90, start+h, side+str(h), ha="right", va="center",
                            color=ink, fontsize=10)
                ax.scatter([a], [start+h], s=52 if on else 7, linewidths=0,
                           color=tint.get(a, ink) if on else "#D1DBE3")
            if a == 0:
                ax.text(-.90, start+5, "Label", ha="right", va="center",
                        color=muted, fontsize=9)
            ax.text(a, start+5, str(labels[a]), ha="center", va="center",
                    fontsize=10, color=accent, weight="bold" if a in tint else "normal")
    fig.text(.696, .273, "Large dots mark 1. Each decimal label reads row 0 as the low bit.",
             ha="center", fontsize=11.8, color=muted)
    fig.text(.696, .193, "Exchanged column labels", ha="center", fontsize=14,
             color=ink, weight="bold")
    for m, ((a, b), c) in enumerate(zip(pairs, palette)):
        pos = .466 + m * .115
        fig.text(pos, .119, f"{x[a]} ↔ {x[b]}", fontsize=15, weight="bold",
                 color=c, ha="center")
        fig.text(pos, .070, f"Sites {a}, {b}", fontsize=11.3, color=muted, ha="center")
    fig.savefig(HERE / "layout-matrices.png", dpi=168, metadata={"Software": "Matplotlib"})
    plt.close(fig)


if __name__ == "__main__":
    draw()
