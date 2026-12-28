"""Classify the six unit and fourteen triple seed sets by row permutations."""

from itertools import combinations, permutations
from collections import Counter


R = range(6)
U = [1 << i for i in R]
T = [i for i in range(64) if i.bit_count() == 3]


def quad(x):
    a = Counter(i ^ j for i, j in combinations(x, 2))
    return sum(v * (v - 1) // 2 for v in a.values()) // 3


def spectrum(x):
    return Counter(sum((i & a).bit_count() % 2 for i in x) for a in range(1, 64))


def sets():
    seen = set()
    out = []
    for mis in combinations(T, 6):
        if mis in seen:
            continue
        if not all(sum(1 for j in mis if j & i) == 3 for i in U):
            continue
        for p in permutations(U):
            seen.add(tuple(sorted(sum(v for j, v in enumerate(p) if 1 << j & i) for i in mis)))
        x = sorted(U + list(set(T) - set(mis)))
        out.append(x)
    return out, len(seen)


def quads(x):
    return {
        sum(1 << i for i in c)
        for c in combinations(range(len(x)), 4)
        if not (x[c[0]] ^ x[c[1]] ^ x[c[2]] ^ x[c[3]])
    }
