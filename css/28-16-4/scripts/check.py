"""Check the six archived designs, routing, rounding and both exact certificates."""

from decimal import Decimal
from collections import Counter
from functools import reduce
from operator import xor
from itertools import combinations
from pathlib import Path
import hashlib
import json

ROOT = Path(__file__).resolve().parents[1]
N, K = 28, 16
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
    step2 = min(sq[i][j] for i, j in combinations(range(N), 2) if sq[i][j])
    rad2 = max(sq[i][j] for row in rows for i, j in combinations(row, 2))
    # The exact ideal triangular geometry is checked separately below.
    assert step2 >= (UNIT - UNIT // 10**9) ** 2
    assert rad2 <= (7 * UNIT + UNIT // 10**9) ** 2
    score = Decimal(4 * K * 16 * UNIT**4) / (4 * N * rad2**2)
    cost = sum(tree_cost(row, sq, step2) for row in rows)
    return cost, Decimal(step2).sqrt() / UNIT, Decimal(rad2).sqrt() / UNIT, score


NAMES = ["initial", "minimum", "connected", "packed", "precision", "selected"]


def check_lattice(name, obj, rows):
    pts = obj["indices"]
    assert len(pts) == N
    basis = obj["basis_millionths"]
    assert basis == (
        [[784910, 619610], [-144143, 989557]]
        if name == "precision"
        else [[999279, 38414], [466372, 884608]]
    )
    (a, b), (c, d) = basis
    assert [[a * i + c * j, b * i + d * j] for i, j in pts] == [
        [u * 10**6, v * 10**6] for u, v in obj["coordinates"]
    ]

    def norm(i, j):
        h, k = (x - y for x, y in zip(pts[i], pts[j]))
        return h * h + h * k + k * k

    bound = dict(initial=13, minimum=13, connected=12, packed=9, precision=9, selected=9)
    assert max(norm(i, j) for row in rows for i, j in combinations(row, 2)) == bound[name]


def kernel_sets(cols, w):
    return {t for t in combinations(range(N), w) if not reduce(xor, (cols[i] for i in t))}


def characterize(obj):
    x, z = obj["x"], obj["z"]
    quads = {}
    rows = {}
    for name, side in (("X", x), ("Z", z)):
        assert len(side) == N and len(set(side)) == N and all(0 < v < 64 for v in side)
        rows[name] = supports(side)
        assert sorted(map(len, rows[name])) == [12, 12, 12, 12, 14, 14]
        weights = Counter(sum((a & v).bit_count() % 2 for v in side) for a in range(64))
        assert weights == {0: 1, 12: 7, 14: 48, 16: 7, 28: 1}
        for w in (1, 2, 3):
            assert not kernel_sets(side, w)
        quads[name] = kernel_sets(side, 4)
        assert len(quads[name]) == 707
    assert all(len(set(i) & set(j)) % 2 == 0 for i in rows["X"] for j in rows["Z"])
    common = len(quads["X"] & quads["Z"])
    letters = [(a, b << 6, a ^ (b << 6)) for a, b in zip(x, z)]
    singles = {v for group in letters for v in group}
    doubles = Counter(i ^ j for u, v in combinations(letters, 2) for i in u for j in v)
    assert len(singles) == 84 and sum(doubles.values()) == 3402
    assert not (set(doubles) & (singles | {0}))
    # Each equal-syndrome pair is a disjoint split of a weight-four logical.
    assert sum(m * (m - 1) // 2 for m in doubles.values()) == 3 * (1414 + common)
    return rows, quads, common, len(doubles)


def bridges(coords, rows):
    xy = [tuple(int(val * UNIT) for val in p) for p in coords]
    dist = {
        (i, j): (x - a) ** 2 + (y - b) ** 2
        for i, (x, y) in enumerate(xy)
        for j, (a, b) in enumerate(xy)
        if i < j
    }
    step = min(d for d in dist.values() if d)
    count = []
    total = 0
    for row in rows:
        # Collapse both layers onto one vertex at every occupied site.
        row = sorted(set(xy.index(xy[i]) for i in row))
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


def assert_joint_moments(x, z):
    # Select the linear representatives by translating the missing plane to zero.
    # Weight 16 represents S, weight 14 has both signs and we only need magnitudes.
    def characters(cols):
        words = sorted(
            {sum(((u & a).bit_count() % 2) << i for i, a in enumerate(cols)) for u in range(64)}
        )
        S = [w for w in words if w.bit_count() == 16]
        T = [w for w in words if w.bit_count() == 14 and w % 2 == 0]
        assert (len(S), len(T)) == (7, 24)
        return S + T

    A, B = characters(x), characters(z)
    h2 = h4 = 0
    for i, u in enumerate(A):
        for j, v in enumerate(B):
            h = 14 - (u ^ v).bit_count()
            h2 += h * h
            h4 += h**4
            if i < 7 and j < 7:
                assert abs(h) == 2
            elif i < 7 or j < 7:
                assert abs(h) in (0, 4)
            else:
                assert abs(h) in (2, 6)
    assert h2 == 6916 and h4 == 108304 + 1536 * 9


def main():
    if not __debug__:
        raise RuntimeError("Keep assertions enabled.")
    expected = {
        "initial": (45, 2609, 0, (15, 171, 5), 152, 2256),
        "minimum": (9, 2681, 0, (8, 184, 8), 152, 2400),
        "connected": (9, 2684, 0, (10, 182, 9), 152, 2400),
        "packed": (9, 2684, 0, (0, 222, 12), 152, 2400),
        "precision": (9, 2684, 0, (0, 235, 12), 152, 2400),
        "selected": (9, 2684, 0, (0, 235, 12), 152, 2400),
    }
    for name in NAMES:
        obj = read(f"data/{name}.json")
        rows, quads, common, b2 = characterize(obj)
        supports_all = rows["X"] + rows["Z"]
        coords = obj["coordinates"]
        assert (
            obj["layers"] == 2
            and max(Counter(map(tuple, coords)).values()) == 2
            and len(coords) == N
            and all(v * UNIT == int(v * UNIT) for p in coords for v in p)
        )
        check_lattice(name, obj, supports_all)
        cost, minimum, r, g = measure(coords, supports_all)
        stats = bridges(coords, supports_all)
        # Both kernels have only even words. At weight five a mixed
        # Pauli must consist of two four-sets whose union has size five.
        l5 = sum(len(set(u) & set(v)) == 3 for u in quads["X"] for v in quads["Z"])
        weight = sum(map(len, supports_all))
        assert (common, b2, cost, stats, weight, l5) == expected[name], name
        assert max(map(len, supports_all)) == 14
        if name == "selected":
            assert round(g, 9) == Decimal("0.112867069")
            compare_submission(obj, rows, quads)
            assert len(set(map(tuple, coords))) == 14
            for places in (4, 5, 6):
                rounded = [[round(v, places) for v in point] for point in coords]
                assert len(set(map(tuple, rounded))) == 14
                assert measure(rounded, supports_all)[1] >= 1
            x, z = obj["x"], obj["z"]
            yy = Counter((x[i] ^ x[j], z[i] ^ z[j]) for i, j in combinations(range(N), 2))
            assert Counter(yy.values()) == {1: 333, 2: 18, 3: 3}
            assert_joint_moments(x, z)
        if name == "precision":
            assert round(g, 9) == Decimal("0.112874721")
            other = read("data/selected.json")
            assert all(obj[key] == other[key] for key in ("x", "z", "indices"))
            coarse = {tuple(round(v, 5) for v in p) for p in coords}
            assert (
                min(sum((u - v) ** 2 for u, v in zip(a, b)) for a, b in combinations(coarse, 2))
                < Decimal("0.999999999") ** 2
            )
        print(
            f"{name}  L4={1414 + common}  L5={l5}  incidences={weight}  doubles={b2}  g={g:.9f}  r={r:.9f}  spacing={minimum:.12f}  hops={cost}  bridges/edges/bridgeless={stats}"
        )


if __name__ == "__main__":
    main()
