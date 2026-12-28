"""Replay the initial 18-qubit placement using python-sat 1.9.dev15."""

import json
from itertools import combinations
from math import dist
from pathlib import Path

from pysat.formula import IDPool
from pysat.solvers import Solver

ROOT = Path(__file__).resolve().parents[1]


def solve(x, points, labels):
    far = [[j for j, q in enumerate(points) if dist(p, q) > 3.0001] for p in points]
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
        solver.conf_budget(6000)
        if not solver.solve_limited():
            raise RuntimeError("No solution in the recorded budget. Check solver version.")
        values = set(solver.get_model())
    return [sum(1 << k for k, literal in enumerate(row) if literal in values) for row in bits]


if __name__ == "__main__":
    seed = json.loads((ROOT / "data/initial.json").read_bytes())
    result = solve(seed["x"], seed["coordinates"], seed["sat_order"])
    if result != seed["z"]:
        raise RuntimeError("Different Z list. Search order can vary between solver versions.")
    print("Recovered the initial SAT assignment.")
