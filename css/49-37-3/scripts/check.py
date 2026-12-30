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
N, K = 49, 37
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
    f = obj["design"]
    assert f == 3

    def rot(v):
        return ((v & 7) << 3) | (v >> 3)

    V = (
        {44, 37, 36, 32, 27, 18, 17, 16, 10, 8, 4, 2, 1, 0},
        {48, 43, 36, 32, 29, 18, 16, 9, 8, 6, 4, 2, 1, 0},
    )[obj["kind"]]
    S = set(range(1, 64)) - {v ^ 63 for v in V}
    reps = sorted(v for v in S if v < rot(v))
    fixed = sorted(v for v in S if v == rot(v))
    labels = [v for t in reps for v in [t, rot(t)]] + fixed
    assert labels == obj["x"]
    if "card" in obj:
        a, p = obj["card"], obj["second"]
        assert sorted(a) == sorted(p) == list(range(49)) and 0 <= obj["word"] < 1 << 24
        z = [0] * 49
        for j in range(49):
            z[a[j]] = labels[p[j ^ ((obj["word"] >> (j // 2)) & 1)]]
        from search.shapes import shape, dist

        points = shape(obj["shape"])
        G = {int(i): v for i, v in obj["placed"].items()}
        assert set(G) == {i for i, p in enumerate(points) if any(dist(p, q) > 16 for q in points)}
        assert all(len(G[i]) == 2 - (i == 24) for i in G)
        assert len(set(sum(G.values(), []))) == 25
        for i, j in combinations(G, 2):
            if dist(points[i], points[j]) > 16:
                assert all(
                    not (side[u] & side[v])
                    for side in (labels, z, obj["z"])
                    for u in G[i]
                    for v in G[j]
                )
    else:
        p, q = obj["permutation"], obj["fixed_order"]
        m = len(reps)
        assert sorted(p) == list(range(m)) and sorted(q) == list(range(f))
        assert 0 <= obj["word"] < 1 << m
        z = [
            labels[2 * p[i] + (j ^ ((obj["word"] >> i) & 1))] for i in range(m) for j in range(2)
        ] + [fixed[t] for t in q]
    for group, k in [("switches", 2), ("six", 3)]:
        for move in obj.get(group, []):
            assert len(set(move)) == len(move) == 2 * k and min(move) >= 0 and max(move) < N
            terms = [(labels[i] ^ labels[j], z[i] ^ z[j]) for i, j in zip(move[::2], move[1::2])]
            assert all(
                not reduce(xor, (b for a, b in terms if a >> row & 1), 0) for row in range(6)
            )
            for a, b in zip(move[::2], move[1::2]):
                z[a], z[b] = z[b], z[a]
    assert z == obj["z"]


def lattice_bound(obj):
    from search.lens import lenses, candidates

    for p, q, d, pts, _ in lenses(13):
        assert not candidates(p, q, d, pts, 13)[1]
    print("Ruled out squared check diameter thirteen on 24 double sites.")


def decompose(x, z, triples):
    quads = [
        {t for t in combinations(range(N), 4) if not reduce(xor, (side[j] for j in t))}
        for side in (x, z)
    ]
    assert all(len(s) == 3478 for s in quads)
    a, b = triples["X"], triples["Z"]
    ax, bz = quads
    pa, pb = ({p for t in group for p in combinations(t, 2)} for group in (a, b))
    assert len(pa) == len(pb) == 897
    both = len(pa & pb) - 3 * len(a & b)
    contained = sum(t in a for q in bz for t in combinations(q, 3)) + sum(
        t in b for q in ax for t in combinations(q, 3)
    )
    return (6956, both, contained, len(ax & bz))


def norm(i, j):
    return i * i + i * j + j * j


def geometry(name, obj, allrows):
    coords = obj["coordinates"]
    assert (
        len(coords) == N
        and obj["layers"] == 2
        and sorted(Counter(map(tuple, coords)).values()) == [1] + [2] * 24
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
    assert d2 == dict(initial=25, dense=21, recovery=25, before=21).get(name, 16)
    cost, minimum, r, g = measure(coords, allrows)
    if name == "selected":
        assert round(g, 9) == Decimal("0.026545664")
        for places in range(3, 11):
            rounded = [[round(v, places) for v in point] for point in coords]
            assert len(set(map(tuple, rounded))) == 25 and measure(rounded, allrows)[1] >= 1
        lattice_bound(obj)
    if name == "precision":
        assert round(g, 9) == Decimal("0.026546542")
        rounded = {tuple(round(v, 5) for v in point) for point in coords}
        assert (
            min(sum((i - j) ** 2 for i, j in zip(a, b)) for a, b in combinations(rounded, 2))
            < Decimal("0.999999999") ** 2
        )
    bad, bridges_count, edges = bridges(coords, allrows)
    assert (
        edges
        == dict(
            initial=330,
            connected=444,
            recovery=403,
            dense=409,
            outer=424,
            compact=429,
            edges=434,
            before=432,
            precision=445,
            selected=445,
        )[name]
    )
    assert (cost, bad, bridges_count) == dict(initial=(2, 2, 24), recovery=(0, 0, 2)).get(
        name, (0, 0, 0)
    )
    print(
        f"{name} r={r:.10f} g={g:.10f} step={minimum:.12f} hops={cost} broken={bad} bridges on connected checks={bridges_count} edges={edges}"
    )


def R(x):
    return x * (x - 1) * (x - 2) * (x - 3) // 24


def spectrum(side):
    return [sum(((a & v).bit_count() % 2) << j for j, v in enumerate(side)) for a in range(64)]


def spectral_check(x, z, L4):
    X, Z = map(spectrum, (x, z))
    rows = [[R(20 - (a | b).bit_count() // 2) for b in Z] for a in X]
    assert all((a | b).bit_count() % 2 == 0 for a in X for b in Z)
    assert rows[0][0] == 4845 and sum(rows[0][1:]) == sum(a[0] for a in rows[1:]) == 3671
    assert sum(map(sum, rows)) == 4276 + L4
    for A, B in [(X, Z), (Z, X)]:
        for a in A:
            if a.bit_count() != 30:
                continue
            xs = [5 - (b & ~a).bit_count() // 2 for b in B[1:]]
            assert sum(xs) == 11 and sum(t * t for t in xs) == 55
            assert min(xs) >= -4 and max(xs) <= 5 and sum(map(R, xs)) >= 9
    assert L4 >= 7928


def validate_minimizers(ex):
    from search.classes import orbits, counts

    types = {3478: [6, 30, 21, 5, 1], 3482: [7, 26, 27, 1, 2]}
    for S, G in orbits(ex):
        t, q = counts(S)
        assert t == 299 and q in types
        assert [len(w) for w in supports(S)] == [22] * 6
        weights = [a.bit_count() for a in spectrum(S)[1:]]
        assert Counter(weights) == Counter(dict(zip(range(22, 31, 2), types[q])))
        assert sum(R(20 - w // 2) for w in weights) == (3671 if q == 3478 else 3672)
    for x in range(-4, 6):
        g = 8 * R(x) + 4 * x - x * x - 3 * (x % 2)
        assert g >= 0 and (x not in (-2, 5) or g >= 28) and (x > -3 or g >= 96)
    print("Verified the pure spectra and the polynomial in the weight-four bound.")


def main():
    if not __debug__:
        raise RuntimeError("Keep assertions enabled.")
    from search.classes import enumerate_sets

    hist, ex = enumerate_sets()
    assert sum(hist.values()) == 708845 and min(hist) == (299, 3478)
    assert (
        len(ex) == 510
        and hist[299, 3478] == 405
        and hist[299, 3482] == 105
        and min(q for t, q in hist) == 3467
    )
    validate_minimizers(ex)
    print("Checked 708,845 sets. All 510 minimizers have 299 triples.")
    spectra = read("data/spectra.json")
    for name in NAMES:
        obj = read(f"data/{name}.json")
        verify_assignment(obj)
        x, z = obj["x"], obj["z"]
        rows = {s: supports(side) for s, side in zip("XZ", (x, z))}
        allrows = rows["X"] + rows["Z"]
        assert all(len(t) == 22 for t in allrows)
        assert all(len(set(a) & set(b)) % 2 == 0 for a in rows["X"] for b in rows["Z"])
        triples = {}
        for s, side in zip("XZ", (x, z)):
            assert len(set(side)) == len(side) == 49 and min(side) > 0 and max(side) < 64
            assert sorted(side) in ex
            triples[s] = {
                t for t in combinations(range(N), 3) if not reduce(xor, (side[j] for j in t))
            }
            assert len(triples[s]) == 299
        l3 = 598 + len(triples["X"] & triples["Z"])
        A, L = profile(x, z)
        assert A[0] == 1 and sum(A[1:18]) == 0
        assert spectra[name] == dict(stabilizer=A, logical=L)
        assert L[:4] == [0, 0, 0, l3]
        letters = [(u, v << 6, u | (v << 6)) for u, v in zip(x, z)]
        singles = {u for a in letters for u in a}
        doubles = Counter(i ^ j for a, b in combinations(letters, 2) for i in a for j in b)
        assert (
            len(singles) == 147
            and 0 not in singles
            and 0 not in doubles
            and sum(doubles.values()) == 10584
        )
        assert sum(v * (v - 1) // 2 for v in doubles.values()) == 6 * l3 + 3 * L[4]
        b2 = len(set(doubles) - singles)
        parts = decompose(x, z, triples)
        assert sum(parts) == L[4]
        if l3 == 598:
            spectral_check(x, z, L[4])
        print(name, "L4 terms", parts)
        expected = {
            "initial": (608, 8095, 3644),
            "recovery": (598, 8123, 3671),
            "dense": (598, 8093, 3650),
            "outer": (599, 8179, 3634),
            "compact": (598, 8113, 3665),
            "edges": (598, 8146, 3686),
        }.get(name, (598, 8165, 3688))
        assert (l3, L[4], b2) == (obj["l3"], obj["l4"], obj["b2"]) == expected
        print(name, "L3 L4 B2", expected)
        geometry(name, obj, allrows)
        if name == "selected":
            compare_submission(obj, rows, triples)


if __name__ == "__main__":
    main()
