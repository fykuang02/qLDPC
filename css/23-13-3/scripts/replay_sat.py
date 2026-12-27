"""Replay the SAT step that supplied the selected Z labels (python-sat 1.9.dev15).

The input coordinates are the X-only starting placement. The 4.12 cutoff
was used to generate a candidate, before joint geometric optimization.
"""
import json
from itertools import combinations
from math import dist
from pathlib import Path

from pysat.formula import IDPool
from pysat.solvers import Solver

ROOT = Path(__file__).resolve().parents[1]


def solve(x, points):
    labels = [1, 2, 3, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 19, 20, 21, 22, 24, 25, 26, 15]
    far = [[j for j, q in enumerate(points) if dist(p, q) > 4.12] for p in points]
    pool = IDPool()
    sites = range(len(x))
    bits = [[pool.id(("b", i, k)) for k in range(5)] for i in sites]
    clauses = []

    def one(variables):
        clauses.append(list(variables))
        clauses.extend([[-a, -b] for a, b in combinations(variables, 2)])

    def parity(variables):
        a = variables[0]
        for b in variables[1:]:
            c = pool.id()
            clauses.extend([[-a, -b, -c], [a, b, -c], [-a, b, c], [a, -b, c]])
            a = c
        return a

    by_label = {t: [] for t in labels}
    for i in sites:
        options = []
        for t in labels:
            if sum((t & u) == 0 for u in labels) < len(far[i]):
                continue
            v = pool.id(("y", i, t))
            options.append(v)
            by_label[t].append(v)
            for k in range(5):
                clauses.append([-v, bits[i][k] if t >> k & 1 else -bits[i][k]])
        one(options)
    for variables in by_label.values():
        one(variables)
    for i in sites:
        for j in far[i]:
            if j > i:
                for k in range(5):
                    clauses.append([-bits[i][k], -bits[j][k]])

    # A Z bit has even parity on every X support.
    for k in range(5):
        for bit in range(5):
            clauses.append([-parity([bits[i][k] for i in sites if x[i] >> bit & 1])])
    for i, j, k in combinations(sites, 3):
        if x[i] ^ x[j] ^ x[k] == 0:
            clauses.append([parity([bits[i][m], bits[j][m], bits[k][m]]) for m in range(5)])

    with Solver(name="cadical195", bootstrap_with=clauses) as solver:
        solver.conf_budget(3300)
        if not solver.solve_limited():
            raise RuntimeError("No solution in the recorded budget. Check solver version.")
        values = set(solver.get_model())
    return [sum(1 << k for k, literal in enumerate(row) if literal in values) for row in bits]


if __name__ == "__main__":
    doc = json.loads((ROOT / "data/selected.json").read_bytes())
    seed = json.loads((ROOT / "data/x-placement.json").read_bytes())
    result = solve(doc["x"], seed["coordinates"])
    print(result)
    if result != doc["z"]:
        raise RuntimeError("Different Z list. SAT search order can vary between versions.")
    print("Recovered the archived Z assignment before lattice fitting.")
