"""Regenerate the two starting layouts. Reads but never replaces the archived data.

Run with BLAS threads set to one. Floating-point optimization may vary by platform.
"""

import json
from itertools import combinations
from pathlib import Path

import numpy as np
from numba import njit
from scipy.optimize import minimize

DATA = Path(__file__).resolve().parents[1] / "data"


@njit
def energy(p, rows, cut, g):
    g[:] = 0.0
    loss = 0.0
    for i in range(15):
        for j in range(i):
            x = p[2 * i] - p[2 * j]
            y = p[2 * i + 1] - p[2 * j + 1]
            d = x * x + y * y + 1.0e-22
            if d < 1.0:
                d = d**0.5
                e = d - 1.0
            elif rows[i, j] and d > cut * cut:
                d = d**0.5
                e = d - cut
            else:
                continue
            loss += e * e
            x *= e / d
            y *= e / d
            g[2 * i] += x
            g[2 * i + 1] += y
            g[2 * j] -= x
            g[2 * j + 1] -= y
    return loss * 0.5


@njit
def dot(a, b):
    s = 0.0
    for i in range(30):
        s += a[i] * b[i]
    return s


@njit
def relax(p, rows, cut, budget):
    x = p.ravel().copy()
    g = np.empty(30)
    h = np.empty(30)
    d = np.empty(30)
    tmp = np.empty(30)
    dx = np.empty((7, 30))
    dg = np.empty((7, 30))
    rho = np.empty(7)
    store = np.empty(7)
    f = energy(x, rows, cut, g)
    t = 0
    scale = 0.25
    for _ in range(budget):
        d[:] = g
        for j in range(t - 1, max(t - 7, 0) - 1, -1):
            k = j % 7
            a = dot(d, dx[k]) * rho[k]
            store[k] = a
            for i in range(30):
                d[i] -= a * dg[k, i]
        d *= scale
        for j in range(max(t - 7, 0), t):
            k = j % 7
            a = store[k] - dot(d, dg[k]) * rho[k]
            for i in range(30):
                d[i] += a * dx[k, i]
        descent = dot(d, g)
        if descent < 1e-13:
            break
        step = 1.0
        for j in range(14):
            for i in range(30):
                tmp[i] = x[i] - step * d[i]
            f1 = energy(tmp, rows, cut, h)
            if f1 < f - 1.0e-4 * step * descent:
                break
            step *= 0.5
        if f1 > f:
            break
        k = t % 7
        for i in range(30):
            dx[k, i] = tmp[i] - x[i]
            dg[k, i] = h[i] - g[i]
        prod = dot(dx[k], dg[k])
        if prod > 1.0e-15:
            rho[k] = 1.0 / prod
            scale = prod / dot(dg[k], dg[k])
            t += 1
        else:
            scale = 0.25
            t = 0
        x, tmp = tmp, x
        g, h = h, g
        f = f1
    return f * 2, x.reshape((15, 2))


def labels_to_checks(x, z):
    return {
        side: [[i for i, col in enumerate(cols) if col >> j & 1] for j in range(max(cols).bit_length())]
        for side, cols in [("X", x), ("Z", z)]
    }


class Geometry:
    def __init__(self, n, checks):
        self.n = n
        self.checks = checks
        self.i, self.j = np.triu_indices(n, 1)
        s = np.zeros((n, n), bool)
        for rows in checks.values():
            for row in rows:
                s[np.ix_(row, row)] = True
        self.shared = s
        self.f = s[self.i, self.j]

    def measure(self, p):
        d = np.linalg.norm(p[self.i] - p[self.j], axis=1)
        return d.min(), d[self.f].max()

    def polish(self, p):
        a, b = self.i, self.j
        m = len(a)

        def gap(v):
            pts = v[:-1].reshape(self.n, 2)
            vec = pts[a] - pts[b]
            ds = np.einsum("ij,ij->i", vec, vec)
            return np.r_[ds - 1.0, v[-1] - ds[self.f]]

        def jac(v):
            pts = v[:-1].reshape(self.n, 2)
            dr = 2 * (pts[a] - pts[b])
            J = np.zeros((m, 2 * self.n + 1))
            r = np.arange(m)
            for h in range(2):
                J[r, 2 * a + h] = dr[:, h]
                J[r, 2 * b + h] = -dr[:, h]
            F = -J[self.f]
            F[:, -1] = 1
            return np.vstack((J, F))

        obj = np.eye(2 * self.n + 1)[-1]
        start = np.r_[p.ravel(), self.measure(p)[1] ** 2]
        out = minimize(
            lambda v: v[-1],
            start,
            jac=lambda v: obj,
            method="SLSQP",
            constraints=[dict(type="ineq", fun=gap, jac=jac)],
            options={"ftol": 5e-12, "maxiter": 160},
        )
        return out.x[:-1].reshape(self.n, 2)


X = list(range(1, 31))
ALL = np.array([[a, b] for a, b in combinations(X, 2) if a ^ b == 31], int)


def zlabels(pair):
    z = X[:]
    i, j = map(int, pair)
    z[i - 1], z[j - 1] = j, i
    return z


def layout(alloc):
    return [int(np.where(alloc == i)[0][0] // 2) for i in X]


def graph(b):
    y = np.zeros(30, int)
    y[:] = b
    bits = y[::2] | y[1::2]
    return (bits[:, None] & bits[None, :]) != 0


def refine(p, b):
    """Polish only distinct sites, scale to leave a spacing margin and index by X label."""
    z = zlabels(b[:2])
    site = layout(b)
    supports = labels_to_checks(X, z)
    c = [[sorted(set(site[i] for i in s)) for s in rows] for rows in supports.values()]
    g = Geometry(15, dict(X=c[0], Z=c[1]))
    p = g.polish(p)
    p -= p.mean(axis=0)
    p = np.round(p * (1.00000200001 / g.measure(p)[0]), 12)
    r = g.measure(p)[1]
    return r, site, z, p[site]


def run(seed, steps, target):
    rng = np.random.default_rng(seed)
    p0 = np.array([(i + j * 0.5, j * 0.75**0.5) for i in range(-2, 3) for j in range(-2, 3) if abs(i + j) <= 2])
    p0 = p0[np.argsort(np.linalg.norm(p0, axis=1))]
    leaders = []
    best = 9.0
    result = None
    for it in range(steps):
        if it % 150 == 0:
            if leaders and rng.random() < 0.65:
                e, p, b = leaders[rng.integers(len(leaders))]
            else:
                p = np.vstack((p0[:7], p0[rng.choice(np.arange(7, 19), 8, replace=False)]))
                pair = ALL[rng.integers(len(ALL))]
                others = sorted((i for i in X if i not in pair), key=lambda v: rng.uniform(-0.6, 0.6) - v.bit_count())
                b = np.r_[pair, others]
                e, p = relax(p, graph(b), target, 80)
            strength = rng.uniform(0.003, 0.09)
        q = p.copy()
        a = b.copy()
        for _ in range(min(4, rng.geometric(0.66))):
            act = rng.random()
            if act < 0.52:
                i, j = rng.integers(2, 30, size=2)
                a[i], a[j] = a[j], a[i]
            elif act < 0.69:
                i, j = rng.integers(0, 15, size=2)
                q[[i, j]] = q[[j, i]]
            elif act < 0.88:
                q += rng.normal(size=q.shape) * rng.uniform(0.05, 0.41)
            else:
                proposal = ALL[rng.integers(len(ALL))]
                for k, val in enumerate(proposal):
                    j = np.argmax(a == val)
                    a[k], a[j] = a[j], a[k]
        loss, w = relax(q, graph(a), target, 48)
        temp = 0.00005 + strength * (1 - it % 150 / 150) ** 2
        if loss < e or rng.random() < np.exp((e - loss) / temp):
            e, p, b = loss, w, a

        if len(leaders) >= 45 and leaders[-1][0] < loss:
            continue
        if any(abs(v - loss) < 0.000005 for v, _, _ in leaders):
            continue
        leaders.append((loss, w, a))
        leaders.sort(key=lambda z: z[0])
        del leaders[45:]
        if loss > leaders[0][0] * 1.5 and best < 3.28:
            continue
        g = Geometry(15, dict(X=[[i, j] for i, j in combinations(range(15), 2) if graph(a)[i, j]]))
        wp = g.polish(w)
        s, r = g.measure(wp)
        if r / s * 1.000002 < best - 1e-7:
            best, site, z, xy = refine(wp, a)
            result = (it, site, z, xy)
    return result


def check(name):
    d = json.loads((DATA / (name + ".json")).read_bytes())
    src = d["source"]
    index, site, z, xy = run(src["seed"], src["iteration"] + 1, src["target"])
    assert index == src["iteration"]
    assert site == d["sites"] and z == d["z"]
    error = float(np.max(np.abs(xy - np.array(d["coordinates"]))))
    print(f"{name} at proposal {index}, maximum absolute coordinate difference {error:.3g}")
    assert error < 1e-7


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Please keep assertions enabled.")
    check("initial")
    check("connected-start")
