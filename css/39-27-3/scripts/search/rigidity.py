"""Exhaustion for 19 doubly occupied sites on the unit triangular lattice."""

from itertools import combinations


def norm(i, j):
    return i * i + i * j + j * j


def lower_bound(x, z):
    missing = [{j for j in range(39) if not (u & x[j] or v & z[j])} for u, v in zip(x, z)]
    common = max(len(a & b) for a, b in combinations(missing, 2))
    assert common == 4
    # At most two other full sites can be far from each full site.
    disk = [(i, j) for i in range(5) for j in range(-4, 5) if (i, j) > (0, 0) and norm(i, j) <= 12]
    assert len(disk) == 21
    masks = [
        sum(1 << j for j, (c, d) in enumerate(disk) if norm(a - c, b - d) > 12) for a, b in disk
    ]
    tested = 0
    for g in combinations(range(21), 16):
        bits = sum(1 << i for i in g)
        assert any((masks[i] & bits).bit_count() > 2 for i in g)
        tested += 1
    assert tested == 20349
    return common, tested
