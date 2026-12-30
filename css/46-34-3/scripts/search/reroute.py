from lens import dist
from itertools import combinations
from pysat.card import CardEnc
from pysat.solvers import Solver


def test(p, o, cap=6000):
    x = [a + (b << 6) for a, b in zip(o["x"], o["z"])]
    sites = list(range(23))
    by = [[1 + 46 * i + k for k in range(46)] for i in sites]
    bits = [[1 + 46 * 23 + 12 * i + k for k in range(12)] for i in sites]
    base = 23 * 58
    clauses = []
    for i in sites:
        c = CardEnc.equals(lits=by[i], bound=2, top_id=base, encoding=1)
        base = c.nv
        clauses += c.clauses
        near = [m for m in sites if dist(p[i], p[m]) == 1]
        far = [m for m in sites if dist(p[i], p[m]) > 13]
        for j in range(12):
            u = bits[i][j]
            labels = [by[i][k] for k, v in enumerate(x) if v >> j & 1]
            clauses.extend([[-v, u] for v in labels])
            clauses.append([-u] + labels)
            for l in near:
                clauses.append([-u] + [bits[m][j] for m in near if m != l])
        hi = 6 - (2 * len(far)).bit_length()
        for group in (bits[i][:6], bits[i][6:]):
            for subset in combinations(group, hi + 1):
                clauses.append([-q for q in subset])
    for i, j in combinations(sites, 2):
        clauses.extend([-a, -b] for a, b in zip(by[i], by[j]))
        if dist(p[i], p[j]) > 13:
            clauses.extend([-a, -b] for a, b in zip(bits[i], bits[j]))
    with Solver(name="cadical195", bootstrap_with=clauses) as sat:
        if o.get("indices") and p == __import__("shapes").shape(13):
            sat.set_phases(
                [by[i][k] for i in sites for k in range(46) if o["indices"][k] == list(p[i])]
            )
        sat.conf_budget(cap)
        ok = sat.solve_limited()
        if not ok:
            return ok
        sol = set(sat.get_model())
        return [list(next(p[i] for i in sites if by[i][k] in sol)) for k in range(46)]
