"""Optimize the lower L4 design for a squared diameter cap of 16."""

from layout import shape, penalties, dist, trial
import numpy as np


def relaxed_table(tbl):
    pts = shape(0)
    D = np.array([[dist(a, b) if dist(a, b) > 16 else 0 for a in pts] for b in pts], np.int32)
    return (tbl[0], penalties(D)[0], tbl[2], tbl[3])


def relaxed(obj, seed, tbl, steps=18000):
    o = trial(obj, 0, seed, steps, 0, tbl)
    o["relaxed"] = True
    return o
