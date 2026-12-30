"""Cover every opposite-corner assignment up to the symmetries of a hexagon."""

from itertools import combinations, product
from functools import lru_cache
import numpy as np
from layout import rows, shape, loss_of, optimize


@lru_cache(maxsize=4)
def eligible(x, z):
    v = [a | (b << 6) for a, b in zip(x, z)]
    blocks = []
    for i, j in combinations(range(len(v)), 2):
        missing = [k for k in range(i + 1, len(v)) if not (v[k] & (v[i] | v[j]))]
        blocks.extend((i, j, a, b) for a, b in combinations(missing, 2))
    return blocks


@lru_cache(maxsize=4)
def choices(x, z):
    groups = [t for t in combinations(eligible(x, z), 3) if len(set(sum(t, ()))) == 12]
    return [(g, (1, i, j)) for g in groups for i, j in product([1, -1], repeat=2)]


def trial_corners(obj, seed, steps, table, case):
    rng = np.random.default_rng(seed)
    groups, signs = choices(tuple(obj["x"]), tuple(obj["z"]))[case]
    pts = shape(0)
    order = np.full(38, -1, np.int32)
    for (x, y), group, sgn in zip([(2, 0), (0, 2), (-2, 2)], groups, signs):
        x *= sgn
        y *= sgn
        order[list(group[:2])] = pts.index((x, y))
        order[list(group[2:])] = pts.index((-x, -y))
    order[order < 0] = rng.permutation([i for i in range(19) if i not in order for _ in range(2)])
    R = rows(obj)
    if steps:
        order = optimize(R, table[0] + table[1] * 250, order, seed, steps, 33)
    counts = [int(loss_of(order, R, v)) for v in table]
    return dict(
        obj,
        shape=0,
        case=case,
        steps=steps,
        seed=seed,
        penalty=0,
        losses=counts,
        indices=[list(pts[i]) for i in order],
        layers=2,
    )
