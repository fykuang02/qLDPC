"""Two-layer placements on 22 triangular sites and single-layer controls."""

import numpy as np
from numba import njit, prange
from graph import DUAL
from graph import scores, info, dist

from blocks import shape


@njit(parallel=DUAL)
def penalties(D):
    S = 1 << len(D)
    far = np.zeros(S, np.int32)
    mid = far.copy()
    wide = far.copy()
    for idx in prange(S):
        u = np.int64(idx)
        for i in range(len(D)):
            if u >> i & 1:
                for j in range(i):
                    if u >> j & 1:
                        d = D[i, j]
                        if d > 16:
                            far[u] += 1
                        if d > 13:
                            mid[u] += 1
                        if d > 12:
                            wide[u] += 1
    return far, mid, wide


def prepare(h):
    pts = shape(h)
    D = np.array([[dist(a, b) for b in pts] for a in pts], np.int32)
    base, far, mid, wide = (scores(info(pts)), *penalties(D))
    if h == 9007:
        return (base, mid, wide, far)
    return base, far, mid, wide


def rows(obj):
    rows = [[i for i, v in enumerate(obj[k]) if v >> j & 1] for k in ("x", "z") for j in range(6)]
    return np.asarray([r + [r[-1]] * (18 - len(r)) for r in rows], np.int32)


@njit
def loss_of(order, R, cost):
    v = 0
    for a in range(12):
        u = 0
        for t in range(18):
            u |= 1 << order[R[a, t]]
        v += cost[u]
    return v


@njit
def optimize(R, cost, start, seed, steps, temp):
    np.random.seed(seed)
    order = start.copy()
    best = order.copy()
    value = loss_of(order, R, cost)
    v = value
    for it in range(steps):
        a = np.random.randint(44)
        b = np.random.randint(44)
        if order[a] == order[b]:
            continue
        order[a], order[b] = order[b], order[a]
        nxt = loss_of(order, R, cost)
        if nxt <= value or np.random.rand() < np.exp(
            (value - nxt) / (0.18 + temp * (1 - it / steps) ** 3)
        ):
            value = nxt
            if value < v:
                best = order.copy()
                v = value
        else:
            order[a], order[b] = order[b], order[a]
    for k in range(20):
        new = best.copy()
        for i in range(44):
            for j in range(i):
                if best[i] == best[j]:
                    continue
                best[i], best[j] = best[j], best[i]
                t = loss_of(best, R, cost)
                if t < v:
                    new = best.copy()
                    v = t
                best[i], best[j] = best[j], best[i]
        if (new == best).all():
            break
        best = new
    return best


def trial(obj, h, seed, steps, penalty, table):
    R = rows(obj)
    base, far, mid, wide = table
    rng = np.random.default_rng(seed)
    order = rng.permutation(44).astype(np.int32)[:44] // 2
    cost = base + 250 * far + penalty * mid + int(penalty > 0) * wide
    if steps:
        order = optimize(R, cost, order, seed, steps, 33 + penalty * 2)
    counts = [int(loss_of(order, R, v)) for v in table]
    pts = shape(h)
    return dict(
        obj,
        shape=h,
        steps=steps,
        seed=seed,
        penalty=penalty,
        losses=counts,
        indices=[list(pts[i]) for i in order],
        layers=2,
    )


@njit
def single_move(G, D, order, seed, steps):
    np.random.seed(seed)
    start = 0
    for i in range(44):
        for j in range(i):
            start += G[i, j] * D[order[i], order[j]]
    best = start
    now = start
    for t in range(steps):
        i = np.random.randint(44)
        j = np.random.randint(44)
        if i == j:
            continue
        delta = 0
        for k in range(44):
            if k == i or k == j:
                continue
            delta += (G[i, k] - G[j, k]) * (D[order[j], order[k]] - D[order[i], order[k]])
        if delta <= 0 or np.random.rand() < np.exp(-delta / (0.08 + 3 * (1 - t / steps) ** 2)):
            order[i], order[j] = order[j], order[i]
            now += delta
            best = min(best, now)
    return start, best


def single(obj, seed, steps):
    pts = [(i, j) for i in range(-3, 4) for j in range(-3, 4) if abs(i + j) <= 3] + [
        (4, -2),
        (-4, 2),
        (2, 2),
        (-2, -2),
        (4, -1),
        (-4, 1),
        (1, 3),
    ]
    D = np.array([[int(dist(a, b) > 16) for b in pts] for a in pts], np.int32)
    G = np.zeros((44, 44), np.int32)
    for row in rows(obj):
        for i in row:
            for j in row:
                G[i, j] = 1
    return single_move(G, D, np.random.default_rng(seed).permutation(44), seed, steps)
