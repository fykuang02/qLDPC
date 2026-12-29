"""Check the five archived designs, routing, rounding and both exact certificates."""

from decimal import Decimal
from collections import Counter
from functools import reduce
from operator import xor
from itertools import combinations
from pathlib import Path
import math
import hashlib
import json

ROOT = Path(__file__).resolve().parents[1]
N, K = 24, 12
UNIT = 10**24


def read(path):
    return json.loads((ROOT / path).read_bytes(), parse_float=Decimal)


def supports(labels):
    return [[i for i, a in enumerate(labels) if (a >> j) & 1] for j in range(6)]


def tree_cost(row, squared, step2):
    """Minimum spanning tree diagnostic, using the 1e-9 hop tolerance.

    Each edge costs max(1, ceil(distance / step - 1e-9)) - 1. Squared
    integer comparisons avoid rounding at the hop boundaries. The result
    is a routing diagnostic, independent of any physical gate schedule.
    """
    reached, pending = {row[0]}, set(row[1:])
    total = 0
    while pending:
        length2, q = min((squared[i][j], j) for i in reached for j in pending)
        hops = 1
        while length2 * 10**18 > step2 * (hops * 10**9 + 1) ** 2:
            hops += 1
        total += hops - 1
        reached.add(q)
        pending.remove(q)
    return total


def compare_submission(data, checks, quads):
    doc = read("evidence/submission.json")
    assert (doc["n"], doc["k"], doc["distance"]["d"], doc["code_type"]) == (N, K, 4, "CSS")
    assert doc["checks"] == checks
    assert doc["locality"]["coordinates"] == data["coordinates"]
    assert doc["locality"].get("layers", 1) == data["layers"]
    for side, opposite in (("X", "Z"), ("Z", "X")):
        witness = doc["distance"][side]
        assert witness["value"] == 4 and tuple(sorted(witness["witness"])) in quads[opposite]
        assert witness["witness_provenance"]["survived_samples"] >= 1_000_000
    cert = read("evidence/submission-cert.json")
    sat = read("evidence/sat.json")
    for record in (cert, sat):
        assert record["d_exact"] and record["d"] == 4
        assert all(record["sides"][s]["exact"] and record["sides"][s]["value"] == 4 for s in "XZ")
    assert all(sat["sides"][s]["status"] == "UNSAT" for s in "XZ")
    canonical = {side: sorted(rows) for side, rows in checks.items()}
    blob = json.dumps(canonical, sort_keys=True, separators=(",", ":")).encode("ascii")
    assert cert["verification"]["checks_sha256"] == hashlib.sha256(blob).hexdigest()
    print("Submission, witnesses, certificate hash and both solver records agree.")


def measure(points, rows):
    xy = [tuple(int(u * UNIT) for u in point) for point in points]
    sq = [[(x - u) ** 2 + (y - v) ** 2 for u, v in xy] for x, y in xy]
    step2 = min(sq[i][j] for i, j in combinations(range(N), 2))
    rad2 = max(sq[i][j] for row in rows for i, j in combinations(row, 2))
    # The exact ideal triangular geometry is checked separately below.
    assert step2 >= (UNIT - UNIT // 10**9) ** 2
    assert rad2 <= (4 * UNIT + UNIT // 10**9) ** 2
    score = Decimal(4 * K * 16 * UNIT**4) / (N * rad2**2)
    cost = sum(tree_cost(row, sq, step2) for row in rows)
    return cost, Decimal(step2).sqrt() / UNIT, Decimal(rad2).sqrt() / UNIT, score


NAMES = ["initial", "paired", "compact", "connected", "selected"]


def check_lattice(obj, rows):
    # Integral test of the ideal spacing and diameter before floating-point rotation.
    pts = obj["indices"]
    assert len(pts) == len({tuple(p) for p in pts}) == N

    def norm(i, j):
        a, b = (x - y for x, y in zip(pts[i], pts[j]))
        return a * a + a * b + b * b

    assert min(norm(i, j) for i, j in combinations(range(N), 2)) == 1
    assert max(norm(i, j) for row in rows for i, j in combinations(row, 2)) == 16
    angle = obj["rotation_index"] * math.pi / 4_000_000
    ca, sa = math.cos(angle), math.sin(angle)
    for (i, j), (u, v) in zip(pts, obj["coordinates"]):
        x, y = i / 2 + j, math.sqrt(3) * i / 2
        assert math.dist((x * ca - y * sa, x * sa + y * ca), (float(u), float(v))) < 1e-13


def kernel_sets(cols, w):
    return {t for t in combinations(range(N), w) if not reduce(xor, (cols[i] for i in t))}


def characterize(obj):
    x, z = obj["x"], obj["z"]
    quads = {}
    rows = {}
    for name, side in (("X", x), ("Z", z)):
        assert len(side) == N and len(set(side)) == N and all(0 < v < 64 for v in side)
        rows[name] = supports(side)
        assert all(len(row) == 10 for row in rows[name])
        weights = Counter(sum((a & v).bit_count() % 2 for v in side) for a in range(64))
        assert weights == {0: 1, 10: 12, 12: 38, 14: 12, 24: 1}
        for w in (1, 2, 3):
            assert not kernel_sets(side, w)
        quads[name] = kernel_sets(side, 4)
        assert len(quads[name]) == 366
    assert all(len(set(i) & set(j)) % 2 == 0 for i in rows["X"] for j in rows["Z"])
    common = len(quads["X"] & quads["Z"])
    letters = [(a, b << 6, a ^ (b << 6)) for a, b in zip(x, z)]
    singles = {v for group in letters for v in group}
    doubles = Counter(i ^ j for u, v in combinations(letters, 2) for i in u for j in v)
    assert len(singles) == 72 and sum(doubles.values()) == 2484
    assert not (set(doubles) & (singles | {0}))
    # Each equal-syndrome pair is a disjoint split of a weight-four logical.
    assert sum(m * (m - 1) // 2 for m in doubles.values()) == 3 * (732 + common)
    return rows, quads, common, len(doubles)


def bridges(coords, rows):
    xy = [tuple(int(val * UNIT) for val in p) for p in coords]
    dist = {
        (i, j): (x - a) ** 2 + (y - b) ** 2
        for i, (x, y) in enumerate(xy)
        for j, (a, b) in enumerate(xy)
        if i < j
    }
    step = min(dist.values())
    count = []
    total = 0
    for row in rows:
        edges = [p for p in combinations(row, 2) if dist[p] * 10**18 <= step * (10**9 + 1) ** 2]
        total += len(edges)

        def connected(skip=None):
            seen = {row[0]}
            for _ in range(len(row) - 1):
                for i, j in edges:
                    if (i, j) != skip and (i in seen or j in seen):
                        seen.update([i, j])
            return len(seen) == len(row)

        if not connected():
            return None
        count.append(sum(not connected(e) for e in edges))
    return sum(count), total, count.count(0)


def main():
    if not __debug__:
        raise RuntimeError("Keep assertions enabled.")
    expected = {
        "initial": (9, 1968, 1, None, 120, 1012),
        "paired": (1, 1991, 1, None, 120, 1052),
        "compact": (0, 1994, 23, None, 120, 1056),
        "connected": (0, 1994, 0, (51, 144, 1), 120, 1056),
        "selected": (0, 1994, 0, (47, 145, 1), 120, 1056),
    }
    for name in NAMES:
        obj = read(f"data/{name}.json")
        rows, quads, common, b2 = characterize(obj)
        supports_all = rows["X"] + rows["Z"]
        coords = obj["coordinates"]
        assert (
            obj["layers"] == 1
            and len(coords) == N
            and all(v * UNIT == int(v * UNIT) for p in coords for v in p)
        )
        if name != "compact":
            check_lattice(obj, supports_all)
        cost, minimum, r, g = measure(coords, supports_all)
        stats = bridges(coords, supports_all)
        # Both kernels have only even words. At weight five a mixed
        # Pauli must consist of two four-sets whose union has size five.
        l5 = sum(len(set(u) & set(v)) == 3 for u in quads["X"] for v in quads["Z"])
        weight = sum(map(len, supports_all))
        assert (common, b2, cost, stats, weight, l5) == expected[name], name
        assert max(map(len, supports_all)) == 10
        if name == "selected":
            assert round(g, 9) == Decimal("0.125000000")
            compare_submission(obj, rows, quads)
            assert obj["rotation_index"] == 1565786
            for digits in range(8, 13):
                rounded = [[round(v, digits) for v in p] for p in coords]
                assert measure(rounded, supports_all)[0] == 0
            coarse = [[round(v, 7) for v in p] for p in coords]
            assert (
                min(sum((a - b) ** 2 for a, b in zip(p, q)) for p, q in combinations(coarse, 2))
                < Decimal("0.999999999") ** 2
            )
        print(
            f"{name}  L4={732 + common}  L5={l5}  incidences={weight}  doubles={b2}  g={g:.9f}  r={r:.9f}  spacing={minimum:.12f}  hops={cost}  bridges/edges/bridgeless={stats}"
        )


if __name__ == "__main__":
    main()
