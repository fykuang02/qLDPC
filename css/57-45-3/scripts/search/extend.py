from itertools import combinations
from lens import dist
from pair import labels


def orbit(P):
    for _ in range(6):
        yield tuple(sorted(P))
        yield tuple(sorted((j, i) for i, j in P))
        P = [(-j, i + j) for i, j in P]


def assign(P, s, kind=1, cap=45000, threshold=16):
    from pysat.card import CardEnc
    from pysat.solvers import Solver

    x = labels(kind=kind)
    G = [frozenset(j for j, b in enumerate(P) if dist(a, b) > threshold) for a in P]
    sites = sorted([i for i in range(29) if G[i]], key=lambda i: (-len(G[i]), i))
    by = {i: [1 + 57 * k + j for j in range(57)] for k, i in enumerate(sites)}
    bits = {i: [1 + 57 * len(sites) + 6 * k + j for j in range(6)] for k, i in enumerate(sites)}
    top = 63 * len(sites)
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
    # Canonical lexicographic order of the six bit profiles on boundary sites.
    for j in range(5):
        prefix = []
        for i in sites:
            a, b = bits[i][j : j + 2]
            clauses.append(prefix + [a, -b])
            top += 1
            clauses.extend([[-top, a, b], [-top, -a, -b]])
            prefix = prefix + [top]
    for i in sites:
        for j in range(6):
            # A single bit can label at most one column on its own.
            if i != s:
                clauses.append([a for a in bits[i] if a != bits[i][j]])
    with Solver(name="cadical195", bootstrap_with=clauses) as sat:
        sat.conf_budget(cap)
        ok = sat.solve_limited()
        if not ok:
            return ok
        solution = set(sat.get_model())
        return {i: [x[k] for k, j in enumerate(by[i]) if j in solution] for i in sites}
