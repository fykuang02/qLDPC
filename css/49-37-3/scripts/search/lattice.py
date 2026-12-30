from lens import dist


def far(P, bound=13):
    return [frozenset(j for j, b in enumerate(P) if dist(a, b) > bound) for a in P]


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
