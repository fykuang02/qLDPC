"""Vary the common translation of all sites around the first stable basis."""

from layout import shape
from graph import dist
import numpy as np
from numba import njit


@njit
def tune(P, edges):
    for inc in range(10, 94):
        for index in range(753006 - 65, 753006 + 66):
            t = np.pi * index / (2 * 5760000)
            m = (1 + inc * 1.0e-7) * 1.0e10
            a, b = round(m * np.cos(t)), round(m * np.sin(t))
            c, d = round(m * np.cos(t + np.pi / 3)), round(m * np.sin(t + np.pi / 3))
            U = P[:, 0] * a + P[:, 1] * c
            V = P[:, 0] * b + P[:, 1] * d
            for w in range(1200):
                # Coprime multipliers cover offsets of up to 20 microunits.
                ex = (w * 1731 + 200001) % 400003 - 200001
                ey = (w * 42779 + 200001) % 400003 - 200001
                good = True
                for power in range(3, 7):
                    div = 10 ** (10 - power)
                    for i, j in edges:
                        X = round((U[i] + ex) / div) - round((U[j] + ex) / div)
                        Y = round((V[i] + ey) / div) - round((V[j] + ey) / div)
                        if X * X + Y * Y < 10 ** (2 * power):
                            good = False
                            break
                    if not good:
                        break
                if good:
                    return index, inc, ex, ey
    return -1, -1, -1, -1


def run():
    pts = shape(9007)
    edges = np.asarray(
        [(i, j) for i, a in enumerate(pts) for j, b in enumerate(pts) if i > j and dist(a, b) == 1]
    )
    return tune(np.asarray(pts), edges)
