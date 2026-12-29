"""Enumerate reduced quotient incidence tables and compatible binary rows."""

from itertools import permutations, product, combinations
from collections import Counter
import numpy as np


def dot(i, j):
    return (i & j).bit_count() % 2


P = range(1, 8)


def linear():
    for a, b, c in permutations(P, 3):
        if c != a ^ b:
            yield (0, a, b, a ^ b, c, c ^ a, c ^ b, c ^ a ^ b)


def tables():
    G = list(linear())
    dual = {
        B: [
            next(w for w in range(8) if all(dot(w, B[q]) == dot(v, q) for q in (1, 2, 4)))
            for v in range(8)
        ]
        for B in G
    }
    for k in range(4):
        m = (1 << k) - 1
        group = [
            (A, dual[B]) for A in G for B in G if all((A[p] & m) == B[p & m] for p in (1, 2, 4))
        ]
        marked = set()
        for v in permutations(P):
            if v in marked:
                continue
            if not all(dot(p & m, v[p - 1]) if p & m else (v[p - 1] & m) == 0 for p in P):
                continue
            for A, D in group:
                w = [0] * 7
                for p in P:
                    w[A[p] - 1] = D[v[p - 1]]
                marked.add(tuple(w))
            points = []
            for p in P:
                for q in P:
                    e = dot(q, v[p - 1])
                    if (not p & m and e) or (p & m and (q == p & m or not e)):
                        points.append((p, q))
            assert len(points) == 28
            assert all(sum(j == q for i, j in points) == 4 for q in P)
            yield k, v, points


def characters(points):
    return np.array(
        [
            sum(1 << i for i, (p, q) in enumerate(points) if dot(a, p) ^ dot(b, q))
            for a, b in product(range(8), repeat=2)
        ],
        dtype=np.uint32,
    )


def valid(rows, chars, same):
    a = np.bitwise_count(rows[:, None] ^ chars)
    if same:
        return np.all((a == 8) | (a == 12) | (a == 16) | (a == 20), axis=1)
    return np.all((a == 10) | (a == 14) | (a == 18), axis=1)


def forms(points, chars, axis):
    fibers = [[i for i, x in enumerate(points) if x[axis] == p] for p in P]
    opts = [[1 << f[0] | 1 << j for j in f[1:]] for f in fibers]
    signs = [
        sum(1 << i for j, t in zip((5, 6, 7), a) if t for i in fibers[j - 1])
        for a in product(range(2), repeat=3)
    ]
    # Set first entry in fibers 1,2,3,4 by adding a quotient-affine word.
    raw = np.array([sum(v) ^ s for v in product(*opts) for s in signs], np.uint32)
    return raw[valid(raw, chars, False)]


FULL = (1 << 28) - 1


def triples(a):
    keys = {int(x): i for i, x in enumerate(a)}
    result = []
    for i, j in combinations(range(len(a)), 2):
        k = keys.get(int(a[i] ^ a[j]) ^ FULL, -1)
        if k > j:
            result.append([i, j, k])
    return np.array(result, dtype=int).reshape(-1, 3)


def pairs(a, b, A, B, H):
    ok = np.empty((len(a), len(b)), bool)
    for i in range(len(a)):
        ok[i] = valid(a[i] ^ b, H, True)
    C = ok[A].all(axis=1)
    for i, c in enumerate(C):
        if c.sum() < 3:
            continue
        for j in np.flatnonzero((c[B]).all(axis=1)):
            yield i, j


def lift(pts, forms, sel, axis):
    u, v = map(int, forms[sel[:2]])
    return [4 * p[axis] + ((u >> i) & 1) + 2 * ((v >> i) & 1) for i, p in enumerate(pts)]


def yy(x, z):
    labels = [u * 32 + v for u, v in zip(x, z)]
    h = Counter(u ^ v for u, v in combinations(labels, 2))
    assert sum(m * (m - 1) // 2 for m in h.values()) == 27
    return len(h)


def run():
    allh = Counter()
    best = 0
    results = []
    for k, v, pts in tables():
        H = characters(pts)
        a, b = [forms(pts, H, j) for j in (0, 1)]
        A, B = map(triples, [a, b])
        h = Counter()
        for i, j in pairs(a, b, A, B, H):
            x = lift(pts, a, A[i], 0)
            z = lift(pts, b, B[j], 1)
            m = yy(x, z)
            h[m] += 1
            if m > best:
                best = m
                results = []
            if m == best:
                results.append((x, z))
        print(k, v, len(a), len(b), len(A), len(B), h, flush=True)
        allh.update(h)
    print("total", allh, flush=True)
    assert allh == {351: 88785, 352: 29980, 353: 2856, 354: 302}
    return results


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Keep assertions enabled.")
    run()
