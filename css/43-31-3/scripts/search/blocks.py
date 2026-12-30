from itertools import combinations
from functools import lru_cache
from shapes import shape, dist


@lru_cache(maxsize=20)
def starts(x, z, h, max_solutions=12, budget=900):
    pts = shape(h)
    adj = [{j for j, b in enumerate(pts) if dist(a, b) > (16 if h == 9000 else 13)} for a in pts]
    U, pairs, singles = options_for(x, z)
    need = [sum(1 if j == 21 else 2 for j in ne) for ne in adj]
    options = {
        i: [t for t in (singles if i == 21 else pairs) if t[2].bit_count() >= w]
        for i, w in enumerate(need)
        if w
    }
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


@lru_cache(4)
def options_for(x, z):
    v = [a | b << 6 for a, b in zip(x, z)]
    U = (1 << len(v)) - 1
    missing = [sum(1 << j for j, b in enumerate(v) if not (a & b)) for a in v]
    pairs = sorted(
        [
            ((i, j), 1 << i | 1 << j, missing[i] & missing[j])
            for i, j in combinations(range(43), 2)
            if (missing[i] & missing[j]).bit_count() >= 1
        ],
        key=lambda a: -a[2].bit_count(),
    )
    singles = [((i,), 1 << i, missing[i]) for i in range(43)]
    return U, pairs, singles
