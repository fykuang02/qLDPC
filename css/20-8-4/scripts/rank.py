"""Optimize the choice of checks on a fixed placement by greedy basis selection."""

from itertools import combinations


def graph(placements, row):
    def dist(i, j):
        a, b = [x - y for x, y in zip(placements[i], placements[j])]
        return a * a + a * b + b * b

    r = max(dist(i, j) for i, j in combinations(row, 2))
    ed = [(i, j) for i, j in combinations(row, 2) if dist(i, j) == 1]

    def connected(skip):
        s = {row[0]}
        while True:
            k = len(s)
            for e in ed:
                if e != skip and (e[0] in s or e[1] in s):
                    s.update(e)
            if len(s) == k:
                return len(s) == len(row)

    return r, sum(not connected(e) for e in ed) if connected(None) else 99, len(ed)


def combos(side):
    return [(a, [i for i, v in enumerate(side) if (a & v).bit_count() & 1]) for a in range(1, 64)]


def change(side, points, limit=13):
    opts = []
    for a, row in combos(side):
        if len(row) != 8:
            continue
        r, b, e = graph(points, row)
        if r <= limit and b != 99:
            opts.append((b, b > 0, -e, r, a))
    span = {0}
    sel = []
    for t in sorted(opts):
        if t[-1] not in span:
            sel.append(t)
            span |= {k ^ t[-1] for k in span}
    assert len(sel) <= 6
    if len(sel) < 6:
        return None
    return sel


def tag(obj, limit=13):
    x, z = obj["x"], obj["z"]
    pts = obj["indices"]
    a, b = change(x, pts, limit), change(z, pts, limit)
    if not a or not b:
        return
    sel = a + b
    return (
        sum(r[0] for r in sel),
        sum(r[1] for r in sel),
        sum(r[2] for r in sel),
        max(r[3] for r in sel),
    ), [r[-1] for r in sel]


def basis(x, us):
    return [sum(((v & a).bit_count() & 1) << j for j, a in enumerate(us)) for v in x]


def refine(obj, src, limit):
    h = tag(obj, limit)
    if not h:
        return None
    stats, m = h
    v = dict(x=basis(obj["x"], m[:6]), z=basis(obj["z"], m[6:]), indices=obj["indices"], changes=m)
    if "meta" in obj:
        v.update(index=obj["meta"][0], seed=obj["meta"][1])
    else:
        v.update(index=obj["index"], seed=obj["seed"], basis=obj["basis"])
    v["method"] = src
    return stats, v


def rank(groups):
    rows = []
    for source, group in groups:
        for r in group:
            obj = refine(r, source, 13)
            if obj:
                rows.append(obj)
    rows.sort(key=lambda a: a[0])
    return rows
