"""Draw both placements of the fixed 28-qubit code. Requires Matplotlib."""
import argparse
import hashlib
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
from matplotlib.lines import Line2D
from matplotlib.patches import Circle, Rectangle

INK, MUTED = "#142E41", "#476071"
BLUE, TEAL, RUST = "#146B8C", "#067861", "#AF482A"
PALE, GRAY = "#E4EBF0", "#AEBDC8"

# QEC Challenge verify/qldpc_verify.py, check_routing_cost for X0..X4, Z0..Z4.
# Pin the measurements to checks and coordinates so a changed file cannot
# silently inherit results from the old layout. No routing solver is needed.
OBSERVED = {
    "59a35ae32b68e2e211b8ba7778eb3adb156d09ede53aef82f2ff099a82441fae":
        (1, 1, 1, 2, 4, 2, 1, 1, 3, 3),
    "54c2ae1d2a22fbfca1bca20e1fd47888e66c2616e15d1baf1e6a6ca86d0bc547":
        (0, 0, 0, 0, 0, 0, 0, 0, 0, 0),
}


def load(path):
    return json.loads(path.read_bytes())


def inspect(doc, checks):
    if doc.get("checks", checks) != checks:
        raise ValueError("Expected the same check matrices in both inputs.")
    points = doc.get("locality", doc)["coordinates"]
    payload = json.dumps([checks, points], sort_keys=True, separators=(",", ":"))
    key = hashlib.sha256(payload.encode("ascii")).hexdigest()
    if key not in OBSERVED:
        raise ValueError("This input needs new routing data from the official verifier.")
    rows = checks["X"] + checks["Z"]
    pairs = [(dist(points[i], points[j]), i, j)
             for i, j in combinations(range(len(points)), 2)]
    spacing = min(pairs)[0]
    edges = [(i, j) for d, i, j in pairs if d / spacing <= 1 + 1e-9]
    diameter = max((dist(points[i], points[j]), i, j)
                   for row in rows for i, j in combinations(row, 2))
    return points, spacing, edges, diameter, OBSERVED[key]


def layout(fig, center, title, data, highlight):
    points, spacing, edges, (diameter, a, b), _ = data
    inner = [(i, j) for i, j in edges if i in highlight and j in highlight]
    touched = {i for pair in inner for i in pair}
    isolated = set(highlight) - touched
    fig.text(center, .774, title, fontsize=16, weight="bold", ha="center", color=INK)
    ax = fig.add_axes([center-.181, .214, .362, .53], aspect="equal")
    ax.set_xlim(-3.28, 3.28)
    ax.set_ylim(-2.97, 2.97)
    ax.axis("off")
    for h in range(-3, 4):
        ax.axhline(h, color="#EDF1F4", lw=.8, zorder=0)
        ax.axvline(h, color="#EDF1F4", lw=.8, zorder=0)
    for i, j in edges:
        ax.plot(*zip(points[i], points[j]), color=GRAY, lw=1.65, zorder=1)
    ax.plot(*zip(points[a], points[b]), color="#715691", ls=(0, (4, 3)),
            lw=2.1, zorder=2)
    for i, j in inner:
        ax.plot(*zip(points[i], points[j]), color=TEAL, lw=3, zorder=3)
    for i, pair in enumerate(points):
        color = RUST if i in isolated else TEAL if i in highlight else PALE
        ax.add_patch(Circle(pair, .214, fc=color, ec="white", lw=1.25, zorder=4))
        ax.text(*pair, str(i), ha="center", va="center", fontsize=10.3, weight="bold",
                color="white" if i in highlight else INK, zorder=5)
    fig.text(center, .179, f"{len(edges)} contacts overall    ·    {len(inner)} within X4",
             fontsize=12.9, weight="bold", color=TEAL, ha="center")
    fig.text(center, .14, f"Maximum check diameter   {diameter:.10f}    ({a}, {b})",
             fontsize=11.8, color="#684C88", ha="center")
    fig.text(center, .103, f"Minimum spacing   {spacing:.10f}",
             fontsize=11.8, color=MUTED, ha="center")


def table(fig, old, new):
    ax = fig.add_axes([.407, .161, .186, .581])
    ax.set_xlim(0, 1)
    ax.set_ylim(13.75, -.75)
    ax.axis("off")
    fig.text(.5, .774, "SWAP lower bound", fontsize=15.8, weight="bold",
             color=INK, ha="center")
    pos = (.153, .508, .850)
    def line(y, values, bold=False, key=False):
        colors = [INK, BLUE, TEAL] if not key else [MUTED]*3
        for x, v, color in zip(pos, values, colors):
            ax.text(x, y, str(v), ha="center", va="center", color=color,
                    fontsize=11.4 if key else 12.0, weight="bold" if bold else "normal")
    line(0, ("Check", "Initial", "New"), True, True)
    for y in (.55, 5.45, 10.55):
        ax.axhline(y, lw=1, color="#C6D2DA")
    for i, (before, after) in enumerate(zip(old, new)):
        if i == 4:
            ax.add_patch(Rectangle((0, i+.57), 1, .86, color="#DAF1E8", lw=0))
        line(i+1, ("XZ"[i//5] + str(i%5), before, after), i == 4)
    line(11.52, ("Total", sum(old), sum(new)), True)
    line(12.65, ("Max", max(old), max(new)), True)


def draw(before, after):
    checks = before["checks"]
    old, new = inspect(before, checks), inspect(after, checks)
    fig = plt.figure(figsize=(16.1, 9.0), facecolor="white")
    fig.text(.038, .924, "[[28,18,3]]   •   Nearest-neighbor connectivity", fontsize=24,
             color=INK, weight="bold")
    fig.text(.038, .871, "The same 14 qubits form X4 in both layouts.  Four isolated qubits "
             "join the main component in the new layout, where all ten checks have connected supports.",
             fontsize=12.7, color=MUTED)
    layout(fig, .208, "Initial layout", old, checks["X"][4])
    layout(fig, .792, "New layout", new, checks["X"][4])
    table(fig, old[-1], new[-1])
    handles = [
        Line2D([], [], marker="o", markersize=10, lw=2.5, color=TEAL,
               label="X4 qubits and contacts"),
        Line2D([], [], marker="o", markersize=10, ls="", color=RUST,
               label="Isolated within X4"),
        Line2D([], [], marker="o", markersize=10, lw=1.8, color=GRAY,
               markerfacecolor=PALE, label="Other qubits and contacts"),
        Line2D([], [], color="#715691", lw=2, ls="--", label="Maximum check diameter"),
    ]
    fig.legend(handles=handles, loc="center", bbox_to_anchor=(.5, .825), ncol=4,
               frameon=False, fontsize=11.5, labelcolor=INK, columnspacing=2.7)
    fig.add_artist(Line2D([.038, .962], [.077, .077], color="#D7E1E7", lw=1))
    fig.text(.5, .033, "The QEC Challenge routing estimate uses a minimum spanning tree "
             "for each check. A zero lower bound does not guarantee a physical circuit without SWAPs.",
             color=MUTED, fontsize=11.9, ha="center")
    fig.savefig(HERE / "layout-comparison.png", dpi=166, metadata={"Software":"Matplotlib"})
    plt.close(fig)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--before", type=Path, default=HERE.parent/"data/candidate.json")
    p.add_argument("--after", type=Path, default=HERE.parent/"evidence/submission.json")
    args = p.parse_args()
    draw(load(args.before), load(args.after))
