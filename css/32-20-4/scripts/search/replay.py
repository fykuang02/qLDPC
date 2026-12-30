"""Recreate the archived placements, row bases and coordinate choices."""

from pathlib import Path
import json
import numpy as np
from algebra import family, profile
from anneal import design, prepare
from polish import polish
from fit import fit
from grid import search

ROOT = Path(__file__).resolve().parents[2]


def main():
    if not __debug__:
        raise RuntimeError("Keep assertions enabled.")
    powers = {}
    for k in range(1, 31):
        x, z = family(k)
        if all(
            sum((a >> i & 1) * (b >> j & 1) for a, b in zip(x, z)) % 2 == 0
            for i in range(6)
            for j in range(6)
        ):
            powers[k] = profile(x, z)[0]
    assert len(powers) == 25 and list(powers.values()).count(0) == 20
    print("Commuting powers and common four-sets", powers)
    tables = [prepare(h) for h in (0, 1)]

    def read(name):
        return json.loads((ROOT / "data" / (name + ".json")).read_bytes())

    bases = search(np.array(read("selected")["indices"]), 10**6)
    for name in ("initial", "cubic", "quintic", "compact", "precision", "selected"):
        expected = read(name)
        h = expected["shape"]
        obj = design(
            expected["exponent"],
            h,
            expected["seed"],
            expected["steps"],
            expected["penalty"],
            tables[h],
        )
        if "moves" in expected:
            obj = polish(obj, tables[h][0])
            assert obj["moves"] == expected["moves"]
        for key in ("x", "z", "indices", "basis"):
            assert obj[key] == expected[key], (name, key)
        if name == "compact":
            np.testing.assert_allclose(fit(obj), expected["coordinates"], atol=1e-6, rtol=0)
        else:
            mat = bases[0 if name == "precision" else 2][1]
            assert mat == expected["basis_millionths"]
            assert (np.array(obj["indices"]) @ np.array(mat) / 1e6).tolist() == expected[
                "coordinates"
            ]
        print(name, "replayed from seed", obj["seed"])


if __name__ == "__main__":
    main()
