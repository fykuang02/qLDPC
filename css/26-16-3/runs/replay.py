"""Reproduce the two planar refinements from the supplied starting layouts."""
from pathlib import Path
from tempfile import TemporaryDirectory
import json

import search
import numpy as np

HERE = Path(__file__).resolve().parent


def replay(name, seed, rounds, target):
    doc = json.loads((HERE.parent / "data" / f"{name}.json").read_text(encoding="utf-8"))
    geo = search.Geometry(26, doc["checks"])
    start = np.loadtxt(HERE / f"{name}-start.csv", delimiter=",")
    with TemporaryDirectory() as tmp:
        search.HERE = Path(tmp)
        geo.search(start, "sites", seed=seed, steps=rounds, target=target, stop=3.75)
        sites = np.loadtxt(search.HERE / "sites.csv", delimiter=",")
    if name == "official":
        p = geo.polish(sites)
        coords = np.round(p * (1.000002 / geo.measure(p)[0]), 12)
    else:
        coords = np.round(sites * 1.000002, 9)
    saved = np.asarray(doc["locality"]["coordinates"])
    print(name, "max absolute coordinate difference", abs(saved - coords).max())
    if not np.allclose(saved, coords, rtol=0, atol=2e-9):
        raise RuntimeError("The numerical search followed a different path. Check the versions in docs/reproduce.md.")


if __name__ == "__main__":
    replay("official", 318, 1608, 3.739)
    replay("alternate", 169, 3193, 3.855)
