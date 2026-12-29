"""Replay the three single-threaded lattice searches and connected basis selection."""

from itertools import combinations

import numpy as np
from numba import njit


GRID = np.array(
    [(i, j) for i in range(-3, 4) for j in range(-3, 4) if abs(i + j) <= 3],
    np.int32,
)
delta = GRID[:, None, :] - GRID[None, :, :]
DIST = ((delta * delta).sum(axis=2) + delta[:, :, 0] * delta[:, :, 1]).astype(np.int32)

SOFT, RELAX, TIGHT = range(3)
# Mode, squared diameter target, steps, distance penalty, component penalty, heat.
PROFILES = {
    "soft": (SOFT, 16, 27000, 7, 32, 55),
    "relax": (RELAX, 16, 19000, 70, 40, 72),
    "tight": (TIGHT, 13, 20500, 16, 5, 86),
}


def start(seed, x, z):
    """Place high-degree columns near the center. Slots 24 to 36 are vacant."""
    rng = np.random.default_rng(seed)
    degree = np.array([int(a).bit_count() + int(b).bit_count() for a, b in zip(x, z)])
    radii = (GRID * GRID).sum(axis=1) + GRID[:, 0] * GRID[:, 1]
    center = np.argsort(radii + rng.random(37))
    order = center.copy()
    order[np.argsort(-degree + rng.random(24))] = center[:24]
    return order


def options(side):
    """Enumerate the twelve weight-ten checks in increasing mask order."""
    for mask in range(1, 64):
        row = [i for i, col in enumerate(side) if (mask & int(col)).bit_count() & 1]
        if len(row) <= 10:
            assert len(row) == 10
            yield mask, row


def transform(side, basis):
    return [
        sum(((int(mask) & int(col)).bit_count() & 1) << j for j, mask in enumerate(basis))
        for col in side
    ]


@njit
def choose(order, rows, masks, profile):
    """Minimize the annealing cost over independent bases on each side."""
    mode, limit, _, penalty, component_penalty, _ = profile
    keys = np.empty(12, np.int64)
    basis = np.zeros(6, np.int64)
    pick = np.empty(12, np.int64)
    adj = np.zeros(10, np.int64)
    total = 0
    for side in range(2):
        basis[:] = 0
        for ix in range(12 * side, 12 * side + 12):
            far = extra = edges = leaf = 0
            adj[:] = 0
            row = rows[ix]
            for i in range(10):
                for j in range(i):
                    d = DIST[order[row[i]], order[row[j]]]
                    if d > limit:
                        if mode == SOFT:
                            far += 10 + 2 * (d - limit)
                        elif mode == RELAX:
                            far += 1 + (d - limit) // 4
                        else:
                            far += d - limit
                    elif mode == SOFT and d == 16:
                        far += 1
                    if d == 1:
                        adj[i] |= 1 << j
                        adj[j] |= 1 << i
                        edges += 1
            seen = 0
            for i in range(10):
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
                    for j in range(10):
                        if todo >> j & 1:
                            new |= adj[j]
                    todo = new & (~seen)
            cost = penalty * far + component_penalty * extra + leaf + 24 - edges
            # Insertion sort with the original candidate index as tie breaker.
            j = ix - 12 * side
            val = cost * 64 + ix
            while j > 0 and keys[j - 1] > val:
                keys[j] = keys[j - 1]
                j -= 1
            keys[j] = val
        count = 0
        for enc in keys:
            ix = enc & 63
            u = masks[ix]
            for j in range(6):
                if u >> j & 1:
                    if basis[j]:
                        u ^= basis[j]
                    else:
                        basis[j] = u
                        total += enc >> 6
                        pick[6 * side + count] = ix
                        count += 1
                        break
            if count == 6:
                break
        assert count == 6
    return total, pick


@njit
def anneal(rows, masks, order, seed, profile):
    np.random.seed(seed)
    steps, heat = profile[2], profile[5]
    best = order.copy()
    value, selected = choose(order, rows, masks, profile)
    optimum = value
    for t in range(steps):
        i = np.random.randint(24)
        j = np.random.randint(37)
        if i == j:
            continue
        if DIST[order[i], order[j]] > 4 and np.random.rand() < 0.66:
            continue
        order[i], order[j] = order[j], order[i]
        new, pick = choose(order, rows, masks, profile)
        temperature = 1.0 + heat * (1 - t / steps) ** 2
        if new <= value or np.random.rand() < np.exp((value - new) / temperature):
            value = new
            if value < optimum:
                optimum = value
                selected = pick
                best = order.copy()
        else:
            order[i], order[j] = order[j], order[i]
    return best, selected


def place(x, z, seed, kind):
    """Run one soft, relax or tight search and return its basis and integer sites."""
    profile = PROFILES[kind]
    rows = []
    masks = []
    for side in (x, z):
        candidates = list(options(side))
        assert len(candidates) == 12
        for mask, row in candidates:
            masks.append(mask)
            rows.append(row)
    masks = np.asarray(masks, np.int64)
    order, sel = anneal(np.asarray(rows, np.int32), masks, start(seed, x, z), seed, profile)
    return dict(
        x=transform(x, masks[sel[:6]]),
        z=transform(z, masks[sel[6:]]),
        indices=GRID[order[:24]].tolist(),
        seed=seed,
    )


def graph(points, row):
    """Return the squared diameter, bridge count and edge count for an eligible row."""
    edges = []
    diameter = 0
    for i, j in combinations(row, 2):
        a = points[i][0] - points[j][0]
        b = points[i][1] - points[j][1]
        d = a * a + a * b + b * b
        if d > 16:
            return None
        diameter = max(diameter, d)
        if d == 1:
            edges.append((i, j))

    def connected(skip):
        seen = {row[0]}
        while True:
            size = len(seen)
            for edge in edges:
                if edge != skip and (edge[0] in seen or edge[1] in seen):
                    seen.update(edge)
            if len(seen) == size:
                return size == len(row)

    if not connected(None):
        return None
    return diameter, sum(not connected(edge) for edge in edges), len(edges)


def reselect(obj):
    """Require connected checks of squared diameter at most 16 in all profiles."""
    result = dict(indices=obj["indices"], seed=obj["seed"])
    info = []
    for side in ("x", "z"):
        candidates = []
        for mask, row in options(obj[side]):
            stats = graph(obj["indices"], row)
            if stats is not None:
                diameter, bridges, edges = stats
                candidates.append((len(row), bridges, bridges > 0, -edges, diameter, mask))
        span = {0}
        basis = []
        for item in sorted(candidates):
            mask = item[-1]
            if mask not in span:
                info.append(item)
                basis.append(mask)
                span |= {k ^ mask for k in span}
        if len(basis) != 6:
            return None
        result[side] = transform(obj[side], basis)
    key = tuple(sum(row[i] for row in info) for i in range(4)) + (max(row[4] for row in info),)
    return key, result
