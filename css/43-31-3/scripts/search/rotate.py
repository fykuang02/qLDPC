"""Search rotations of a high-precision basis for spacing after rounding."""

import numpy as np
from numba import njit


@njit
def angle_scan(P, E, deltas, T):
    best = np.full(4, 10.0, np.float64)
    out = np.full((4, 3), -1, np.int64)
    for j, inc in enumerate(deltas):
        m = 1 + inc * 1.0e-7
        for i in range(T):
            theta = i * np.pi / (6 * T)
            a, b = round(1.0e10 * m * np.cos(theta)), round(1.0e10 * m * np.sin(theta))
            c, d = (
                round(1.0e10 * m * np.cos(theta + np.pi / 3)),
                round(1.0e10 * m * np.sin(theta + np.pi / 3)),
            )
            coords = np.empty((len(P), 2), np.float64)
            for k in range(len(P)):
                x, y = P[k]
                coords[k, 0] = (a * x + c * y) * 1.0e-10
                coords[k, 1] = (b * x + d * y) * 1.0e-10
            unit = True
            for p in range(3, 7):
                scale = 10**p
                for l, r in E:
                    x = round(coords[l, 0] * scale) - round(coords[r, 0] * scale)
                    y = round(coords[l, 1] * scale) - round(coords[r, 1] * scale)
                    if x * x + y * y < scale * scale:
                        unit = False
                        break
                if not unit:
                    break
                if best[p - 3] > m:
                    best[p - 3] = m
                    out[p - 3, 0] = i
                    out[p - 3, 1] = inc
                    out[p - 3, 2] = T
            if p == 6 and unit:
                return out
    return out


def basis(params):
    i, inc, T = map(int, params)
    t = np.pi * i / (6 * T)
    m = (1 + inc * 1.0e-7) * 1.0e10
    return [
        [round(m * np.cos(t)), round(m * np.sin(t))],
        [round(m * np.cos(t + np.pi / 3)), round(m * np.sin(t + np.pi / 3))],
    ]
