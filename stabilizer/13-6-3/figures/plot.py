"""Rebuild check-weights.png with Python 3.10+ and Matplotlib.

Run python -B figures/plot.py from the 13-6-3 directory. The figure uses
the archived generator order and recomputes the counts with scripts/check.py.
"""

import csv
import os
from itertools import combinations
from pathlib import Path
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
CACHE = TemporaryDirectory(prefix=".mpl-cache-", dir=HERE)
os.environ["MPLCONFIGDIR"] = CACHE.name

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle
from runpy import run_path
from types import SimpleNamespace

check = SimpleNamespace(**run_path(str(ROOT / "scripts/check.py")))
INK, MUTED, RULE = "#142E41", "#476071", "#D5E2E9"
BLUE, GREEN, ORANGE, PURPLE = "#146B8C", "#067861", "#AF482A", "#7251A2"
COLORS = {"X": BLUE, "Y": PURPLE, "Z": ORANGE}


def read_data():
    variants = {}
    with (ROOT / "data/generators.csv").open(encoding="utf-8", newline="") as stream:
        for item in csv.DictReader(stream):
            rows = variants.setdefault(item["variant"], [])
            assert int(item["row"]) == len(rows)
            row = tuple(check.SYMBOLS.index(c) for c in item["pauli_q0_to_q12"])
            assert check.weight(row) == int(item["weight"])
            rows.append(row)
    doc = check.read("data/candidate.json")
    chosen = variants["candidate"]
    assert chosen == [check.from_supports(r) for r in doc["checks"]["S"]]
    series = []
    for tag, rows in variants.items():
        w = max(map(check.weight, rows))
        moves = 0 if tag == "seed" else len(check.read(f"data/transform{w}.json")["moves"])
        _, physical, actions = check.enumerate_logicals(rows)
        series.append((moves, w, physical, actions))
    group = {check.combine(chosen, m) for m in range(1 << len(chosen))}
    light = sum(0 < check.weight(s) < series[-1][1] for s in group)
    assert series[-1][2] - series[-1][3] == 1 and light < len(chosen)
    return doc, chosen, series, light


def equivalent_pair(rows):
    """Find the two weight-three factors of S0 with zero syndrome."""
    support = [q for q, op in enumerate(rows[0]) if op]
    for sites in combinations(support, 3):
        a = tuple(op if q in sites else 0 for q, op in enumerate(rows[0]))
        b = tuple(x ^ y for x, y in zip(a, rows[0]))
        if all(check.commute(a, row) for row in rows):
            assert check.weight(b) == 3 and all(check.commute(b, row) for row in rows)
            return a, b
    raise ValueError("The first generator has no such factorization")


def draw():
    doc, rows, series, light = read_data()
    n, k, d = doc["n"], doc["k"], doc["distance"]["d"]
    moves, w, physical, actions = series[-1]
    fig = plt.figure(figsize=(15.8, 8.4), facecolor="white")
    ax = fig.add_axes([0, 0, 1, 1], xlim=(0, 1580), ylim=(840, 0))
    ax.set_axis_off()

    def text(x, y, label, size=12, color=INK, bold=False, align="left"):
        ax.text(x, y, label, fontsize=size, color=color, ha=align, va="center",
                fontweight="bold" if bold else "normal", family="DejaVu Sans")

    def rect(x, y, width, height, color):
        ax.add_patch(Rectangle((x, y), width, height, lw=0, facecolor=color))

    text(54, 54, f"[[{n},{k},{d}]]   •   Reducing the maximum check weight "
         f"from {series[0][1]} to {w}", 24, bold=True)
    text(55, 102, "Each variant starts from the same seed. A move may cycle the Pauli "
         "axes at either site before applying a CNOT.", 13, MUTED)

    # Aligned horizontal bars share a zero baseline and a common scale.
    text(55, 173, "Weight-three logical operators", 16, bold=True)
    for x, color, label in ((56, BLUE, "Physical Paulis"), (276, GREEN, "Distinct logical actions")):
        rect(x, 210, 24, 12, color)
        text(x + 34, 216, label, 12, MUTED)
    text(55, 266, "Variant", 11, MUTED)
    text(216, 266, "Max. weight", 11, MUTED, align="center")
    text(303, 266, "Count", 11, MUTED)
    scale = 360 / max(s[2] for s in series)
    rect(51, 286, 672, 1.4, RULE)
    for j, (steps, maximum, count, distinct) in enumerate(series):
        y = 328 + 81 * j
        final = steps == moves
        if final:
            rect(45, y - 39, 680, 78, "#ECF5F8")
        name = "Seed" if not steps else f"{steps} move" + ("s" if steps != 1 else "")
        text(55, y, name, 12.5, INK, final)
        text(216, y, maximum, 17, BLUE if final else INK, True, "center")
        for value, offset, color in ((count, -13, BLUE), (distinct, 13, GREEN)):
            rect(303, y + offset - 8, value * scale, 16, color)
            text(313 + value * scale, y + offset, value, 12, color, True)

    # Rows have the order of the archived check list. Pauli letters are
    # printed as well as color-coded, so the grid also reads in grayscale.
    text(793, 173, f"Pauli generators after {moves} moves", 16, bold=True)
    text(793, 216, "Columns are physical qubits. A dot marks the identity.", 12, MUTED)
    text(821, 266, "Check", 11, MUTED, align="center")
    text(1490, 266, "Weight", 11, MUTED, align="center")
    rect(792, 286, 733, 1.4, RULE)
    for q in range(n):
        text(887 + q * 45, 266, q, 11, MUTED, align="center")
    for h, row in enumerate(rows):
        y = 312 + 46 * h
        if h == 0:
            rect(787, y - 21, 744, 42, "#ECF5F8")
        text(821, y, f"S{h}", 12, INK, h == 0, "center")
        text(1490, y, check.weight(row), 13, INK, True, "center")
        for q, op in enumerate(row):
            x = 887 + q * 45
            if op:
                letter = check.SYMBOLS[op]
                ax.add_patch(Circle((x, y), 16.8, lw=0, facecolor=COLORS[letter]))
                text(x, y, letter, 12, "white", True, "center")
            else:
                ax.add_patch(Circle((x, y), 3.1, lw=0, facecolor="#BDCED8"))

    rect(51, 643, 1475, 1.5, RULE)
    text(55, 688, f"Why {physical} Paulis give {actions} logical actions", 15, bold=True)
    text(55, 729, "Two weight-three operators differ by the stabilizer S0.", 12.5, MUTED)
    a, b = equivalent_pair(rows)

    def formula(row):
        return r"\,".join(f"{check.SYMBOLS[p]}_{{{q}}}" for q, p in enumerate(row) if p)

    equation = rf"$({formula(a)})\,({formula(b)}) = S_0$"
    text(55, 782, equation, 17, BLUE)
    text(793, 688, f"Why this group needs a check of weight {w} or more", 15, bold=True)
    text(793, 729, f"Only {light} nonidentity stabilizers have weight below {w}.", 12.5, MUTED)
    text(793, 765, f"Generating this group requires {len(rows)} independent checks.", 12.5, MUTED)
    fig.savefig(HERE / "check-weights.png", dpi=168, metadata={"Software": "Matplotlib"})
    plt.close(fig)


if __name__ == "__main__":
    draw()
