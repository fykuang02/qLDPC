"""Optimize qubit coordinates alone via smooth constrained minimax."""

import os

for thread in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[thread] = "1"
import json
from argparse import ArgumentParser
from pathlib import Path
from time import monotonic

import numpy as np
from scipy.optimize import minimize

ROOT = Path(__file__).resolve().parent.parent
HERE = ROOT / "runs"
HERE.mkdir(exist_ok=True)
parser = ArgumentParser(description=__doc__)
parser.add_argument("layout", choices=["compact", "alternate"])
args = parser.parse_args()
compact = args.layout == "compact"
baseline = json.loads((ROOT / "data/original.json").read_text(encoding="utf8"))
doc = baseline if compact else json.loads((ROOT / "data/alternate.json").read_text(encoding="utf8"))
initial = np.array(baseline["locality"]["coordinates"], dtype=float)
shared = np.zeros((25, 25), bool)
for rows in doc["checks"].values():
    for row in rows:
        shared[np.ix_(row, row)] = True
ii, jj = np.triu_indices(25, 1)
filtered = shared[ii, jj]


def measure(p):
    d = np.linalg.norm(p[ii] - p[jj], axis=-1)
    return d.min(), d[filtered].max()


def polish(p):
    a, b = ii, jj
    n = len(a)

    def margins(v):
        pts = v[:-1].reshape(25, 2)
        dr = pts[a] - pts[b]
        ds = np.einsum("ij,ij->i", dr, dr)
        return np.r_[ds - 1, v[-1] - ds[filtered]]

    def jacobian(v):
        pts = v[:-1].reshape(25, 2)
        dr = 2 * (pts[a] - pts[b])
        J = np.zeros((n, 51))
        r = np.arange(n)
        for h in range(2):
            J[r, 2 * a + h] = dr[:, h]
            J[r, 2 * b + h] = -dr[:, h]
        F = -J[filtered]
        F[:, -1] = 1
        return np.vstack((J, F))

    obj = np.eye(51)[-1]
    start = np.r_[p.ravel(), measure(p)[1] ** 2]
    out = minimize(
        lambda v: v[-1],
        start,
        jac=lambda v: obj,
        method="SLSQP",
        constraints=[{"type": "ineq", "fun": margins, "jac": jacobian}],
        options={"ftol": 5e-12, "maxiter": 160},
    )
    return out.x[:-1].reshape(25, 2)


def save(p, filename):
    pts = np.round(p * (1 + 3e-9) / measure(p)[0], 9)
    s, r = measure(pts)
    print(filename, "min", s, "max", r, flush=True)
    np.savetxt(HERE / filename, pts, fmt="%.9f", delimiter=",")
    return r


def penalty(x, target):
    p = x.reshape(25, 2)
    vec = p[ii] - p[jj]
    r = np.sqrt(np.einsum("ij,ij->i", vec, vec) + 1.0e-22)
    loss = np.minimum(r - 1.0, 0.0) + np.maximum(r - target, 0.0) * filtered
    dr = (2 * loss / r)[:, None] * vec
    g = np.column_stack(
        tuple(np.bincount(ii, v, minlength=25) - np.bincount(jj, v, minlength=25) for v in dr.T)
    )
    return loss @ loss, g.ravel()


def smooth(p, target, steps=55):
    return minimize(
        penalty,
        p.ravel(),
        args=(target,),
        jac=True,
        method="L-BFGS-B",
        options={"ftol": 1.0e-11, "gtol": 1.0e-6, "maxiter": steps, "maxcor": 7},
    )


def search(seed=443, steps=6000, ths=3900):
    rng = np.random.default_rng(seed)
    start = monotonic()
    target = ths / 1000.0
    res = smooth(initial, target)
    best = 99.0
    history = []
    for it in range(steps):
        if it % 100 == 0 and history:
            if rng.random() < 0.8:
                res = history[int(rng.integers(len(history)))]
            else:
                res = smooth(initial + rng.normal(size=(25, 2)) * 0.6, target)
        p = res.x.reshape(25, 2).copy()
        turns = int(rng.geometric(0.55))
        for _ in range(turns):
            if rng.random() < 0.8:
                i = rng.integers(25)
                if rng.random() < 0.78:
                    neighbors = ((p - p[i]) ** 2).sum(axis=1).argsort()[1:7]
                    j = rng.choice(neighbors)
                else:
                    j = rng.integers(25)
                p[[i, j]] = p[[j, i]]
            else:
                p += rng.normal(size=(25, 2)) * rng.uniform(0.1, 0.46)
        cand = smooth(p, target)
        temperature = (0.0008 + 0.026 * (1 - it % 100 / 100) ** 2) * min(
            1, max(0.10, ((3.85 if compact else 4.05) - target) / 0.115)
        )
        if cand.fun < res.fun or rng.random() < np.exp((res.fun - cand.fun) / temperature):
            res = cand
        if not any(abs(cand.fun - q.fun) < 2.0e-6 for q in history):
            history.append(cand)
            history.sort(key=lambda v: v.fun)
            del history[16:]
            if cand.fun <= history[min(3, len(history) - 1)].fun:
                pt = polish(cand.x.reshape(25, 2))
                s, r = measure(pt)
                if r / s < best - 3.0e-8:
                    print(
                        "iteration",
                        it,
                        "energy",
                        cand.fun,
                        "elapsed",
                        monotonic() - start,
                        flush=True,
                    )
                    best = save(pt, f"walk_{seed}.csv")
        if it % 500 == 0:
            print(it, history[0].fun, res.fun, monotonic() - start, flush=True)
    print("done", seed, best, monotonic() - start, flush=True)


if compact:
    search(884, 5902, 3805)
    result = HERE / "walk_884.csv"
else:
    search(101, 3500, 3830)
    initial = np.loadtxt(HERE / "walk_101.csv", delimiter=",")
    search(442, 6500, 3782)
    result = HERE / "walk_442.csv"
saved = json.loads((ROOT / "data" / f"{args.layout}.json").read_text(encoding="utf8"))
same = np.array_equal(np.loadtxt(result, delimiter=","), saved["locality"]["coordinates"])
print("Matches all released coordinates:", same)
