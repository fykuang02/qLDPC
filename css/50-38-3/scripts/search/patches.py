from itertools import product, combinations
from lens import dist
from lattice import canonical


def patches():
    seen = set()
    pts = list(product(range(-5, 6), repeat=2))
    for x, y in product(range(13), repeat=2):

        def d(a):
            return dist((12 * a[0], 12 * a[1]), (x, y))

        tmp = sorted(pts, key=d)
        r = d(tmp[24])
        inside = [p for p in tmp if d(p) < r]
        edge = [p for p in tmp if d(p) == r]
        for select in combinations(edge, 25 - len(inside)):
            seen.add(canonical(inside + list(select)))
    choices = []
    for P in sorted(seen):
        a = [(i - 2, j) for i, j in P]
        near = sum(dist(p, b) == 1 for p, b in combinations(a, 2))
        degrees = [sum(dist(p, b) > 16 for b in a) for p in a]
        n = sum(degrees) // 2
        f = sum(i > 0 for i in degrees)
        eq = sum(dist(p, b) == 16 for p, b in combinations(a, 2))
        choices.append((n, -near, eq, f, max(degrees), a))
    return sorted(choices)
