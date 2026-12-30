"""Check the seven archived designs, routing, rounding and both exact certificates."""

from decimal import Decimal
from spectra import profile
from collections import Counter
from functools import reduce
from operator import xor
from itertools import combinations
from pathlib import Path
import hashlib
import json

ROOT = Path(__file__).resolve().parents[1]
N, K = 41, 29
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


def compare_submission(data, checks, triples):
    doc = read("evidence/submission.json")
    assert (doc["n"], doc["k"], doc["distance"]["d"], doc["code_type"]) == (N, K, 3, "CSS")
    assert doc["checks"] == checks
    assert doc["locality"]["coordinates"] == data["coordinates"]
    assert doc["locality"].get("layers", 1) == data["layers"]
    for side, opposite in (("X", "Z"), ("Z", "X")):
        witness = doc["distance"][side]
        assert witness["value"] == 3 and tuple(sorted(witness["witness"])) in triples[opposite]
        assert witness["witness_provenance"]["survived_samples"] >= 2_100_000
    cert = read("evidence/submission-cert.json")
    sat = read("evidence/sat.json")
    for record in (cert, sat):
        assert record["d_exact"] and record["d"] == 3
        assert all(record["sides"][s]["exact"] and record["sides"][s]["value"] == 3 for s in "XZ")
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
    score = Decimal(4 * K * 9 * UNIT**4) / (4 * N * rad2**2)
    cost = sum(tree_cost(row, sq, step2) for row in rows)
    return cost, Decimal(step2).sqrt() / UNIT, Decimal(rad2).sqrt() / UNIT, score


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
    broken = 0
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
            broken += 1
            continue
        count.append(sum(not connected(e) for e in edges))
    return broken, sum(count), total


NAMES = ["initial", "connected", "recovery", "dense", "before", "precision", "selected"]


def verify_assignment(obj):
    S = {i for i in range(1, 64) if i.bit_count() <= 3}
    assert set(obj["x"]) == set(obj["z"]) == S
    p = obj["permutation"]
    if obj["mode"] == "cyclic":

        def rot(v):
            return ((v & 27) << 1) | ((v & 36) >> 2)

        reps = sorted(t for t in S if t < rot(t) and t < rot(rot(t)))
        labels = [v for t in reps for v in [t, rot(t), rot(rot(t))]] + [7, 56]
        assert labels == obj["x"]
        s = obj["shifts"]
        assert (
            sorted(p) == list(range(13))
            and all(0 <= v < 3 for v in s)
            and len(s) == 13
            and s[-1] == 0
        )
        assert obj["word"] == sum(v * 3**i for i, v in enumerate(s))
        assert obj["z"] == [
            labels[3 * p[i] + (s[i] + j) % 3] for i in range(13) for j in range(3)
        ] + [7, 56]
    else:
        assert obj["mode"] == "pair" and obj["fixed"] == 3

        def rot2(v):
            return ((v & 7) << 3) | (v >> 3)

        reps = sorted(v for v in S if v < rot2(v))
        fixed = sorted(v for v in S if v == rot2(v))
        labels = [v for t in reps for v in [t, rot2(t)]] + fixed
        assert labels == obj["x"]
        q = obj["fixed_order"]
        assert sorted(p) == list(range(19)) and sorted(q) == list(range(3))
        assert 0 <= obj["word"] < 1 << 19
        assert obj["z"] == [
            labels[2 * p[i] + (j ^ ((obj["word"] >> i) & 1))] for i in range(19) for j in range(2)
        ] + [fixed[t] for t in q]


def lattice_bound(obj):
    x, z = obj["x"], obj["z"]
    from search.rigidity import lower_bound

    assert lower_bound(x, z) == (9, [(210, 0), (1330, 0), (5985, 0), (20349, 2), (54264, 70)])
    print("Ruled out squared diameter twelve on twenty double sites.")


def norm(i, j):
    return i * i + i * j + j * j


def geometry(name, obj, allrows):
    coords = obj["coordinates"]
    assert (
        len(coords) == N
        and obj["layers"] == 2
        and sorted(Counter(map(tuple, coords)).values()) == [1] + [2] * 20
    )
    (a, b), (c, d) = obj["integer_basis"]
    u = 10 ** obj["decimals"]
    sites = obj["indices"]
    assert [[v * u, w * u] for v, w in coords] == [[a * i + c * j, b * i + d * j] for i, j in sites]
    d2 = max(
        norm(sites[i][0] - sites[j][0], sites[i][1] - sites[j][1])
        for row in allrows
        for i, j in combinations(row, 2)
    )
    assert d2 == dict(initial=21, dense=19, recovery=16).get(name, 13)
    cost, minimum, r, g = measure(coords, allrows)
    if name == "selected":
        assert round(g, 9) == Decimal("0.037666583")
        for places in range(3, 11):
            rounded = [[round(v, places) for v in point] for point in coords]
            assert len(set(map(tuple, rounded))) == 21 and measure(rounded, allrows)[1] >= 1
        lattice_bound(obj)
    if name == "precision":
        assert round(g, 9) == Decimal("0.037667753")
        rounded = {tuple(round(v, 5) for v in point) for point in coords}
        assert (
            min(sum((i - j) ** 2 for i, j in zip(a, b)) for a, b in combinations(rounded, 2))
            < Decimal("0.999999999") ** 2
        )
    bad, bridges_count, edges = bridges(coords, allrows)
    assert (
        edges
        == dict(
            initial=184,
            connected=280,
            recovery=312,
            dense=282,
            before=296,
            precision=304,
            selected=304,
        )[name]
    )
    assert (cost, bad, bridges_count) == (
        (14, 9, 9) if name == "initial" else (0, 0, 1) if name == "connected" else (0, 0, 0)
    )
    print(
        f"{name} r={r:.10f} g={g:.10f} step={minimum:.12f} hops={cost} broken={bad} bridges on connected checks={bridges_count} edges={edges}"
    )


def main():
    if not __debug__:
        raise RuntimeError("Keep assertions enabled.")
    S = {i for i in range(1, 64) if i.bit_count() <= 3}
    assert len(S) == 41 and {len(row) for row in supports(sorted(S))} == {16}
    patterns = Counter(
        tuple(sorted(u.bit_count() for u in t)) for t in combinations(S, 3) if not reduce(xor, t)
    )
    assert patterns == {(1, 1, 2): 15, (1, 2, 3): 60, (2, 2, 2): 20, (2, 3, 3): 90}
    print("Verified all 185 zero-sum supports per side.")
    spectra = read("data/spectra.json")
    for name in NAMES:
        obj = read(f"data/{name}.json")
        verify_assignment(obj)
        x, z = obj["x"], obj["z"]
        rows = {s: supports(side) for s, side in zip("XZ", (x, z))}
        allrows = rows["X"] + rows["Z"]
        assert all(len(t) == 16 for t in allrows)
        assert all(len(set(a) & set(b)) % 2 == 0 for a in rows["X"] for b in rows["Z"])
        triples = {}
        for s, side in zip("XZ", (x, z)):
            assert len(set(side)) == len(side) == 41 and min(side) > 0 and max(side) < 64
            assert Counter(v.bit_count() for v in side) == {1: 6, 2: 15, 3: 20}
            triples[s] = {
                t for t in combinations(range(N), 3) if not reduce(xor, (side[j] for j in t))
            }
            assert len(triples[s]) == 185
        l3 = 370 + len(triples["X"] & triples["Z"])
        A, L = profile(x, z)
        assert A[0] == 1 and sum(A[1:10]) == 0
        assert spectra[name] == dict(stabilizer=A, logical=L)
        assert L[:4] == [0, 0, 0, l3]
        letters = [(u, v << 6, u | (v << 6)) for u, v in zip(x, z)]
        singles = {u for a in letters for u in a}
        doubles = Counter(i ^ j for a, b in combinations(letters, 2) for i in a for j in b)
        assert (
            len(singles) == 123
            and 0 not in singles
            and 0 not in doubles
            and sum(doubles.values()) == 7380
        )
        assert sum(v * (v - 1) // 2 for v in doubles.values()) == 6 * l3 + 3 * L[4]
        b2 = len(set(doubles) - singles)
        expected = {
            "initial": (373, 3998, 2931),
            "connected": (370, 3967, 3011),
            "recovery": (370, 3920, 3051),
            "dense": (370, 3902, 3009),
        }.get(name, (370, 3935, 3021))
        assert (l3, L[4], b2) == (obj["l3"], obj["l4"], obj["b2"]) == expected
        print(name, "L3 L4 B2", expected)
        geometry(name, obj, allrows)
        if name == "selected":
            compare_submission(obj, rows, triples)


if __name__ == "__main__":
    main()
