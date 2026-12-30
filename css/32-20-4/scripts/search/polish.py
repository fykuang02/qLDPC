from anneal import shape, transform, evaluate, rows
from algebra import family
from graph import dist
from numba import njit
import numpy as np
from collections import Counter



def polish(o, loss):
    x, z = family(o["k"])
    sites = shape(o["h"])
    order = np.array([sites.index(tuple(t)) for t in o["indices"]], np.int32)
    R = rows(x, z)
    best, sel = evaluate(order, R, loss)
    start = best
    moves = []
    for _ in range(20):
        before = best
        for i in range(32):
            for j in range(i):
                if order[i] == order[j]:
                    continue
                order[i], order[j] = order[j], order[i]
                key, t = evaluate(order, R, loss)
                if key < best:
                    best = key
                    sel = t
                    move = (i, j)
                order[i], order[j] = order[j], order[i]
        if best == before:
            break
        i, j = move
        order[i], order[j] = order[j], order[i]
        moves.append([i, j])
    return dict(
        o,
        start=start,
        cost=best,
        moves=moves,
        indices=[list(sites[i]) for i in order],
        basis=sel.tolist(),
        x=transform(x, sel[:6]),
        z=transform(z, sel[6:]),
    )


@njit
def single_score(order, D, R):
    best = 0
    for s in range(2):
        basis = np.zeros(6, np.int32)
        cnt = 0
        for k in range(62):
            row = R[k + 62 * s]
            good = True
            for i in range(16):
                for j in range(i):
                    if D[order[row[i]], order[row[j]]] > 16:
                        good = False
                        break
                if not good:
                    break
            if good:
                u = k + 1 + int(k >= 31)
                for i in range(6):
                    if u >> i & 1:
                        if basis[i]:
                            u ^= basis[i]
                        else:
                            basis[i] = u
                            cnt += 1
                            break
        best += cnt
    return best


def single(k, seed, trials):
    pts = [(i, j) for i in range(-3, 4) for j in range(-3, 4) if abs(i + j) <= 3]
    D = np.array([[dist(p, q) for q in pts] for p in pts], np.int32)
    R = rows(*family(k))
    rng = np.random.default_rng(seed)
    return Counter(single_score(rng.permutation(37), D, R) for _ in range(trials))
