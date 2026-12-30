"""Order the 22 closest sites to the midpoint of a unit lattice edge, then append a singleton."""

from functools import lru_cache


def dist(a, b):
    x, y = a[0] - b[0], a[1] - b[1]
    return x * x + x * y + y * y


@lru_cache(None)
def shape(h):
    assert h in (9000, 9007)
    pts = sorted(
        sorted(
            ((i, j) for i in range(-4, 5) for j in range(-4, 5)),
            key=lambda p: dist((2 * p[0], 2 * p[1]), (1, 0)),
        )[:22]
    )
    i = h % 100
    return pts[:i] + pts[i + 1 :] + [pts[i], (3, 0)]
