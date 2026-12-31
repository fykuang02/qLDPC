"""Exact physical Pauli counts via the stabilizer enumerator."""

from collections import Counter
from itertools import product
from math import comb


def span(cols):
    return [sum(((u & v).bit_count() % 2) << i for i, v in enumerate(cols)) for u in range(64)]


def profile(x, z):
    sx, sz = span(x), span(z)
    assert len(set(sx)) == len(set(sz)) == 64
    assert all((a & b).bit_count() % 2 == 0 for a, b in product(sx, sz))
    A = Counter((a | b).bit_count() for a, b in product(sx, sz))
    logical = []
    for w in range(57):
        total = sum(
            c
            * sum((-1) ** j * 3 ** (w - j) * comb(t, j) * comb(56 - t, w - j) for j in range(w + 1))
            for t, c in A.items()
        )
        assert total % 4096 == 0
        logical.append(total // 4096 - A[w])
    assert min(logical) >= 0 and sum(logical) == 2**100 - 4096
    return [A[i] for i in range(57)], logical
