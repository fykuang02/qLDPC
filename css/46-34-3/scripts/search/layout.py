"""Two-layer placements on 23 triangular sites."""

import numpy as np
from numba import njit, prange
from graph import DUAL
from graph import scores, info, dist

from shapes import shape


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
    if h != 9000:
        return (base, mid, wide, far)
    return base, far, mid, wide


def rows(obj):
    rows = [[i for i, v in enumerate(obj[k]) if v >> j & 1] for k in ("x", "z") for j in range(6)]
    return np.asarray([r + [r[-1]] * (20 - len(r)) for r in rows], np.int32)


@njit
def loss_of(order, R, cost):
    v = 0
    for a in range(12):
        u = 0
        for t in range(20):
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
        a = np.random.randint(46)
        b = np.random.randint(46)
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
        for i in range(46):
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
    order = rng.permutation(46).astype(np.int32)[:46] // 2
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
