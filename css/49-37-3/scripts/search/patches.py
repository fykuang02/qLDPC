from itertools import product, combinations
from lens import dist
from lattice import canonical


def orbit(P):
    for _ in range(6):
        yield tuple(sorted(P))
        yield tuple(sorted((j, i) for i, j in P))
        P = [(-j, i + j) for i, j in P]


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
    choices = {}
    for k, P in enumerate(sorted(seen)):
        for s in P:
            q = [p for p in P if p != s] + [s]
            if not any(dist(p, s) > 16 for p in q):
                continue
            key = min(orbit([(i - s[0], j - s[1]) for i, j in q[:-1]]))
            if key in choices:
                continue
            a = [(i - 2, j) for i, j in q]
            near = sum(dist(p, b) == 1 for p, b in combinations(a, 2))
            degrees = [sum(dist(p, b) > 16 for b in a) for p in a]
            n = sum(degrees) // 2
            f = sum(i > 0 for i in degrees)
            eq = sum(dist(p, b) == 16 for p, b in combinations(a, 2))
            choices[key] = (n, -near, eq, f, -degrees[-1], k, s, a)
    return sorted(choices.values())
