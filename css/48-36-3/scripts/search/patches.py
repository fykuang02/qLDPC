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
        r = d(tmp[23])
        inside = [p for p in tmp if d(p) < r]
        edge = [p for p in tmp if d(p) == r]
        for select in combinations(edge, 24 - len(inside)):
            seen.add(canonical(inside + list(select)))
    choices = []
    for Q in seen:
        P = [(i - 2, j) for i, j in Q]
        deg = [sum(dist(p, b) > 16 for b in P) for p in P]
        choices.append(
            (
                sum(deg) // 2,
                -sum(dist(p, q) == 1 for p, q in combinations(P, 2)),
                sum(d > 0 for d in deg),
                max(deg),
                P,
            )
        )
    return sorted(choices)
