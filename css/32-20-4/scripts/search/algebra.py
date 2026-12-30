"""Column families for binary CSS [[32,20,4]] and exact logical weight enumerators."""

from collections import Counter
from itertools import combinations
from math import comb


def mul(a, b):
    # The polynomial basis is 1,t,...,t^4 modulo t^5+t^2+1.
    y = 0
    while b:
        if b & 1:
            y ^= a
        b >>= 1
        a <<= 1
        if a & 32:
            a ^= 37
    return y


def power(a, n):
    z = 1
    for _ in range(n):
        z = mul(a, z)
    return z


def family(n):
    x = list(range(32, 64))
    z = [32 + power(a, n) for a in range(32)]
    return x, z


def bits(cols):
    return [sum(((u & v).bit_count() % 2) << i for i, v in enumerate(cols)) for u in range(64)]


def logical(A):
    return [
        sum(
            c
            * sum((-1) ** j * 3 ** (w - j) * comb(s, j) * comb(32 - s, w - j) for j in range(w + 1))
            for s, c in A.items()
        )
        // 4096
        - A[w]
        for w in range(33)
    ]


def profile(x, z):
    a, b = map(bits, (x, z))
    assert len(set(a)) == len(set(b)) == 64
    assert all((i & j).bit_count() % 2 == 0 for i in a for j in b)
    A = Counter((u | v).bit_count() for u in a for v in b)
    L = logical(A)
    assert sum(L) == 2**52 - 4096
    h = Counter(
        Counter(i ^ j for i, j in combinations([u << 6 | v for u, v in zip(x, z)], 2)).values()
    )
    I = sum(k * (k - 1) * v for k, v in h.items()) // 6
    return I, 3038 + sum(h.values()), dict(sorted(A.items())), L


def from_doc(doc):
    return tuple(
        [sum(1 << j for j, r in enumerate(doc["checks"][side]) if i in r) for i in range(32)]
        for side in "XZ"
    )
