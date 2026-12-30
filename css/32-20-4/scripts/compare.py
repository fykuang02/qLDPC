"""Compare the existing unrestricted CSS entry supplied as the first argument."""

import json
import sys
from math import log2
from pathlib import Path
from search.algebra import bits, from_doc, profile


def intersection_dimension(x, z):
    """A simultaneous column permutation or a swap of the two sides preserves this dimension."""
    shared = set(bits(x)) & set(bits(z))
    dimension = int(log2(len(shared)))
    assert 2**dimension == len(shared)
    return dimension


def main():
    if not __debug__:
        raise RuntimeError("Keep assertions enabled.")
    peer = Path(sys.argv[1])
    here = Path(__file__).resolve().parents[1] / "evidence/submission.json"
    for p, want in [
        (peer, (2, 280, 3324, 2760, 3840, 177888)),
        (here, (1, 0, 3534, 2480, 4960, 183024)),
    ]:
        d = json.loads(p.read_bytes())
        assert (d["n"], d["k"], d["code_type"]) == (32, 20, "CSS")
        x, z = from_doc(d)
        i, b, _, logical = profile(x, z)
        result = (intersection_dimension(x, z), i, b, *logical[4:7])
        assert result == want
        print(p.name, "intersection dimension, I, B2, L4, L5, L6", result)


if __name__ == "__main__":
    main()
