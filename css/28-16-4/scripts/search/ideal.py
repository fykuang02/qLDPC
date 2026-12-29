import numpy as np
from numba import njit
from placement import transform


def options(x, z):
    opts = [[32 + (i << 2) for i in range(1, 8)]] + [
        [4 * i + j for i in range(16)] for j in (1, 2, 3)
    ]
    labels = sum(opts, []) * 2
    rows = np.array(
        [[(u & v).bit_count() % 2 for v in sub] for sub in (x, z) for u in labels[:55]], np.int32
    )
    idx = [[i for i, t in enumerate(row) if t] for row in rows]
    return np.array(labels, np.int32), np.array([r + [-1] * (14 - len(r)) for r in idx], np.int32)


@njit
def scoring(o, D, rows):
    total = 0
    picks = np.empty(12, np.int32)
    cost = np.empty(55, np.int32)
    adj = np.empty(14, np.int32)
    for off in (0, 55):
        for j in range(55):
            row = rows[off + j]
            n = 12 if j < 7 else 14
            e = 0
            far = 0
            adj[:] = 0
            for a in range(n):
                for b in range(a):
                    d = D[o[row[a]], o[row[b]]]
                    if d > 9:
                        far += 1
                    if d <= 1:
                        adj[a] |= 1 << b
                        adj[b] |= 1 << a
                        e += 1
            c = 0
            seen = 0
            for a in range(n):
                if (seen >> a) & 1:
                    continue
                c += 1
                todo = 1 << a
                while todo:
                    seen |= todo
                    new = 0
                    for b in range(n):
                        if todo >> b & 1:
                            new |= adj[b]
                    todo = new & (~seen)
            cost[j] = far * 68 + 30 * (c - 1) + 50 - e
        pos = 0 if off == 0 else 6
        # Four distinct affine quotient masks are independent iff their XOR is nonzero.
        s = 0
        for h in range(4):
            best = 10**6
            sel = -1
            for j in range(7):
                if h == 3 and j + 1 == s:
                    continue
                if cost[j] < best:
                    sel = j
                    best = cost[j]
            total += best
            cost[sel] = 10**6
            s ^= sel + 1
            picks[pos + h] = off + sel
        for h in range(2):
            j = 7 + np.argmin(cost[7:])
            total += cost[j]
            picks[pos + 4 + h] = off + j
            idx = 7 + 16 * ((j - 7) // 16)
            cost[idx : idx + 16] = 10**6
    return total, picks


@njit
def vary(rows, D, init, seed, steps):
    np.random.seed(seed)
    o = init.copy()
    best = o.copy()
    v, sel = scoring(o, D, rows)
    opt = v
    for t in range(steps):
        i = np.random.randint(28)
        j = np.random.randint(len(o))
        if D[o[i], o[j]] == 0:
            continue
        if D[o[i], o[j]] > 4 and np.random.rand() < 0.60:
            continue
        o[i], o[j] = o[j], o[i]
        new, pick = scoring(o, D, rows)
        if new <= v or np.random.rand() < np.exp((v - new) / (1.0 + 85 * (1 - t / steps) ** 2)):
            v = new
            if v < opt:
                opt = v
                sel = pick
                best = o.copy()
        else:
            o[i], o[j] = o[j], o[i]
    return opt, best, sel


def target(a, b, seed, steps=11000):
    x = [v + 32 for v in a]
    z = [v + 32 for v in b]
    grid = np.array(
        [
            (i, j)
            for i in range(-2, 3)
            for j in range(-2, 3)
            if i * i + i * j + j * j <= 4
            for _ in range(2)
        ],
        np.int32,
    )
    delta = grid[:, None, :] - grid[None, :, :]
    D = ((delta * delta).sum(axis=2) + delta[:, :, 0] * delta[:, :, 1]).astype(np.int32)
    rng = np.random.default_rng(seed)
    o = np.argsort((grid * grid).sum(axis=1) + grid[:, 0] * grid[:, 1] + rng.random(len(grid)))
    rng.shuffle(o[:28])
    masks, rows = options(x, z)
    cost, ix, sel = vary(rows, D, o, seed, steps)
    return dict(
        x=transform(x, masks[sel[:6]]),
        z=transform(z, masks[sel[6:]]),
        indices=grid[ix[:28]].tolist(),
        basis=masks[sel].tolist(),
        seed=seed,
        cost=cost,
        layers=2,
    )
