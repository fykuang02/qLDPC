"""Rebuild the two check matrices. Optionally replay the layout and both solver checks."""
import argparse
import csv
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"


def rows(columns):
    return [[j for j, label in enumerate(columns) if (label >> bit) & 1]
            for bit in range(5)]


def points(name):
    with (DATA / name).open(encoding="utf-8", newline="") as source:
        return [list(map(float, item)) for item in csv.reader(source)]


def rebuild():
    spec = json.loads((DATA / "labels.json").read_text(encoding="utf-8"))
    x = [v for v in range(1, 32) if v.bit_count() <= 3] + [30, 29, 27]
    z = x.copy()
    for a, b in spec["swaps"]:
        i, j = x.index(a), x.index(b)
        z[i], z[j] = z[j], z[i]
    if (x, z) != (spec["x"], spec["z"]):
        raise ValueError("Column labels differ from the construction")
    doc = json.loads((DATA / "candidate.json").read_text(encoding="utf-8"))
    if doc["checks"] != {"X": rows(x), "Z": rows(z)}:
        raise ValueError("Check supports differ from the reconstructed matrices")
    if points("coordinates.csv") != doc["locality"]["coordinates"]:
        raise ValueError("Coordinate order differs from the candidate")
    print("Both check matrices and all 28 coordinate pairs match.")
    return doc


def layout(doc):
    import numpy as np
    from scipy.optimize import minimize
    p = np.array(points("labels.csv"))
    n = len(p)
    active = np.zeros((n, n), dtype=bool)
    for checks in doc["checks"].values():
        for row in checks:
            active[np.ix_(row, row)] = True
    a, b = np.triu_indices(n, 1)
    selected = active[a, b]

    def lengths(q):
        return np.linalg.norm(q[a] - q[b], axis=1)

    def margins(v):
        q = v[:-1].reshape(n, 2)
        dr = q[a] - q[b]
        d = np.einsum("ij,ij->i", dr, dr)
        return np.r_[d - 1, v[-1] - d[selected]]

    def derivative(v):
        q = v[:-1].reshape(n, 2)
        d = 2 * (q[a] - q[b])
        J = np.zeros((len(a), 2 * n + 1))
        ix = np.arange(len(a))
        for dim in (0, 1):
            J[ix, 2 * a + dim] = d[:, dim]
            J[ix, 2 * b + dim] = -d[:, dim]
        upper = -J[selected]
        upper[:, -1] = 1
        return np.vstack((J, upper))

    start = np.r_[p.ravel(), max(lengths(p)[selected])**2]
    grad = np.eye(2 * n + 1)[-1]
    res = minimize(lambda v: v[-1], start, jac=lambda v: grad, method="SLSQP",
                   constraints=[dict(type="ineq", fun=margins, jac=derivative)],
                   options={"ftol": 5e-12, "maxiter": 160})
    if not res.success:
        raise RuntimeError(res.message)
    q = res.x[:-1].reshape(n, 2)
    final = np.round(q * (1.000002 / lengths(q).min()), 12)
    delta = np.max(np.abs(final - np.array(doc["locality"]["coordinates"])))
    print(f"Layout replay, max coordinate change {delta:.3g}")
    if delta > 1e-6:
        raise ValueError("Layout differs by more than one millionth of a unit")


def official(doc, challenge):
    sys.path[:0] = [str(challenge.resolve() / item) for item in ("research/kit", "verify", "site")]
    import certify
    import qldpc_verify as q
    import sat_certify
    from site_rules import geo_score
    for solver in (certify, sat_certify):
        result = solver.certify(doc, tlim=120)
        if not result["d_exact"] or any(result["sides"][s]["value"] != 3 for s in ("X", "Z")):
            raise RuntimeError(f"{solver.__name__} did not certify both distances")
        print(result["solver"], "d_X = d_Z = 3")
        verified = q.verify(doc, cert=result)
        if not verified["ok"]:
            raise RuntimeError("The official verifier rejected the candidate")
    loc = verified["computed"]["locality_class"]
    score, radius, layers = geo_score(doc, 28, 18, 3, loc)
    _, _, spacing = q.layout_measures(doc["locality"]["coordinates"], q.generator_supports(doc))
    print(f"{loc}, layers={layers}, r={radius:.12f}, spacing={spacing:.12f}, g={score:.12f}")
    if loc != "local-2d-single":
        raise RuntimeError("The single-layer locality class was not confirmed")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--layout", action="store_true", help="replay the final SLSQP refinement")
    parser.add_argument("--challenge", type=Path, help="path to an existing QEC Challenge checkout")
    args = parser.parse_args()
    candidate = rebuild()
    if args.layout:
        layout(candidate)
    if args.challenge:
        submitted = json.loads((ROOT / "evidence/submission.json").read_bytes())
        assert submitted["checks"] == candidate["checks"]
        official(submitted, args.challenge)
