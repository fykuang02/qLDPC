"""Single-threaded annealing on a triangular lattice and exact basis selection."""

from itertools import combinations

import numpy as np
from numba import njit


GRID = np.array(
    [(i, j) for i in range(-3, 4) for j in range(-3, 4) if abs(i + j) <= 3],
    np.int32,
)
delta = GRID[:, None, :] - GRID[None, :, :]
DIST = ((delta * delta).sum(axis=2) + delta[:, :, 0] * delta[:, :, 1]).astype(np.int32)
LIMIT = 13  # Squared diameter on the ideal lattice


def start(seed, x, z):
    """Put high-degree columns near the origin. Slots 22 to 36 are vacancies."""
    rng = np.random.default_rng(seed)
    degree = np.array([a.bit_count() + b.bit_count() for a, b in zip(x, z)])
    radii = (GRID * GRID).sum(axis=1) + GRID[:, 0] * GRID[:, 1]
    center = np.argsort(radii + rng.random(37))
    order = center.copy()
    order[np.argsort(-degree + rng.random(22))] = center[:22]
    return order


def options(side):
    """Each of the two row spaces has 3 words of weight 8 and 28 of weight 10."""
    for mask in range(1, 64):
        row = [i for i, value in enumerate(side) if (mask & value).bit_count() & 1]
        if len(row) <= 10:
            yield mask, row


def transform(side, basis):
    return [
        sum(((int(mask) & v).bit_count() & 1) << j for j, mask in enumerate(basis)) for v in side
    ]


@njit
def choose(order, rows, masks, bias):
    """Greedy minimum-cost independent rows, breaking ties by mask order."""
    keys = np.empty(31, np.int64)
    basis = np.zeros(6, np.int64)
    pick = np.empty(12, np.int64)
    adj = np.zeros(10, np.int64)
    total = 0
    for side in range(2):
        basis[:] = 0
        for ix in range(31 * side, 31 * side + 31):
            far = extra = edges = leaf = 0
            adj[:] = 0
            row = rows[ix]
            n = 8 if row[8] < 0 else 10
            for i in range(n):
                for j in range(i):
                    d = DIST[order[row[i]], order[row[j]]]
                    if d > LIMIT:
                        far += 1 + (d - LIMIT) // 4
                    if d == 1:
                        adj[i] |= 1 << j
                        adj[j] |= 1 << i
                        edges += 1
            seen = 0
            for i in range(n):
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
                    for j in range(n):
                        if todo >> j & 1:
                            new |= adj[j]
                    todo = new & (~seen)
            cost = 90 * far + 40 * extra + leaf + 24 - edges + bias * (n - 8)
            j = ix - 31 * side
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
def anneal(rows, masks, order, seed, steps, bias, heat):
    np.random.seed(seed)
    best = order.copy()
    value, selected = choose(order, rows, masks, bias)
    optimum = value
    for t in range(steps):
        i = np.random.randint(22)
        j = np.random.randint(37)
        if i == j:
            continue
        if DIST[order[i], order[j]] > 4 and np.random.rand() < 0.66:
            continue
        order[i], order[j] = order[j], order[i]
        new, pick = choose(order, rows, masks, bias)
        temperature = 1.0 + heat * (1 - t / steps) ** 2
        if new <= value or np.random.rand() < np.exp((value - new) / temperature):
            value = new
            if value < optimum:
                optimum = value
                selected = pick
                best = order.copy()
        else:
            order[i], order[j] = order[j], order[i]
    return optimum, best, selected


def place(x, z, seed, steps, bias, heat):
    rows = []
    masks = []
    for side in (x, z):
        candidates = list(options(side))
        assert len(candidates) == 31
        for mask, row in candidates:
            masks.append(mask)
            rows.append(row + [-1] * (10 - len(row)))
    masks = np.asarray(masks, np.int64)
    cost, order, sel = anneal(
        np.asarray(rows, np.int32), masks, start(seed, x, z), seed, steps, bias, heat
    )
    obj = dict(
        x=transform(x, masks[sel[:6]]),
        z=transform(z, masks[sel[6:]]),
        indices=GRID[order[:22]].tolist(),
        seed=seed,
    )
    return cost, obj


def graph(points, row):
    """Squared diameter, number of bridges and number of nearest-neighbor edges."""
    edges = []
    diameter = 0
    for i, j in combinations(row, 2):
        a = points[i][0] - points[j][0]
        b = points[i][1] - points[j][1]
        d = a * a + a * b + b * b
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

    if diameter > LIMIT or not connected(None):
        return None
    return diameter, sum(not connected(edge) for edge in edges), len(edges)


def reselect(obj, by_bridge=False):
    """Enforce connectivity and diameter as hard constraints after annealing."""
    result = dict(obj)
    info = []
    for side in ("x", "z"):
        candidates = []
        for mask, row in options(obj[side]):
            stats = graph(obj["indices"], row)
            if stats is not None:
                radius, bridges, edges = stats
                candidates.append((len(row), bridges, bridges > 0, -edges, radius, mask))
        span = {0}
        basis = []
        key = (lambda u: (u[1], u[2], u[0], u[3:])) if by_bridge else None
        for item in sorted(candidates, key=key):
            mask = item[-1]
            if mask not in span:
                info.append(item)
                basis.append(mask)
                span |= {k ^ mask for k in span}
        if len(basis) != 6:
            return None
        result[side] = transform(obj[side], basis)
    score = tuple(sum(row[i] for row in info) for i in range(4))
    return score + (max(row[4] for row in info),), result


def optimize(initial):
    """Test all site transpositions per round, keeping a fixed reference basis."""
    reference = initial[1]
    best = initial
    swaps = []
    while True:
        previous = best
        for i, j in combinations(range(22), 2):
            points = previous[1]["indices"].copy()
            points[i], points[j] = points[j], points[i]
            trial = reselect(dict(reference, indices=points))
            if trial and trial[0] < best[0]:
                best = trial
                move = [i, j]
        if previous == best:
            return best[0], dict(best[1], swaps=swaps)
        swaps.append(move)
