"""Search rotation and translation for robustness to decimal rounding."""

from layout import dist, shape
from numba import njit
import numpy as np


@njit
def stable(P, E, a, b, c, d, ex, ey, lo, hi):
    for power in range(lo, hi + 1):
        div = 10 ** (10 - power)
        for i, j in E:
            x = round((P[i, 0] * a + P[i, 1] * c + ex) / div) - round(
                (P[j, 0] * a + P[j, 1] * c + ex) / div
            )
            y = round((P[i, 0] * b + P[i, 1] * d + ey) / div) - round(
                (P[j, 0] * b + P[j, 1] * d + ey) / div
            )
            if float(x) * x + float(y) * y < 10.0 ** (2 * power):
                return False
    return True


@njit
def scan(P, E, margins, T):
    out = np.full((len(margins), 5), -1, np.int64)
    for j, inc in enumerate(margins):
        m = (1 + inc * 1.0e-7) * 1.0e10
        for i in range(T // 3 + 1):
            t = i * np.pi / (2 * T)
            a, b = round(m * np.cos(t)), round(m * np.sin(t))
            c, d = round(m * np.cos(t + np.pi / 3)), round(m * np.sin(t + np.pi / 3))
            if not stable(P, E, a, b, c, d, 0, 0, 3, 3):
                continue
            for w in range(140):
                ex = (w * 697391 + 5000000) % 10000001 - 5000000
                ey = (w * 1151849 + 5000000) % 10000001 - 5000000
                if stable(P, E, a, b, c, d, ex, ey, 4, 7) and stable(
                    P, E, a, b, c, d, ex, ey, 3, 3
                ):
                    out[j, 0] = i
                    out[j, 1] = inc
                    out[j, 2] = T
                    out[j, 3] = ex
                    out[j, 4] = ey
                    break
            if out[j, 0] >= 0:
                break
    return out


def run(h):
    P = shape(h)
    edges = np.array(
        [(i, j) for i, a in enumerate(P) for j, b in enumerate(P) if i > j and dist(a, b) == 1]
    )
    return scan(
        np.asarray(P),
        edges,
        np.array([10, 20, 40, 50, 60, 70, 80, 90, 100, 120, 150, 180, 200, 250, 350]),
        5760000,
    )


@njit
def refine(P, E):
    for inc in range(1, 201):
        m = (1 + inc * 1.0e-7) * 1.0e10
        for i in range(1166800, 1167200):
            t = i * np.pi / (2 * 5760000)
            a, b = round(m * np.cos(t)), round(m * np.sin(t))
            c, d = round(m * np.cos(t + np.pi / 3)), round(m * np.sin(t + np.pi / 3))
            for w in range(1800):
                ex = (w * 39419 + 2000000) % 4000001 - 2000000
                ey = (w * 93371 + 2000000) % 4000001 - 2000000
                if stable(P, E, a, b, c, d, ex, ey, 3, 10):
                    return i, inc, 5760000, ex, ey
    return -1, -1, -1, -1, -1


def fine(h):
    P = shape(h)
    edges = np.array(
        [(i, j) for i, a in enumerate(P) for j, b in enumerate(P) if i > j and dist(a, b) == 1]
    )
    return refine(np.array(P), edges)
