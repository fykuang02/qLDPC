"""Select a lowest-cost basis independently for each type of check."""

import numpy as np
from numba import njit
from place import grid, D, start


def options(x, z):
    masks = []
    supports = []
    for side in (x, z):
        a = [(u, [i for i, v in enumerate(side) if (u & v).bit_count() & 1]) for u in range(1, 64)]
        a = [(u, row) for u, row in a if len(row) == 8]
        assert len(a) == 15
        masks.extend(u for u, row in a)
        supports.extend(row for u, row in a)
    return np.array(masks, np.int64), np.array(supports, np.int32)


@njit
def choose(order, rows, D, limit, masks, penalty):
    # Pack the cost and check index, then select a minimum-cost binary basis.
    key = np.empty(15, np.int64)
    basis = np.zeros(6, np.int64)
    pick = np.empty(12, np.int64)
    adj = np.zeros(8, np.int64)
    total = 0
    for side in range(2):
        key[:] = 10**8
        basis[:] = 0
        for ix in range(15 * side, 15 * side + 15):
            far = 0
            extra = 0
            edges = 0
            leaf = 0
            adj[:] = 0
            row = rows[ix]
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
                    leaf += 1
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
            cost = penalty * far + extra * 40 + leaf + 18 - edges
            j = ix - 15 * side
            val = cost * 32 + ix
            while j > 0 and key[j - 1] > val:
                key[j] = key[j - 1]
                j -= 1
            key[j] = val
        count = 0
        for enc in key:
            ix = enc & 31
            u = masks[ix]
            for j in range(6):
                if u >> j & 1:
                    if basis[j]:
                        u ^= basis[j]
                    else:
                        basis[j] = u
                        total += enc >> 5
                        pick[6 * side + count] = ix
                        count += 1
                        break
            if count == 6:
                break
        assert count == 6
    return total, pick


@njit
def vary(rows, D, limit, init, seed, steps, penalty, masks):
    np.random.seed(seed)
    o = init.copy()
    best = o.copy()
    v, sel = choose(o, rows, D, limit, masks, penalty)
    opt = v
    for t in range(steps):
        i = np.random.randint(20)
        j = np.random.randint(37)
        if i == j:
            continue
        if D[o[i], o[j]] > 4 and np.random.rand() < 0.66:
            continue
        o[i], o[j] = o[j], o[i]
        new, pick = choose(o, rows, D, limit, masks, penalty)
        if new <= v or np.random.rand() < np.exp((v - new) / (1.0 + 48 * (1 - t / steps) ** 2)):
            v = new
            if v < opt:
                opt = v
                sel = pick
                best = o.copy()
        else:
            o[i], o[j] = o[j], o[i]
    return opt, best, sel


def transform(x, basis):
    return [sum(((int(a) & v).bit_count() % 2) << j for j, a in enumerate(basis)) for v in x]


def adapt(x, z, seed, limit=12, steps=25000):
    masks, rows = options(x, z)
    o = start(seed, x, z)
    opt, ix, sel = vary(rows, D, limit, o, seed, steps, 90, masks)
    return dict(
        x=transform(x, masks[sel[:6]]),
        z=transform(z, masks[sel[6:]]),
        indices=grid[ix[:20]].tolist(),
        basis=masks[sel].tolist(),
        seed=seed,
        cost=opt,
    )
