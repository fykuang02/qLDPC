from itertools import combinations
from lens import dist
from patches import patches, shortlist


def orbit(P):
    for _ in range(6):
        yield tuple(sorted(P))
        yield tuple(sorted((j, i) for i, j in P))
        P = [(-j, i + j) for i, j in P]


def assign(P, s, kind=1, cap=45000, threshold=16, omit=()):
    from pysat.card import CardEnc
    from pysat.solvers import Solver

    x = list(range(1, 64))
    G = [
        frozenset(
            j
            for j, b in enumerate(P)
            if dist(a, b) > threshold and tuple(sorted([i, j])) not in omit
        )
        for i, a in enumerate(P)
    ]
    sites = sorted([i for i in range(27) if G[i]], key=lambda i: (-len(G[i]), i))
    by = {i: [1 + 63 * k + j for j in range(63)] for k, i in enumerate(sites)}
    bits = {i: [1 + 63 * len(sites) + 6 * k + j for j in range(6)] for k, i in enumerate(sites)}
    top = 69 * len(sites)
    clauses = []
    for i in sites:
        c = CardEnc.equals(lits=by[i], bound=2 - (i == s), top_id=top, encoding=1)
        top = c.nv
        clauses += c.clauses
        for j in range(6):
            ls = [by[i][k] for k, v in enumerate(x) if v >> j & 1]
            clauses.extend([[-v, bits[i][j]] for v in ls])
            clauses.append([-bits[i][j]] + ls)
        hi = 6 - (2 * len(G[i]) - (s in G[i])).bit_length()
        for group in combinations(bits[i], hi + 1):
            clauses.append([-v for v in group])
    for i, j in combinations(sites, 2):
        clauses.extend([-a, -b] for a, b in zip(by[i], by[j]))
        if i in G[j]:
            clauses.extend([-a, -b] for a, b in zip(bits[i], bits[j]))
    for k, i in enumerate(sites):
        for j in range(5):
            clauses.append([-bits[i][j + 1]] + [bits[p][j] for p in sites[: k + 1]])
    for i, j in combinations(sites, 2):
        if 2 * len(G[i] & G[j]) - int(s in G[i] & G[j]) >= 4 and s not in (i, j):
            for group in combinations(range(6), 4):
                from itertools import product

                for row in product([i, j], repeat=4):
                    clauses.append([-bits[v][b] for v, b in zip(row, group)])
    with Solver(name="cadical195", bootstrap_with=clauses) as sat:
        sat.conf_budget(cap)
        ok = sat.solve_limited()
        if not ok:
            return ok
        solution = set(sat.get_model())
        return {i: [x[k] for k, j in enumerate(by[i]) if j in solution] for i in sites}


if __name__ == "__main__":
    R = patches()
    D = list(shortlist(R))
    from collections import Counter

    results = Counter()
    for ix, (k, s) in enumerate(D):
        r = assign(R[k][-1], s, cap=20000)
        results[bool(r) if r != None else None] += 1
        if r != False:
            print("check", ix, k, s, str(r)[:180], flush=True)
        if ix % 12 == 0:
            print(ix, results, flush=True)
    print("total", len(R), len(D), results)
