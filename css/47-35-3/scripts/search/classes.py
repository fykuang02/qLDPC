"""Use the complementary graph on six labelled bits."""

from itertools import combinations
from collections import Counter


def generate():
    base = {v for v in range(1, 64) if v.bit_count() <= 3}
    for edges in combinations(list(combinations(range(6), 2)), 6):
        if sorted(Counter(v for e in edges for v in e).values()) != [2] * 6:
            continue
        E = set(edges)
        triangles = sum(
            (i, j) in E and (j, k) in E and (i, k) in E for i, j, k in combinations(range(6), 3)
        )
        assert triangles in (0, 2)
        yield (
            "cycle" if not triangles else "triangles",
            base | {63 ^ (1 << i) ^ (1 << j) for i, j in edges},
        )


def counts(S):
    c = Counter(a ^ b for a, b in combinations(S, 2))
    return sum(c[a] for a in S) // 3, sum(v * (v - 1) // 2 for v in c.values()) // 3


def enumerate_sets():
    index = Counter()
    ex = []
    for kind, S in generate():
        n, q = counts(S)
        T = set(range(1, 64)) - S
        a, b = counts(T)
        assert n == 275 - a and q == 2885 + a + b
        assert all(sum(v >> i & 1 for v in S) == 20 for i in range(6))
        index[kind, a, b, n, q] += 1
        if n == 269:
            ex.append(sorted(S))
    return index, ex
