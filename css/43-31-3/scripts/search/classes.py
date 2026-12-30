"""Enumerate every 43-label set in six rows of weight at most eighteen."""

from itertools import combinations, product, combinations_with_replacement
from collections import Counter, defaultdict
from functools import lru_cache


def rot(v):
    return ((v & 27) << 1) | ((v & 36) >> 2)


def degrees(A):
    return tuple(sum((v >> i) & 1 for v in A) for i in range(6))


def compositions(n):
    for c in combinations_with_replacement(range(6), n):
        yield tuple(c.count(i) for i in range(6))


@lru_cache(None)
def omitted(q):
    table = defaultdict(list)
    for vals in combinations([v for v in range(1, 64) if v.bit_count() == 3], q):
        table[degrees(vals)].append(vals)
    return table


def generate():
    # Start with all 41 labels of weight <= 3, each row of weight 16.
    group = [tuple(v for v in range(1, 64) if v.bit_count() == w) for w in range(7)]
    base = set(sum(group[1:4], ()))
    for a, b, c, d, e in product(range(2), range(3), range(7), range(4), range(2)):
        slack = 6 - 2 * a - b - c - 2 * d - 3 * e
        if slack < 0 or -2 - a - b + c + d + e < 0:
            continue
        table = omitted(-2 - a - b + c + d + e)
        for A, B, C, D, E in product(
            *(
                combinations(g, q)
                for g, q in zip([group[i] for i in (1, 2, 4, 5, 6)], (a, b, c, d, e))
            )
        ):
            small = A + B
            big = C + D + E
            need = tuple(i - j for i, j in zip(degrees(big), degrees(small)))
            for extra in compositions(slack):
                target = tuple(i + j - 2 for i, j in zip(need, extra))
                for T in table.get(target, ()):
                    yield 108 - slack, (base - set(small + T)) | set(big)


def flip(v):
    return ((v & 7) << 3) | (v >> 3)


def count(S):
    T = set(range(1, 64)) - S
    return 221 - sum((a ^ b) in T for a, b in combinations(T, 2)) // 3


def enumerate_sets():
    hist = {w: Counter() for w in range(104, 109)}
    best = 1000
    example = []
    cyc = []
    paired = []
    for w, S in generate():
        n = count(S)
        hist[w][n] += 1
        if n < best:
            best = n
            example = []
        if n == best:
            example.append(sorted(S))
        if all(rot(v) in S for v in S):
            cyc.append((n, w, sorted(S)))
        if all(flip(v) in S for v in S):
            paired.append((n, w, sorted(S)))
    return hist, example, sorted(cyc), sorted(paired)
