from itertools import combinations
from functools import lru_cache
from shapes import shape, dist


@lru_cache(maxsize=12)
def starts(x, z, h, core, limit=48):
    pts = shape(h)
    placed = {int(i): list(t) for i, t in core}
    used = set(sum(placed.values(), []))
    v = [a | (b << 6) for a, b in zip(x, z)]
    solutions = []
    adj = {i: [j for j, b in enumerate(pts) if dist(a, b) > 13] for i, a in enumerate(pts)}
    rest = [i for i in adj if adj[i] and i not in placed]
    assert len(rest) == 5 and all(len(adj[i]) == 1 and adj[i][0] in placed for i in rest)
    choices = {
        i: [
            k
            for k in range(45)
            if k not in used and all(not (v[k] & v[a]) for a in placed[adj[i][0]])
        ]
        for i in rest
    }
    rest.sort(key=lambda i: len(choices[i]))

    def visit(n):
        if n == len(rest):
            solutions.append(dict(placed))
            return
        i = rest[n]
        for p in combinations([k for k in choices[i] if k not in used], 2):
            used.update(p)
            placed[i] = p
            visit(n + 1)
            used.difference_update(p)
            del placed[i]
            if len(solutions) >= limit:
                break

    visit(0)
    return solutions


def prepare_starts(obj):
    core = tuple((i, tuple(obj["placed"][str(i)])) for i in (0, 1, 2, 6, 20, 19, 18, 14, 22))
    return starts(tuple(obj["x"]), tuple(obj["z"]), 9007, core)
