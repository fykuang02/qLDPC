"""Fit a continuous layout to compare with connected lattice placements."""

import numpy as np
from scipy.optimize import minimize
from itertools import combinations


def matrices(x, z):
    return [[i for i, v in enumerate(side) if v >> j & 1] for side in (x, z) for j in range(6)]


def refine(obj):
    p = np.array(obj["indices"]) @ np.array([[1.0, 0], [0.5, 3**0.5 / 2]])
    rows = matrices(obj["x"], obj["z"])
    pair = sorted(set(t for row in rows for t in combinations(row, 2)))
    allp = list(combinations(range(24), 2))
    a, b = np.array(allp + pair).T
    eye = np.eye(24)
    sign = np.array([1.0] * len(allp) + [-1.0] * len(pair))
    side = np.array([0.0] * len(allp) + [1.0] * len(pair))

    def delta(x):
        return x[:-1].reshape(24, 2)[a] - x[:-1].reshape(24, 2)[b]

    def fun(x):
        return sign * ((delta(x) ** 2).sum(axis=1) - 1) + side * (x[-1] - 1)

    def jac(x):
        return np.c_[
            (
                2 * sign[:, None, None] * (eye[a] - eye[b])[:, :, None] * delta(x)[:, None, :]
            ).reshape(len(a), 48),
            side,
        ]

    x0 = np.r_[p.ravel(), max(sum((p[i] - p[j]) ** 2) for i, j in pair)]
    res = minimize(
        lambda x: x[-1],
        x0,
        jac=lambda x: np.eye(49)[48],
        method="SLSQP",
        constraints={"type": "ineq", "fun": fun, "jac": jac},
        options={"ftol": 1e-10, "maxiter": 160},
    )
    pt = res.x[:-1].reshape(24, 2)
    step = min(np.linalg.norm(pt[i] - pt[j]) for i, j in allp)
    r = max(np.linalg.norm(pt[i] - pt[j]) for i, j in pair)
    return r / step, np.round(pt / step * 1.000000016, 12).tolist()
