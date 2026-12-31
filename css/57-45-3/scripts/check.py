"""Check the ten archived designs, routing, rounding and both exact certificates."""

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
N, K = 57, 45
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


NAMES = [
    "initial",
    "connected",
    "recovery",
    "dense",
    "outer",
    "compact",
    "edges",
    "before",
    "precision",
    "selected",
]


def verify_assignment(obj):
    S = {v for v in range(1, 64) if v.bit_count() <= 4 or v == 63}
    rot = lambda v: ((v & 7) << 3) | (v >> 3)
    reps = sorted(v for v in S if v < rot(v))
    if obj["kind"] == 1:
        reps.reverse()
    fixed = sorted(v for v in S if v == rot(v))
    labels = sorted(S) if obj["kind"] == 2 else [v for t in reps for v in [t, rot(t)]] + fixed
    assert labels == obj["x"]
    if "card" in obj:
        a, p = obj["card"], obj["second"]
        assert sorted(a) == sorted(p) == list(range(57)) and 0 <= obj["word"] < 1 << 28
        z = [0] * 57
        for j in range(57):
            z[a[j]] = labels[p[j ^ ((obj["word"] >> (j // 2)) & 1)]]
        points, _, k, s = read("scripts/search/shapes.json")[obj["config"]]
        G = {int(i): v for i, v in obj["placed"].items()}

        def far(i, j):
            a, b = points[i]
            u, v = points[j]
            return norm(a - u, b - v) > 21

        assert set(G) == {i for i in range(29) if any(far(i, j) for j in range(29))}
        assert all(len(G[i]) == 2 - (i == s) for i in G)
        assert len(set(sum(G.values(), []))) == 2 * len(G) - 1 and s in G
        for i, j in combinations(G, 2):
            if far(i, j):
                assert all(
                    not (side[u] & side[v])
                    for side in (labels, z, obj["z"])
                    for u in G[i]
                    for v in G[j]
                )
    else:
        f = len(fixed)
        p, q = obj["permutation"], obj["fixed_order"]
        m = len(reps)
        assert sorted(p) == list(range(m)) and sorted(q) == list(range(f))
        assert 0 <= obj["word"] < 1 << m
        z = [
            labels[2 * p[i] + (j ^ ((obj["word"] >> i) & 1))] for i in range(m) for j in range(2)
        ] + [fixed[t] for t in q]
    for group, k in [("switches", 2), ("six", 3), ("mixed", 0)]:
        for move in obj.get(group, []):
            assert (
                len(set(move)) == len(move)
                and len(move) in ((2 * k,) if k else (4, 6, 8))
                and min(move) >= 0
                and max(move) < N
            )
            terms = [(labels[i] ^ labels[j], z[i] ^ z[j]) for i, j in zip(move[::2], move[1::2])]
            assert all(
                not reduce(xor, (b for a, b in terms if a >> row & 1), 0) for row in range(6)
            )
            for a, b in zip(move[::2], move[1::2]):
                z[a], z[b] = z[b], z[a]
    assert z == obj["z"]


def decompose(x, z, triples):
    quads = [
        {t for t in combinations(range(N), 4) if not reduce(xor, (side[j] for j in t))}
        for side in (x, z)
    ]
    assert all(len(s) == 6475 for s in quads)
    a, b = triples["X"], triples["Z"]
    ax, bz = quads
    pa, pb = ({p for t in group for p in combinations(t, 2)} for group in (a, b))
    assert len(pa) == len(pb) == 1440
    both = len(pa & pb) - 3 * len(a & b)
    contained = sum(t in a for q in bz for t in combinations(q, 3)) + sum(
        t in b for q in ax for t in combinations(q, 3)
    )
    return (len(ax) + len(bz), both, contained, len(ax & bz))


def norm(i, j):
    return i * i + i * j + j * j


def geometry(name, obj, allrows):
    coords = obj["coordinates"]
    assert (
        len(coords) == N
        and obj["layers"] == 2
        and sorted(Counter(map(tuple, coords)).values()) == [1] + [2] * 28
    )
    (a, b), (c, d) = obj["integer_basis"]
    u = 10 ** obj["decimals"]
    sites = obj["indices"]
    assert [[v * u, w * u] for v, w in coords] == [
        [a * i + c * j + obj["offset"][0], b * i + d * j + obj["offset"][1]] for i, j in sites
    ]
    d2 = max(
        norm(sites[i][0] - sites[j][0], sites[i][1] - sites[j][1])
        for row in allrows
        for i, j in combinations(row, 2)
    )
    assert d2 == [28, 28, 27, 28, 21, 21, 21, 25, 21, 21][NAMES.index(name)]
    cost, minimum, r, g = measure(coords, allrows)
    if name == "selected":
        assert round(g, 9) == Decimal("0.016110754")
        for places in range(3, 11):
            rounded = [[round(v, places) for v in point] for point in coords]
            assert len(set(map(tuple, rounded))) == 29 and measure(rounded, allrows)[1] >= 1
    if name == "precision":
        rounded = {tuple(round(v, 5) for v in point) for point in coords}
        assert (
            min(sum((i - j) ** 2 for i, j in zip(a, b)) for a, b in combinations(rounded, 2))
            < Decimal("0.999999999") ** 2
        )
    bad, bridges_count, edges = bridges(coords, allrows)
    assert edges == [434, 601, 564, 577, 594, 593, 593, 580, 598, 598][NAMES.index(name)]
    assert (cost, bad, bridges_count) == tuple(
        [
            [3, 3, 18],
            [0, 0, 0],
            [0, 0, 0],
            [0, 0, 0],
            [0, 0, 0],
            [0, 0, 0],
            [0, 0, 0],
            [0, 0, 0],
            [0, 0, 0],
            [0, 0, 0],
        ][NAMES.index(name)]
    )
    print(
        f"{name} r={r:.10f} g={g:.10f} spacing={minimum:.12f} hops={cost} broken={bad} bridges={bridges_count} edges={edges}"
    )


def binary_rank(rows):
    piv = {}
    for v in rows:
        while v:
            key = v.bit_length()
            if key not in piv:
                piv[key] = v
                break
            v ^= piv[key]
    return len(piv)


def spectral_check(x, z, L4):
    from spectra import span

    X, Z = span(x), span(z)
    U = [[43 - (a | b).bit_count() for b in Z] for a in X]
    lam = [4 * t - 1 for row in U for t in row]
    assert [sum(v**i for v in lam) for i in range(5)] == [
        4096 * y for y in (1, 0, 171, 6102, 156501 + 24 * L4)
    ]
    D = sum(u % 4 == 0 for row in U for u in row)
    bounds = []
    for left, right, values in [(X, Z, U), (Z, X, list(zip(*U)))]:
        assert all(right[1 << i].bit_count() % 2 == 1 for i in range(6))
        basis = [right[1 << i] ^ right[32] for i in range(5)]
        mats = []
        ranks = []
        for a, row in zip(left, values):
            matrix = tuple(
                sum(((p & q & ~a).bit_count() % 2) << j for j, q in enumerate(basis)) for p in basis
            )
            rank = binary_rank(matrix)
            assert rank in (0, 2, 4)
            assert sum(t % 2 == 0 for t in row) == 32
            assert sum(t % 4 == 0 for t in row) >= [0, 8, 12][rank // 2]
            if not rank and row[0] % 4 == 0:
                assert sum(t % 4 == 0 for t in row) >= 16
            mats.append(sum(v << (5 * i) for i, v in enumerate(matrix)))
            ranks.append(rank)
        for i in range(64):
            for j in range(6):
                assert mats[i ^ (1 << j)] == mats[i] ^ mats[1 << j] ^ mats[0]
        assert ranks[0] == 4
        if 0 in ranks:
            m = ranks.count(0)
            assert m in (1, 2, 4, 8, 16, 32)
            p = ranks.index(0)
            assert all(ranks[i] + ranks[i ^ p] >= 4 for i in range(64))
            if m == 32:
                assert sum(row[0] % 4 == 0 for row, r in zip(values, ranks) if not r) >= 4
        bound = sum(
            [0, 8, 12][r // 2] + 16 * (r == 0 and row[0] % 4 == 0) for r, row in zip(ranks, values)
        )
        assert 448 <= bound <= D
        bounds.append((tuple(ranks.count(i) for i in range(0, 5, 2)), bound))
    mixed = [v for row in U[1:] for v in row[1:]]
    assert [sum(t**i for t in mixed) for i in range(5)] == [
        3969,
        -789,
        17145,
        -12717,
        384 * L4 - 5622351,
    ]
    assert all(
        t**4 >= 10 * t * t - 9 - 15 * (t % 2 == 0) + 24 * (t % 4 == 0) for t in range(-14, 44)
    )
    assert sum(t % 2 == 0 for t in mixed) == 1984
    assert sum(t % 4 == 0 for t in mixed) == D - 24
    assert 16 * L4 >= 16 * 14916 + D and L4 >= 14944
    print("D and polar ranks", D, bounds)


def main():
    if not __debug__:
        raise RuntimeError("Keep assertions enabled.")
    S = sorted(v for v in range(1, 64) if v.bit_count() <= 4 or v == 63)
    assert len(S) == 57
    assert Counter(sum((v & i).bit_count() % 2 for v in S) for i in range(1, 64)) == {
        26: 1,
        27: 6,
        28: 15,
        29: 20,
        30: 15,
        31: 6,
    }
    p = Counter(a ^ b for a, b in combinations(S, 2))
    assert all(p[v] == 25 + (v.bit_count() in (2, 5)) for v in range(1, 64))
    assert sum(n * (n - 1) // 2 for n in p.values()) == 3 * 6475
    spectra = read("data/spectra.json")
    for name in NAMES:
        obj = read(f"data/{name}.json")
        verify_assignment(obj)
        x, z = obj["x"], obj["z"]
        rows = {s: supports(side) for s, side in zip("XZ", (x, z))}
        allrows = rows["X"] + rows["Z"]
        assert all(len(t) == 27 for t in allrows)
        assert all(len(set(a) & set(b)) % 2 == 0 for a in rows["X"] for b in rows["Z"])
        triples = {}
        for s, side in zip("XZ", (x, z)):
            assert len(set(side)) == len(side) == 57 and min(side) > 0 and max(side) < 64
            assert sorted(side) == S
            triples[s] = {
                t for t in combinations(range(N), 3) if not reduce(xor, (side[j] for j in t))
            }
            assert len(triples[s]) == 480
        l3 = 960 + len(triples["X"] & triples["Z"])
        A, L = profile(x, z)
        assert A[0] == 1 and sum(A[1:26]) == 0
        assert spectra[name] == dict(stabilizer=A, logical=L)
        assert L[:4] == [0, 0, 0, l3]
        letters = [(u, v << 6, u | (v << 6)) for u, v in zip(x, z)]
        singles = {u for a in letters for u in a}
        doubles = Counter(i ^ j for a, b in combinations(letters, 2) for i in a for j in b)
        assert (
            len(singles) == 171
            and 0 not in singles
            and 0 not in doubles
            and sum(doubles.values()) == 14364
        )
        assert sum(v * (v - 1) // 2 for v in doubles.values()) == 6 * l3 + 3 * L[4]
        b2 = len(set(doubles) - singles)
        parts = decompose(x, z, triples)
        assert sum(parts) == L[4]
        if l3 == 960:
            spectral_check(x, z, L[4])
            assert b2 <= 3924
        print(name, "L4 terms", parts)
        expected = tuple(
            [
                [981, 15151, 3866],
                [981, 15151, 3866],
                [961, 15219, 3880],
                [961, 15199, 3858],
                [961, 15217, 3859],
                [960, 15147, 3894],
                [960, 15190, 3912],
                [960, 15190, 3912],
                [960, 15190, 3912],
                [960, 15190, 3912],
            ][NAMES.index(name)]
        )
        assert (l3, L[4], b2) == (obj["l3"], obj["l4"], obj["b2"]) == expected
        print(name, "L3 L4 B2", expected)
        geometry(name, obj, allrows)
        if name == "selected":
            compare_submission(obj, rows, triples)


if __name__ == "__main__":
    main()
