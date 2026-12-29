"""Fit occupied sites rather than moving co-located qubits separately."""

from scipy.optimize import minimize
from itertools import combinations
import numpy as np


def supports(obj):
    return [[i for i, v in enumerate(obj[k]) if v >> b & 1] for k in "xz" for b in range(6)]


def fit(obj):
    pts = sorted(set(map(tuple, obj["indices"])))
    p = np.asarray(pts) @ np.array([[0.5, np.sqrt(3) / 2], [1.0, 0.0]])
    pos = [pts.index(tuple(t)) for t in obj["indices"]]
    rows = [sorted({pos[i] for i in r}) for r in supports(obj)]
    pairs = sorted({t for row in rows for t in combinations(row, 2)})
    n = len(p)
    allp = list(combinations(range(n), 2))
    a, b = np.array(allp + pairs).T
    eye = np.eye(n)
    sign = np.array([1.0] * len(allp) + [-1.0] * len(pairs))
    side = np.array([0.0] * len(allp) + [1.0] * len(pairs))

    def delta(x):
        return x[:-1].reshape(n, 2)[a] - x[:-1].reshape(n, 2)[b]

    def fun(x):
        return sign * ((delta(x) ** 2).sum(axis=1) - 1) + side * (x[-1] - 1)

    def jac(x):
        return np.c_[
            (
                2 * sign[:, None, None] * (eye[a] - eye[b])[:, :, None] * delta(x)[:, None, :]
            ).reshape(len(a), 2 * n),
            side,
        ]

    x0 = np.r_[p.ravel(), max(sum((p[i] - p[j]) ** 2) for i, j in pairs)]
    res = minimize(
        lambda x: x[-1],
        x0,
        jac=lambda x: np.eye(2 * n + 1)[2 * n],
        method="SLSQP",
        constraints={"type": "ineq", "fun": fun, "jac": jac},
        options={"ftol": 1e-10, "maxiter": 160},
    )
    pt = res.x[:-1].reshape(n, 2)
    step = min(np.linalg.norm(pt[i] - pt[j]) for i, j in allp)
    return np.round(pt[pos] / step * 1.000000016, 12).tolist()
