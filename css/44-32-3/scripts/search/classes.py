"""All possible label sets at maximum check weight eighteen."""

from itertools import combinations
from collections import Counter


def match(points):
    if not points:
        yield ()
        return
    a = min(points)
    for b in sorted(points - {a}):
        for other in match(points - {a, b}):
            yield (a + b,) + other


def generate():
    base = {i for i in range(1, 64) if i.bit_count() <= 3}
    for p in match({1, 2, 4, 8, 16, 32}):
        yield base | {63 ^ i for i in p}


def profile(S):
    active = sorted(S)
    weights = tuple(sum((v >> i) & 1 for v in S) for i in range(6))
    triples = Counter(
        sum(v.bit_count() == 4 for v in t)
        for t in combinations(active, 3)
        if t[0] ^ t[1] ^ t[2] == 0
    )
    quads = sum(1 for a, b, c, d in combinations(active, 4) if a ^ b ^ c ^ d == 0)
    return weights, tuple(triples[i] for i in range(4)), quads


def all_sets():
    sets = list(generate())
    assert len(sets) == len({frozenset(S) for S in sets}) == 15
    return sets, {profile(S) for S in sets}
