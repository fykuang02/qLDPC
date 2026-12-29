"""Choose a connected, low-weight basis and minimize bridges on the occupied sites."""

from itertools import combinations
from placement import transform


def dist(a, b):
    i, j = a[0] - b[0], a[1] - b[1]
    return i * i + i * j + j * j


def graph(pts):
    p = sorted({tuple(a) for a in pts})
    e = [(i, j) for i, j in combinations(range(len(p)), 2) if dist(p[i], p[j]) == 1]

    def linked(skip):
        seen = {0}
        while True:
            n = len(seen)
            for t in e:
                if t != skip and not seen.isdisjoint(t):
                    seen.update(t)
            if len(seen) == n:
                return n == len(p)

    if not linked(None):
        return None
    return sum(not linked(t) for t in e), len(e)


def prepare(x, z):
    return [
        [
            (a, [i for i, v in enumerate(side) if (a & v).bit_count() & 1])
            for a in range(1, 64)
            if sum((a & v).bit_count() & 1 for v in side) <= 12
        ]
        for side in (x, z)
    ]


def rank(pts, opts):
    info = []
    basis = []
    for side in opts:
        rows = []
        for a, row in side:
            v = [pts[i] for i in row]
            if any(dist(i, j) > 9 for i, j in combinations(v, 2)):
                continue
            g = graph(v)
            if g is not None:
                b, e = g
                rows.append((len(row), b, int(b > 0), -e, a))
        sel = []
        span = {0}
        for k in sorted(rows):
            a = k[-1]
            if a not in span:
                span |= {u ^ a for u in span}
                sel.append(a)
                info.append(k)
                if len(sel) == 6:
                    break
        if len(sel) < 6:
            return None
        basis.append(sel)
    return tuple(sum(r[i] for r in info) for i in range(4)), basis


def improve(obj, steps=0):
    opts = prepare(obj["x"], obj["z"])
    p = obj["indices"]
    t = rank(p, opts)
    if not t:
        return None
    best, base = t
    swaps = []
    for _ in range(steps):
        previous = best
        for i, j in combinations(range(26), 2):
            if p[i] == p[j]:
                continue
            pts = p.copy()
            pts[i], pts[j] = pts[j], pts[i]
            row = rank(pts, opts)
            if row and row[0] < best:
                best, base = row
                move = (i, j)
                save = pts
        if best == previous:
            break
        swaps.append(move)
        p = save
    return best, dict(
        obj, x=transform(obj["x"], base[0]), z=transform(obj["z"], base[1]), indices=p, swaps=swaps
    )
