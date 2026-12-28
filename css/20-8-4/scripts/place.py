"""Single-threaded triangular lattice placement by annealed moves and swaps."""

import numpy as np
from numba import njit

grid = np.array([(i, j) for i in range(-3, 4) for j in range(-3, 4) if abs(i + j) <= 3], np.int32)
a = grid[:, None, :] - grid[None, :, :]
D = ((a * a).sum(axis=2) + a[:, :, 0] * a[:, :, 1]).astype(np.int32)


def matrices(x, z):
    return np.array(
        [[i for i, v in enumerate(side) if v >> j & 1] for side in (x, z) for j in range(6)],
        np.int32,
    )


@njit
def metric(order, rows, D, limit):
    far = 0
    extra = 0
    edges = 0
    bridges = 0
    adj = np.empty(8, np.int64)
    for row in rows:
        adj[:] = 0
        for i in range(8):
            for j in range(i):
                d = D[order[row[i]], order[row[j]]]
                if d > limit:
                    far += 1 + (d - limit) // 4
                if d == 1:
                    adj[i] |= 1 << j
                    adj[j] |= 1 << i
                    edges += 1
        seen = 0
        for i in range(8):
            if adj[i] & (adj[i] - 1) == 0:
                bridges += 1
            if (seen >> i) & 1:
                continue
            if i > 0:
                extra += 1
            todo = 1 << i
            while todo:
                seen |= todo
                new = 0
                for j in range(8):
                    if todo >> j & 1:
                        new |= adj[j]
                todo = new & (~seen)
    return far, extra, bridges, edges


@njit
def anneal(rows, D, limit, init, seed, steps, penalty):
    np.random.seed(seed)
    o = init.copy()
    best = o.copy()
    far, extra, b, e = metric(o, rows, D, limit)
    v = penalty * far + extra * 30 + b - e
    opt = 10000 * far + extra * 1000 + b - e
    for t in range(steps):
        i = np.random.randint(20)
        j = np.random.randint(37)
        if i == j:
            continue
        if D[o[i], o[j]] > 4 and np.random.rand() < 0.76:
            continue
        o[i], o[j] = o[j], o[i]
        f, h, b, e = metric(o, rows, D, limit)
        new = penalty * f + h * 30 + b - e
        if new <= v or np.random.rand() < np.exp((v - new) / (1.0 + 86 * (1 - t / steps) ** 2)):
            v = new
            score = 10000 * f + 1000 * h + b - e
            if score < opt:
                opt = score
                best = o.copy()
        else:
            o[i], o[j] = o[j], o[i]
    return best, metric(best, rows, D, limit)


def start(seed, x, z):
    rng = np.random.default_rng(seed)
    q = np.array([int(a).bit_count() + int(b).bit_count() for a, b in zip(x, z)])
    center = np.argsort((grid * grid).sum(axis=1) + grid[:, 0] * grid[:, 1] + rng.random(37))
    out = center.copy()
    out[np.argsort(-q + rng.random(20))] = center[:20]
    return out


def study(x, z, seed, limit=12, steps=30000):
    rows = matrices(x, z)
    o = start(seed, x, z)
    ix, h = anneal(rows, D, limit, o, seed, steps, 65)
    return h, grid[ix[:20]].tolist()
