"""Initialize all three antipodal corners with check-disjoint blocks."""

from itertools import combinations
from functools import lru_cache
import numpy as np
from layout import rows, shape, loss_of, optimize


@lru_cache(maxsize=4)
def eligible(x, z):
    v = [a | (b << 6) for a, b in zip(x, z)]
    pair = [(i, j) for i, j in combinations(range(len(v)), 2)]
    both = []
    single = []
    for i, j in pair:
        missing = [k for k in range(len(v)) if not (v[k] & (v[i] | v[j]))]
        single.extend((i, j, k) for k in missing)
        both.extend((i, j, a, b) for a, b in combinations(missing, 2))
    return both, single


def trial_corners(obj, seed, steps, table):
    rng = np.random.default_rng(seed)
    both, single = eligible(tuple(obj["x"]), tuple(obj["z"]))
    pts = shape(0)
    order = np.full(37, -1, np.int32)
    coords = [(2, 0), (0, 2), (-2, 2)]
    for _ in range(2000):
        groups = [both[rng.integers(len(both))] for _ in range(2)] + [
            single[rng.integers(len(single))]
        ]
        if len(set(sum(groups, ()))) == 11:
            break
    else:
        raise ValueError("No disjoint corner assignment found")
    for (x, y), group in zip(coords, groups):
        if rng.integers(2):
            x, y = -x, -y
        order[list(group[:2])] = pts.index((x, y))
        order[list(group[2:])] = pts.index((-x, -y))
    order[order < 0] = rng.permutation([i for i in range(19) if i not in order for _ in range(2)])
    R = rows(obj)
    if steps:
        order = optimize(R, table[0] + table[1] * 250, order, seed, steps, 18)
    counts = [int(loss_of(order, R, v)) for v in table]
    return dict(
        obj,
        shape=0,
        corner_start=True,
        steps=steps,
        seed=seed,
        penalty=0,
        losses=counts,
        indices=[list(pts[i]) for i in order],
        layers=2,
    )
