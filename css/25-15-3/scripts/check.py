"""Reconstruct the CSS matrices and compare the released data with exact counts.

Run with Python 3.10+ and no third-party libraries. --write updates derived
files only. All supports and logical indices start at zero.
"""

import argparse
import csv
import io
import json
import subprocess
import sys
from decimal import Decimal, localcontext
from itertools import combinations
from pathlib import Path

from orbits import labels, old, orbit, reps
from spectrum import analyze, uniform_bound

ROOT = Path(__file__).resolve().parents[1]
N = 25


def mask(indices):
    return sum(1 << i for i in indices)


def support(x):
    return [i for i in range(N) if x >> i & 1]


def dot(x, z):
    return (x & z).bit_count() % 2


def extend(basis, x):
    """Add one GF(2) vector if linearly independent."""
    while x:
        p = x.bit_length() - 1
        if p not in basis:
            basis[p] = x
            return True
        x ^= basis[p]
    return False


def choose_logicals(stabs, triples):
    basis = {}
    for g in stabs:
        assert extend(basis, g)
    chosen = [v for v in triples if extend(basis, v)]
    assert len(chosen) == 15
    return chosen


def pair_up(xs, zs):
    """Dualize the Z representatives by GF(2) elimination on their X overlaps."""
    zs = zs.copy()
    for i, x in enumerate(xs):
        j = next(j for j in range(i, len(zs)) if dot(x, zs[j]))
        zs[i], zs[j] = zs[j], zs[i]
        for k in range(len(zs)):
            if k != i and dot(x, zs[k]):
                zs[k] ^= zs[i]
    assert all(dot(x, z) == (i == j) for i, x in enumerate(xs) for j, z in enumerate(zs))
    return zs


def csv_text(rows):
    buf = io.StringIO(newline="")
    csv.writer(buf, lineterminator="\n").writerows(rows)
    return buf.getvalue()


def geometry(doc):
    """The 10^-9 grid permits exact integer comparisons, including spacing."""
    unit = 10**9
    points = []
    for xy in doc["locality"]["coordinates"]:
        values = [Decimal(str(t)) * unit for t in xy]
        assert len(values) == 2 and all(int(t) == t for t in values)
        points.append(tuple(map(int, values)))
    assert len(points) == N and doc["locality"]["layers"] == 1

    def lengths(indices):
        for i, j in combinations(indices, 2):
            yield sum((a - b) ** 2 for a, b in zip(points[i], points[j])), i, j

    lo = min(lengths(range(N)))
    rows = {
        side + str(i): max(lengths(s))
        for side, matrix in doc["checks"].items()
        for i, s in enumerate(matrix)
    }
    hi = max(rows.values())
    assert lo[0] >= unit**2 and hi[0] <= (4 * unit) ** 2
    with localcontext() as ctx:
        ctx.prec = 24
        return {
            "units_per_length": unit,
            "nearest": lo,
            "largest": hi,
            "checks": rows,
            "spacing": str(Decimal(lo[0]).sqrt() / unit),
            "diameter": str(Decimal(hi[0]).sqrt() / unit),
            "score": str(Decimal(4 * 15 * 9 * unit**4) / (N * hi[0] ** 2)),
        }


def build():
    docs = {
        tag: json.loads((ROOT / "data" / f"{tag}.json").read_text(encoding="utf-8"))
        for tag in ("original", "compact", "alternate")
    }
    assert docs["original"]["checks"] == docs["compact"]["checks"]
    assert docs["original"]["distance"] == docs["compact"]["distance"]
    images = (6, 2, 5, 14, 11)
    p = {x: y for r, t in zip(reps, images) for x, y in zip(orbit[r], orbit[t])}
    assert sorted(p.values()) == labels and sum(p[x] != old[x] for x in labels) == 10
    files = {}
    for tag, doc in docs.items():
        assert (doc["n"], doc["k"], doc["distance"]["d"]) == (N, 15, 3)
        for side in "XZ":
            mapping = p if tag == "alternate" else old
            cols = labels if side == "X" else [mapping[x] for x in labels]
            rows = [[q for q, v in enumerate(cols) if v >> i & 1] for i in range(5)]
            assert rows == doc["checks"][side] and all(len(r) == 11 for r in rows)
    geometry_info = {k: geometry(d) for k, d in docs.items()}
    files["evidence/geometry.json"] = json.dumps(geometry_info, indent=2) + "\n"
    variant = docs["alternate"]
    points = variant["locality"]["coordinates"]
    files["data/sites.csv"] = csv_text(
        [["q", "HX_label", "HZ_label", "x", "y"]]
        + [[q, x, p[x], f"{points[q][0]:.9f}", f"{points[q][1]:.9f}"] for q, x in enumerate(labels)]
    )
    stabs = {s: [mask(row) for row in variant["checks"][s]] for s in "XZ"}
    assert all(not dot(a, b) for a in stabs["X"] for b in stabs["Z"])
    triples, chosen = {}, {}
    for side, opposite in [("X", "Z"), ("Z", "X")]:
        files["data/H" + side + ".csv"] = csv_text(
            [[(r >> i) & 1 for i in range(N)] for r in stabs[side]]
        )
        triples[side] = [
            mask(t)
            for t in combinations(range(N), 3)
            if not any(dot(mask(t), g) for g in stabs[opposite])
        ]
        assert len(triples[side]) == 80
        assert mask(variant["distance"][side]["witness"]) in triples[side]
        chosen[side] = choose_logicals(stabs[side], triples[side])
    assert set(triples["X"]).isdisjoint(triples["Z"])
    files["data/weight3.csv"] = csv_text(
        [["pauli", "q0", "q1", "q2"]] + [[s * 3, *support(e)] for s in "XZ" for e in triples[s]]
    )
    lx = chosen["X"]
    lz = pair_up(lx, chosen["Z"])
    assert all(not dot(u, g) for u in lx for g in stabs["Z"])
    assert all(not dot(v, g) for v in lz for g in stabs["X"])

    def show(bits):
        return " ".join(map(str, support(bits)))

    files["data/logical_pairs.csv"] = csv_text(
        [["logical", "X_support", "Z_support", "X_mask", "Z_mask"]]
        + [[i, show(x), show(z), x, z] for i, (x, z) in enumerate(zip(lx, lz))]
    )
    spectra = {
        tag: analyze(f"data/{filename}.json")
        for tag, filename in [("submitted", "original"), ("alternate", "alternate")]
    }
    assert spectra["submitted"]["patterns"] == {"XXX": 80, "YYY": 15, "ZZZ": 80}
    assert spectra["alternate"]["patterns"] == {"XXX": 80, "ZZZ": 80}
    bound = uniform_bound(spectra["submitted"], spectra["alternate"])
    assert bound["lower_margin"] == "4455434762/1162261467"
    files["evidence/spectrum.json"] = json.dumps(spectra, indent=2)
    files["evidence/uniform-bound.json"] = json.dumps(bound, indent=2)
    return files


def main():
    if not __debug__:
        raise RuntimeError("Run without -O to keep the mathematical assertions enabled.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--write", action="store_true", help="Regenerate derived CSV and JSON data."
    )
    opts = parser.parse_args()
    for rel, text in build().items():
        path = ROOT / rel
        if opts.write:
            path.write_text(text, encoding="utf-8", newline="\n")
        assert path.read_text(encoding="utf-8") == text, f"Unexpected contents of {rel}"
    print("Reproduced both constructions, all three layouts and the 15 canonical logical pairs.")
    print("Weight-three logical Paulis: 175 -> 160. Correctable weight-two errors: 868 -> 888.")
    subprocess.run(
        [sys.executable, "-B", str(ROOT / "decoder/test_decoder.py")], check=True, cwd=ROOT
    )


if __name__ == "__main__":
    main()
