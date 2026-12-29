"""Reconstruct the five 24-qubit designs and check all stored coordinates.

Full mode repeats the seven sampled batches. In both modes, regenerate the
three rounds of pair exchanges and replay just the five archived placements.
"""

from pathlib import Path
import argparse
import json
import numpy as np
from pairings import orders, seed_labels
from placement import place, reselect
from continuous import refine

DATA = Path(__file__).resolve().parents[2] / "data"


def verify(name, x, z, seed, kind):
    doc = json.loads((DATA / f"{name}.json").read_bytes())
    obj = place(x, z, seed, kind)
    if name in ("connected", "selected"):
        score, obj = reselect(obj)
        assert score == (
            (120, 51, 11, -144, 16) if name == "connected" else (120, 47, 11, -145, 16)
        )
    for field in ("seed", "x", "z"):
        assert obj[field] == doc[field], (name, field)
    if name == "compact":
        assert obj["indices"] == doc["starting_indices"]
        _, coords = refine(obj)
        # Small variations in SLSQP across builds are possible.
        np.testing.assert_allclose(coords, doc["coordinates"], rtol=0, atol=1e-6)
    else:
        assert obj["indices"] == doc["indices"]
        angle = 1565786 if name == "selected" else 0
        assert doc["rotation_index"] == angle
        a = angle * np.pi / 4000000
        base = np.array([[0.5, np.sqrt(3) / 2], [1.0, 0.0]])
        rotation = np.array([[np.cos(a), np.sin(a)], [-np.sin(a), np.cos(a)]])
        coords = np.asarray(obj["indices"]) @ base @ rotation
        np.testing.assert_allclose(coords, doc["coordinates"], rtol=0, atol=1e-14)
    print(f"{name} matches, seed={seed}, profile={kind}", flush=True)


def main():
    if not __debug__:
        raise RuntimeError("Keep assertions enabled.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--full", action="store_true", help="regenerate all seven batches before replay"
    )
    args = parser.parse_args()
    x = seed_labels()
    first, one, ranked = orders(args.full)
    verify("initial", x, first, 244006, "soft")
    verify("paired", x, one[0], 244020, "soft")
    verify("compact", x, ranked[228][2], 245028, "tight")
    verify("connected", x, ranked[2][2], 243002, "relax")
    verify("selected", x, ranked[49][2], 244089, "soft")


if __name__ == "__main__":
    main()
