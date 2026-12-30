"""Bound the check diameter using the twenty-one fully occupied sites of a unit triangular lattice."""

from itertools import combinations


def norm(i, j):
    return i * i + i * j + j * j


def lower_bound(x, z):
    missing = [{j for j in range(43) if not (u & x[j] or v & z[j])} for u, v in zip(x, z)]
    common = max(len(a & b) for a, b in combinations(missing, 2))
    assert common <= 7
    # No site has more than three neighbors at squared distance > 12.
    # Two sites must have a common near neighbor, so distance^2 <= 48.
    pts = [(i, j) for i in range(9) for j in range(-8, 9) if (i, j) > (0, 0) and norm(i, j) <= 48]
    pts.sort(key=lambda p: norm(*p))
    assert sum(norm(*p) <= 12 for p in pts) == 21
    masks = [sum(1 << j for j, (c, d) in enumerate(pts) if norm(a - c, b - d) > 12) for a, b in pts]
    stats = []
    for r in range(4):
        tested = survive = 0
        for g in combinations(range(21), 20 - r):
            tested += 1
            bits = sum(1 << i for i in g)
            if any((masks[i] & bits).bit_count() > 3 for i in g):
                continue
            survive += 1
            choices = [j for j in range(21, len(pts)) if (masks[j] & bits).bit_count() <= 2]
            for add in combinations(choices, r):
                u = bits + sum(1 << j for j in add)
                assert any((masks[i] & u).bit_count() + (i >= 21) > 3 for i in g + add)
        stats.append((tested, survive))
    return common, stats
