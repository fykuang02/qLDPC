"""Necessary mask constraints for the maximum check diameter on a triangular lattice."""

from itertools import combinations
from lattice import far
from extend import options
from pysat.card import CardEnc
from pysat.solvers import Solver

from hall import fill


def solve_exact(P, limit=300):
    G = far(P)
    sites = [i for i in range(24) if G[i]]
    bits = [[1 + 6 * i + k for k in range(6)] for i in range(24)]
    top = 144
    clauses = []
    for i in sites:
        for j in G[i]:
            if i < j:
                clauses.extend([-a, -b] for a, b in zip(bits[i], bits[j]))
        for C in combinations(bits[i], 6 if i == 23 else 5):
            clauses.append(list(C))
        hi = 6 - (2 * len(G[i]) - int(23 in G[i])).bit_length()
        for C in combinations(bits[i], hi + 1):
            clauses.append([-b for b in C])
    # Fix the first complementary pair of triples by permuting the six bits.
    for i, j in combinations(range(23), 2):
        B = (G[i] & G[j]) - {23}
        if len(B) >= 2:
            for a in [i, j]:
                clauses.extend([[-b] for b in bits[a][3:]])
            for a in B:
                clauses.extend([[-b] for b in bits[a][:3]])
            break
    for sz in [2, 3]:
        for c in combinations(range(6), sz):
            contained = []
            for i in sites:
                if i == 23:
                    continue
                top += 1
                contained.append(top)
                clauses.append([top] + [b for j, b in enumerate(bits[i]) if j not in c])
            a = CardEnc.atmost(lits=contained, bound=1 if sz == 2 else 3, encoding=1, top_id=top)
            clauses += a.clauses
            top = max(top, a.nv)
    with Solver(name="cadical195", bootstrap_with=clauses) as sat:
        for steps in range(limit):
            if not sat.solve():
                return False, steps
            m = set(sat.get_model())
            ans = {i: sum(1 << k for k, b in enumerate(bits[i]) if b in m) for i in sites}
            a, seen = fill(ans, range(1, 64))
            if a:
                return (ans, a), steps
            assert len({u for u in range(1, 64) if any(u & ans[i] == u for i in seen)}) < 2 * len(
                seen
            ) - int(23 in seen)
            sat.add_clause([b for i in seen for b in bits[i] if b not in m])
        return None, steps


def full(patterns, limit):
    choices = options(patterns)
    kept = []
    undecided = []
    runs = []
    for ix, (n, m, g, e, k, s) in enumerate(choices):
        P = list(map(tuple, patterns[k])) + [s]
        ans, t = solve_exact(P, limit)
        if ans:
            kept.append((ix, P, ans))
        if ans is None:
            undecided.append(ix)
        runs.append(t)
        if ix % 60 == 0:
            print(ix, "survivors", len(kept), len(undecided), max(runs), sum(runs), flush=True)
    return kept, undecided, runs
