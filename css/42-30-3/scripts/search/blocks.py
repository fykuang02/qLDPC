"""Place far-site pairs before filling the interior of each triangular patch."""

from itertools import combinations
from functools import lru_cache


def dist(a, b):
    x, y = a[0] - b[0], a[1] - b[1]
    return x * x + x * y + y * y


def shape(h):
    pts = [(i, j) for i in range(-2, 3) for j in range(-2, 3) if abs(i + j) <= 2]
    if h == 8:
        return sorted(
            sorted(
                ((i, j) for i in range(-3, 4) for j in range(-3, 4)),
                key=lambda p: dist((3 * p[0], 3 * p[1]), (1, 1)),
            )[:21]
        )
    if h == 7:
        return sorted(
            sorted(
                ((i, j) for i in range(-3, 4) for j in range(-3, 4)),
                key=lambda p: dist((2 * p[0], 2 * p[1]), (1, 0)),
            )[:21]
        )
    return pts + [(3, -1), [(3, -2), (2, 1), (1, 2), (-3, 1), (-1, 3), (-2, 3), (-3, 2)][h]]


@lru_cache(maxsize=12)
def starts(x, z, h, max_solutions=12, budget=900):
    pts = shape(h)
    adj = [{j for j, b in enumerate(pts) if dist(a, b) > (16 if h == 8 else 13)} for a in pts]
    v = [a | b << 6 for a, b in zip(x, z)]
    U = (1 << len(v)) - 1
    missing = [sum(1 << j for j, b in enumerate(v) if not (a & b)) for a in v]
    pairs = sorted(
        [
            ((i, j), 1 << i | 1 << j, missing[i] & missing[j])
            for i, j in combinations(range(42), 2)
            if (missing[i] & missing[j]).bit_count() >= 2
        ],
        key=lambda a: -a[2].bit_count(),
    )
    need = [2 * len(ne) for ne in adj]
    options = {i: [t for t in pairs if t[2].bit_count() >= w] for i, w in enumerate(need) if w}
    if any(not c for c in options.values()):
        return []
    solutions = []
    placed = {}
    steps = [0]

    def stage(used):
        if not len(options) - len(placed):
            solutions.append({k: t[0] for k, t in placed.items()})
            return
        steps[0] += 1
        choices = None
        for i, c in options.items():
            if i in placed:
                continue
            allowed = U ^ used
            n = need[i]
            for j in adj[i]:
                if j in placed:
                    allowed &= placed[j][2]
                    n -= len(placed[j][0])
            valid = [t for t in c if not t[1] & ~allowed and (t[2] & ~used).bit_count() >= n]
            if not valid:
                return
            if choices is None or len(valid) < len(choices):
                choices = valid
                key = i
        for t in choices:
            placed[key] = t
            stage(used | t[1])
            del placed[key]
            if len(solutions) >= max_solutions or steps[0] >= budget:
                break

    stage(0)
    return solutions
