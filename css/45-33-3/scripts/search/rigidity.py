"""Exclude squared diameter twelve by considering the 22 double sites of a unit triangular lattice."""

from itertools import combinations


def norm(i, j):
    return i * i + i * j + j * j


def lower_bound(x, z):
    missing = [{j for j in range(45) if not (u & x[j] or v & z[j])} for u, v in zip(x, z)]
    common = max(len(a & b) for a, b in combinations(missing, 2))
    cap = common // 2
    assert cap <= 5
    pts = [(i, j) for i in range(9) for j in range(-8, 9) if (i, j) > (0, 0) and norm(i, j) <= 48]
    pts.sort(key=lambda p: norm(*p))
    assert sum(norm(*p) <= 12 for p in pts) == 21
    masks = [sum(1 << j for j, (c, d) in enumerate(pts) if norm(a - c, b - d) > 12) for a, b in pts]
    stats = []
    for r in range(cap + 1):
        tested = survive = 0
        for g in combinations(range(21), 21 - r):
            tested += 1
            bits = sum(1 << i for i in g)
            if any((masks[i] & bits).bit_count() > cap for i in g):
                continue
            survive += 1
            choices = [j for j in range(21, len(pts)) if (masks[j] & bits).bit_count() < cap]
            for add in combinations(choices, r):
                u = bits + sum(1 << j for j in add)
                assert any((masks[i] & u).bit_count() + (i >= 21) > cap for i in g + add)
        stats.append((tested, survive))
    return common, stats
