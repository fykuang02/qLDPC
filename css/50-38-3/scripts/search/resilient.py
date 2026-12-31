"""Check whether the selected matrix admits a 2-edge-connected placement on each patch."""

from shapes import shape, dist, PATCH_IDS
from pysat.card import CardEnc
from pysat.solvers import Solver
from itertools import combinations
from pathlib import Path
import json


def solve(x, z, h, cap=20000):
    P = shape(h)
    at = lambda i, j: 1 + 50 * i + j
    bit = lambda i, j: 1251 + 12 * i + j
    high = 1550
    L = [a | (b << 6) for a, b in zip(x, z)]
    choices = {v: sum(not (a & v) for a in L) for v in L}
    clauses = []
    for i, p in enumerate(P):
        m = 2 * sum(dist(p, q) > 16 for q in P)
        adj = [j for j, q in enumerate(P) if dist(p, q) == 1]
        hi = 6 - m.bit_length()
        for j, v in enumerate(L):
            if choices[v] < m or (v & 63).bit_count() > hi or (v >> 6).bit_count() > hi:
                clauses.append([-at(i, j)])
        c = CardEnc.equals(lits=[at(i, j) for j in range(50)], bound=2, top_id=high, encoding=1)
        high = c.nv
        clauses.extend(c.clauses)
        for r in range(12):
            members = [at(i, j) for j, v in enumerate(L) if v >> r & 1]
            clauses.extend([-u, bit(i, r)] for u in members)
            clauses.append([-bit(i, r)] + members)
            for t in adj:
                clauses.append([-bit(i, r)] + [bit(j, r) for j in adj if j != t])
        for r in [0, 6]:
            for group in combinations(range(r, r + 6), hi + 1):
                clauses.append([-bit(i, j) for j in group])
        for k in range(i):
            if dist(p, P[k]) > 16:
                clauses.extend([-bit(i, r), -bit(k, r)] for r in range(12))
    for j in range(50):
        c = CardEnc.equals(lits=[at(i, j) for i in range(25)], bound=1, top_id=high, encoding=1)
        high = c.nv
        clauses.extend(c.clauses)
    with Solver(name="cadical195", bootstrap_with=clauses) as sat:
        sat.conf_budget(cap)
        ok = sat.solve_limited()
        if not ok:
            return ok
        model = set(sat.get_model())
        return [list(next(p for i, p in enumerate(P) if at(i, j) in model)) for j in range(50)]


def screen(x, z):
    for h, k in enumerate(PATCH_IDS):
        Q = solve(x, z, h)
        print("patch", k, Q if not Q else "found", flush=True)
        yield Q


if __name__ == "__main__":
    F = Path(__file__).resolve().parents[2]
    obj = json.loads((F / "data/selected.json").read_bytes())
    assert __debug__
    results = list(screen(obj["x"], obj["z"]))
    assert len(results) == 9 and all(q is False for q in results)
    print("No placement satisfied all necessary degree-two constraints on these nine patches.")
