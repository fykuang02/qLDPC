"""One-side perimeter assignments by matching positions to allowed labels."""

from random import Random
from itertools import combinations, product
from functools import lru_cache
import numpy as np
from pair import labels

OUT = [0, 1, 2, 6, 20, 19, 18, 14, 15, 9, 5, 10, 3]


def sites():
    return OUT + [i for i in range(22) if i not in OUT] + [22]


def slots():
    return [i for i in sites() for j in range(1 if i == 22 else 2)]


@lru_cache(None)
def configs():
    # Choose masks U,V for the four pairs of sites. Cross edges constrain A,c and C,a.
    masks = [i for i in range(64) if i.bit_count() == 3]
    small = {u: [v for v in range(64) if v & u == v and v.bit_count() >= 2] for u in masks}
    out = []
    for u, v in combinations(masks, 2):
        if (u & v).bit_count() == 0:
            continue
        for r, s in [(u, v), (v, u)]:
            for a, c in product(small[r], small[s]):
                for b, d in product(small[63 ^ r], small[63 ^ s]):
                    if a & d or c & b:
                        continue
                    for e in [63 ^ (r | s)]:
                        if e.bit_count() != 2:
                            continue
                        out.append((a, r, c, s, b, 63 ^ r, d, 63 ^ s, e))
    return out


@lru_cache(None)
def options(u):
    return [v for v in range(1, 64) if v & u == v and v.bit_count() >= 2]


def cards(f, seed, size):
    x = labels(f)
    rng = Random(seed)
    masks = [[i for i, v in enumerate(x) if u & v == v] for u in range(64)]
    result = []
    for turn in range(1000 * size):
        a, r, c, s, b, t, d, v, e = rng.choice(configs())
        R, S, T, V = [rng.choice(options(k)) for k in (r, s, t, v)]
        groups = [a, R, c, S, b, T, d, V, 63 ^ R, 63 ^ S, 63 ^ T, 63 ^ V, 63 ^ e]
        lists = [rng.sample(masks[k], len(masks[k])) for k in groups for _ in range(2)] + [
            [x.index(e)]
        ]
        owner = [-1] * 45

        def visit(i):
            for j in lists[i]:
                if seen[j]:
                    continue
                seen[j] = True
                if owner[j] == -1 or visit(owner[j]):
                    owner[j] = i
                    return True
            return False

        for i in sorted(range(27), key=lambda i: len(lists[i])):
            seen = [False] * 45
            if not visit(i):
                break
        else:
            p = [-1] * 45
            p[26:44] = [j for j, k in enumerate(owner) if k < 0]
            for j, k in enumerate(owner):
                if k >= 0:
                    p[44 if k == 26 else k] = j
            result.append(p)
            if len(result) == size:
                return np.array(result, np.int32)
    raise ValueError(len(result))
