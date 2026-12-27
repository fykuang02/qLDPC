"""Pair two copies of the 25 binary labels, equivariantly under C5 rotation.

This counts intersections of two partial Steiner triple systems only.
"""

from collections import Counter
from itertools import permutations, product


def rot(x, i):
    return ((x << i) | (x >> (5 - i))) & 31


reps = (1, 3, 5, 7, 11)
orbit = {x: tuple(rot(x, i) for i in range(5)) for x in range(32)}
labels = sorted(x for r in reps for x in orbit[r])
triples = [(x, y, x ^ y) for x in labels for y in labels if x < y < x ^ y and x ^ y in labels]
triples = [
    tri for tri in triples if all(tri <= tuple(sorted(rot(x, i) for x in tri)) for i in range(1, 5))
]
old = list(range(32))
for i in range(5):
    a, b = rot(2, i), rot(3, i)
    old[a], old[b] = b, a


def reduction(a, b):
    s = 0
    for i, x in enumerate(orbit[a]):
        if x & 1:
            s ^= rot(b, i)
    return s


def sweep():
    hist = Counter()
    best = None
    for order in permutations(reps):
        parts = [[(reduction(a, b), b) for b in orbit[r]] for a, r in zip(reps, order)]
        for (u, a), (v, b), (w, c), (y, d), (z, e) in product(*parts):
            if u ^ v ^ w ^ y ^ z:
                continue
            p = [0] * 32
            for r, t in zip(reps, (a, b, c, d, e)):
                for x, s in zip(orbit[r], orbit[t]):
                    p[x] = s
            count = 5 * sum(p[x] ^ p[y] == p[z] for x, y, z in triples)
            changes = 5 * sum(p[r] != old[r] for r in reps)
            hist[count, changes] += 1
            key = (count, changes)
            if best is None or key < best:
                best = key
                print(
                    "intersection, changes",
                    best,
                    "images",
                    (a, b, c, d, e),
                    "permutation",
                    [p[x] for x in labels],
                    flush=True,
                )
    print("orbit representatives", reps, "triple representatives", triples)
    print("commuting", sum(hist.values()), "counts", sorted(hist.items()))


if __name__ == "__main__":
    sweep()
