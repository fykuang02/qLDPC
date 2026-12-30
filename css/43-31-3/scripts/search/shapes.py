"""Candidate patches with one singly occupied site listed last."""

from itertools import combinations
from functools import lru_cache


def dist(a, b):
    x, y = a[0] - b[0], a[1] - b[1]
    return x * x + x * y + y * y


def norm(p):
    return dist(p, (0, 0))


def rot(p):
    i, j = p
    return (-j, i + j)


def canonical(points):
    P = set(points)
    images = []
    for k in range(6):
        images.extend([tuple(sorted(P)), tuple(sorted((y, x) for x, y in P))])
        P = {rot(p) for p in P}
    return min(images)


@lru_cache(None)
def extensions():
    return sorted(
        {
            canonical(T)
            for T in combinations(
                [(i, j) for i in range(-3, 4) for j in range(-3, 4) if norm((i, j)) == 7], 3
            )
        }
    )


@lru_cache(None)
def patch(h):
    center = [(i, j) for i in range(-2, 3) for j in range(-2, 3) if abs(i + j) <= 2]
    if h >= 90:
        a, b, d = [(1, 0, 2), (1, 1, 3), (2, 1, 5)][h - 90]
        return sorted(
            sorted(
                ((i, j) for i in range(-4, 5) for j in range(-4, 5)),
                key=lambda p: dist((d * p[0], d * p[1]), (a, b)),
            )[:22]
        )
    return center + list(extensions()[h])


@lru_cache(None)
def shape(h):
    pts = patch(h // 100)
    i = h % 100
    return pts[:i] + pts[i + 1 :] + [pts[i]]


def caps(h):
    pts = shape(h)
    deg = [sum((1 if j == 21 else 2) for j, b in enumerate(pts) if dist(a, b) > 13) for a in pts]
    return sorted(deg[:21], reverse=True), deg[-1]
