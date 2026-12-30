"""Assign the double tip and all seven distant pairs before local swaps."""

import numpy as np
from blocks import stems
from layout import rows, shape, optimize, loss_of


def tip_run(obj, seed, steps, table, hard=False):
    rng = np.random.default_rng(seed)
    groups = stems(tuple(obj["x"]), tuple(obj["z"]))
    tip, a, b, pool, extra = groups[rng.integers(len(groups))]
    c = extra[rng.integers(len(extra))]
    if rng.integers(2):
        a, b = b, a
    if rng.integers(2):
        c = c[2:] + c[:2]
    others = rng.permutation(sorted(set(pool) - set(c)))[:4]
    pts = shape(0)
    order = np.full(40, -1, np.int32)
    order[list(tip)] = pts.index((3, -1))
    for group, near, far in [
        (a, (-2, 0), (2, 0)),
        (b, (-2, 2), (2, -2)),
        (c, (0, 2), (0, -2)),
        (others, (-2, 1), (-1, -1)),
    ]:
        order[list(group[:2])] = pts.index(near)
        order[list(group[2:])] = pts.index(far)
    order[order < 0] = rng.permutation([i for i in range(20) if i not in order for _ in range(2)])
    R = rows(obj)
    assert loss_of(order, R, table[1]) == 0
    if steps:
        order = optimize(R, table[0] + table[1] * (15000 if hard else 250), order, seed, steps, 33)
    counts = [int(loss_of(order, R, v)) for v in table]
    return dict(
        obj,
        shape=0,
        tip_start=True,
        hard=hard,
        steps=steps,
        seed=seed,
        penalty=0,
        losses=counts,
        indices=[list(pts[i]) for i in order],
        layers=2,
    )
