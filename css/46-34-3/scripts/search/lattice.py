from itertools import combinations, permutations
from lens import dist, lenses, candidates


def far(P, bound=13):
    return [frozenset(j for j, b in enumerate(P) if dist(a, b) > bound) for a in P]


def reject(G):
    # Two sites use at least three bits, as do their two or three common distant sites.
    blocks = []
    for i, j in combinations(range(23), 2):
        v = G[i] & G[j]
        if len(v) >= 2:
            w = frozenset.intersection(*(G[u] for u in v))
            blocks.append((w, v))
    blocks = sorted(set(blocks), key=lambda t: tuple(tuple(sorted(u)) for u in t))
    # Each side of a biclique is on a complementary triple.
    for (a, b), (c, d) in permutations(blocks, 2):
        if len(a & c) >= 2 and len(a | c) > 3:
            return "twin"
        if len(a & c) >= 2 and len(b | d) > 3:
            return "dual"
        if len(a & c) >= 2 and (a & d or b & c):
            return "cross"
        if a & c and b & c:
            return "split"
        if len(a | c) >= 4 and b & d:
            # One shared opposite site. The unions on a,c must use different triples.
            # A site in d outside b&d necessarily uses U minus V.
            z1 = {i for i in a if G[i] & (d - b)}
            z2 = {i for i in c if G[i] & (b - d)}
            if len(z1 | z2 | (a & c)) >= 2:
                return "motif"
    return "other"


def canonical(P):
    def form(p):
        x, y = min(p)
        return tuple(sorted((i - x, j - y) for i, j in p))

    def orbit(p):
        for _ in range(6):
            yield form(p)
            yield form([(j, i) for i, j in p])
            p = [(-j, i + j) for i, j in p]

    return min(orbit(P))


def scan(bound):
    allsets = set()
    total = 0
    for p, q, d, pts, _ in lenses(bound):
        calls, sets = candidates(p, q, d, pts, bound)
        unique = {canonical(P) for P in sets}
        print("lens", bound, q, d, calls, len(sets), len(unique), flush=True)
        allsets.update(unique)
        total += len(sets)
    others = sorted(P for P in allsets if reject(far(P, bound)) == "other")
    print("surviving screens", bound, total, len(allsets), len(others), flush=True)
    return others
