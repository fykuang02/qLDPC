"""Enumerate the fourteen omitted nonzero labels via their six-bit complements."""

from collections import Counter, defaultdict
from itertools import combinations, permutations, product
from functools import lru_cache

D = [[v for v in range(63) if v.bit_count() == w] for w in range(6)]


def degree(v):
    return sum(((v >> i) & 1) << (5 * i) for i in range(6))


@lru_cache(None)
def groups(m):
    out = defaultdict(list)
    for g in combinations(D[2], m):
        out[sum(map(degree, g))].append(g)
    return out


@lru_cache(None)
def deficits(s):
    return [
        sum(v << (5 * i) for i, v in enumerate(p))
        for p in product(range(s + 1), repeat=6)
        if sum(p) == s
    ]


def generate():
    top = degree(63) * 4
    for empty in [1, 0]:
        for n in range(6, -1, -1):
            m = 14 - empty - n
            spare = 24 - (2 * m + n)
            if spare < 0:
                continue
            for singles in combinations(D[1], n):
                fixed = ((0,) if empty else ()) + singles
                for h in range(spare // 3 + 1):
                    for f in range((spare - 3 * h) // 2 + 1):
                        for t in range(spare - 3 * h - 2 * f + 1):
                            rest = spare - 3 * h - 2 * f - t
                            B = groups(m - t - f - h)
                            slack = deficits(rest)
                            for extra in product(
                                combinations(D[5], h), combinations(D[4], f), combinations(D[3], t)
                            ):
                                tail = fixed + extra[0] + extra[1] + extra[2]
                                budget = top - sum(map(degree, tail))
                                for s in slack:
                                    for pairs in B.get(budget - s, ()):
                                        yield tail + pairs


def counts(S):
    c = Counter(a ^ b for a, b in combinations(S, 2))
    return sum(c[a] for a in S) // 3, sum(v * (v - 1) // 2 for v in c.values()) // 3


def enumerate_sets():
    hist = Counter()
    ex = []
    best = 1000
    for V in generate():
        U = {63 ^ v for v in V}
        a, b = counts(U)
        n, q = 308 - a, 3451 + a + b
        hist[n, q] += 1
        if n < best:
            ex = []
            best = n
        if n == best:
            S = set(range(1, 64)) - U
            assert len(S) == 49 and all(sum(v >> i & 1 for v in S) <= 22 for i in range(6))
            assert counts(S) == (n, q)
            ex.append(sorted(S))
    return hist, ex


def orbits(ex):
    remaining = set(map(tuple, ex))
    while remaining:
        S = min(remaining)
        G = {
            tuple(sorted(sum(1 << p[i] for i in range(6) if v >> i & 1) for v in S))
            for p in permutations(range(6))
        }
        assert G <= remaining
        yield S, G
        remaining -= G
