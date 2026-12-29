"""Recover all five archived designs from the block search and fixed placement seeds."""

import json
from pathlib import Path

import numpy as np

import blocks
from placement import place
from bridges import improve
from fit import fit

DATA = Path(__file__).resolve().parents[2] / "data"
BASIS = np.array([[784910, 619610], [-144143, 989557]])


def check(name, obj):
    expected = json.loads((DATA / (name + ".json")).read_bytes())
    actual = {k: obj[k] for k in ("x", "z", "seed", "layers")}
    if name == "compact":
        actual["starting_indices"] = obj["indices"]
        # SLSQP's last digits can vary with BLAS and SciPy versions.
        xy = fit(obj)
        np.testing.assert_allclose(xy, expected.pop("coordinates"), atol=1e-6, rtol=0)
    else:
        actual["indices"] = obj["indices"]
        actual["coordinates"] = (np.array(obj["indices"]) @ BASIS / 10**6).tolist()
    if name == "selected":
        actual["swaps"] = [list(t) for t in obj["swaps"]]
    assert actual == expected, (name, [k for k in expected if expected[k] != actual.get(k)])
    print(name, "reproduced", flush=True)


def main():
    x = blocks.X
    first, orders = blocks.run()
    check("initial", place(x, first, 265001, 2, 9))
    key, connected = improve(place(x, orders[1], 261007, 2, 7))
    assert key == (140, 10, 4, -162), key
    check("connected", connected)
    check("compact", place(x, orders[0], 263000, 2, 4))
    key, robust = improve(place(x, orders[5], 261017, 2, 7))
    assert key == (140, 0, 0, -181), key
    check("robust", robust)
    key, selected = improve(robust, 30)
    assert key == (140, 0, 0, -236), key
    check("selected", selected)


if __name__ == "__main__":
    main()
