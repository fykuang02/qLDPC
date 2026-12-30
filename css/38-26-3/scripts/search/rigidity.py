"""Classify diameter-feasible patches with at most one far neighbor per site."""



def norm(i, j):
    return i * i + i * j + j * j


def far(a, b, limit):
    return norm(a[0] - b[0], a[1] - b[1]) > limit


def allowed(site, subset, limit):
    neighbors = [a for a in subset if far(site, a, limit)]
    return not neighbors or (
        len(neighbors) == 1 and all(not far(neighbors[0], b, limit) for b in subset)
    )


def enumerate_patches(limit):
    assert limit in (12, 13)
    # All other points lie within twice the target distance by a common neighbor.
    pool = [
        (i, j)
        for i in range(9)
        for j in range(-8, 9)
        if (i, j) > (0, 0) and norm(i, j) <= 4 * limit
    ]
    near = [a for a in pool if norm(*a) <= limit]
    rest = [a for a in pool if norm(*a) > limit]

    def grow(prefix, choices):
        if len(prefix) == 18:
            for a in choices + rest:
                if allowed(a, prefix, limit):
                    yield tuple(sorted(prefix + [a]))
            return
        while len(choices) >= 18 - len(prefix):
            v, choices = choices[0], choices[1:]
            extended = prefix + [v]
            yield from grow(extended, [a for a in choices if allowed(a, extended, limit)])

    return set(grow([(0, 0)], near))
