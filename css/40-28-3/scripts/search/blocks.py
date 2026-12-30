"""Initialize a 20-site patch with a double-occupied tip."""

from itertools import combinations
from functools import lru_cache


def nonadjacent(x, z):
    v = [a | (b << 6) for a, b in zip(x, z)]
    return [{i for i, u in enumerate(v) if not (a & u)} for a in v]


@lru_cache(maxsize=4)
def stems(x, z):
    missing = nonadjacent(x, z)
    blocks = [
        (i, j, k, l)
        for i, j in combinations(range(40), 2)
        for k, l in combinations(sorted(missing[i] & missing[j]), 2)
    ]
    out = []
    for tip in combinations(range(40), 2):
        m = missing[tip[0]] & missing[tip[1]]
        if len(m) < 8:
            continue
        ends = [b for b in blocks if set(tip).isdisjoint(b) and b[0] in m and b[1] in m]
        for a, b in combinations(ends, 2):
            if len(set(a + b)) != 8:
                continue
            pool = tuple(sorted(m - set(a + b)))
            if len(pool) < 4:
                continue
            extra = [
                c
                for c in blocks
                if c[0] < c[2] and set(c).isdisjoint(tip + a + b) and len(set(pool) - set(c)) >= 4
            ]
            if extra:
                out.append((tip, a, b, pool, extra))
    return out
