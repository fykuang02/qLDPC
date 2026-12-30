"""Begin with all far-pair constraints satisfied on a 24-site patch."""

from blocks import prepare_starts
import numpy as np
from layout import rows, shape, loss_of, optimize


def tip_run(obj, seed, steps, table, hard=False):
    h = obj["shape"]
    rng = np.random.default_rng(seed)
    groups = prepare_starts(obj)
    group = groups[rng.integers(len(groups))]
    order = np.full(48, -1, np.int32)
    for k, t in group.items():
        order[list(t)] = k
    order[order < 0] = rng.permutation([i for i in range(24) if i not in group for _ in range(2)])
    R = rows(obj)
    assert loss_of(order, R, table[1]) == 0
    if steps:
        order = optimize(R, table[0] + table[1] * (15000 if hard else 250), order, seed, steps, 33)
    counts = [int(loss_of(order, R, v)) for v in table]
    pts = shape(h)
    return dict(
        obj,
        shape=h,
        tip_start=True,
        hard=hard,
        steps=steps,
        seed=seed,
        penalty=0,
        losses=counts,
        indices=[list(pts[i]) for i in order],
        layers=2,
    )
