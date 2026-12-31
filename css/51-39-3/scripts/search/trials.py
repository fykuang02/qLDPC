from layout import trial, shape
import numpy as np


def preplace(o, seed):
    h = o["shape"]
    group = {int(i): q for i, q in o["placed"].items()}
    order = np.full(51, -1)
    for i, g in group.items():
        order[g] = i
    fill = [i for i in range(26) if i not in group for _ in range(2)]
    order[order < 0] = np.random.default_rng(seed).permutation(fill)
    return dict(o, indices=[list(shape(h)[i]) for i in order], route=[])


def qualitykey(o):
    f, m, b, e = o["losses"]
    return f, b, -e, m


def arrange(o, t, seed, count=10):
    h = o["shape"]
    hard = 60000 if "placed" in o else 1100
    starts = []
    for j in range(count):
        a = preplace(o, seed + j) if "placed" in o else None
        q = trial(o, h, t, seed + j, 21500, hard, j % 2, 80, False, a)
        starts.append(q)
    initial = sorted(starts, key=qualitykey)
    for j, b in enumerate(initial[:3]):
        q = trial(o, h, t, seed + j + 50, 28500, hard, 0, 8, True, b)
        starts.append(q)
    return starts
