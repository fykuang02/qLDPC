"""Allow the singly occupied site to move by adding an empty slot."""

import numpy as np
from numba import njit
from layout import shape, rows, loss_of
from collections import Counter


@njit
def walks(R, cost, order, seed, steps):
    np.random.seed(seed)
    a = order.copy()
    v = loss_of(a, R, cost)
    best = a.copy()
    minimum = v
    for it in range(steps):
        i = np.random.randint(34)
        j = np.random.randint(34)
        k = j
        if np.random.rand() < 0.32:
            k = np.random.randint(34)
        a[i], a[j] = a[j], a[i]
        a[j], a[k] = a[k], a[j]
        new = loss_of(a, R, cost)
        if new <= v or np.random.rand() < np.exp((v - new) / (0.3 + 5 * (1 - it / steps) ** 2)):
            v = new
            if v < minimum:
                minimum = v
                best = a.copy()
        else:
            a[j], a[k] = a[k], a[j]
            a[i], a[j] = a[j], a[i]
    for _ in range(15):
        a = best.copy()
        p = minimum
        for i in range(34):
            for j in range(i):
                a[i], a[j] = a[j], a[i]
                for k in range(j + 1):
                    a[j], a[k] = a[k], a[j]
                    new = loss_of(a, R, cost)
                    if new < minimum:
                        minimum = new
                        best = a.copy()
                    a[j], a[k] = a[k], a[j]
                a[i], a[j] = a[j], a[i]
        if p == minimum:
            break
    return best


def improve(o, seed, steps, table):
    sites = shape(o["shape"])
    R = rows(o)
    pos = [sites.index(tuple(p)) for p in o["indices"]]
    (singleton,) = [i for i, v in Counter(pos).items() if v == 1]
    order = np.array(pos + [singleton], np.int32)
    result = walks(R, table[0] + table[1] * 250, order, seed, steps)
    loss = [int(loss_of(result, R, v)) for v in table]
    return dict(
        o,
        refine_seed=seed,
        refine_steps=steps,
        indices=[list(sites[i]) for i in result[:33]],
        losses=loss,
    )
