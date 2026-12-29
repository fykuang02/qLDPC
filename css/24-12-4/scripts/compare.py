"""Pass the two CSS files 24-12-4.json and 24-12-4-b.json from QEC Challenge, in that order."""

import argparse
import json
from itertools import combinations
from pathlib import Path


def profile(path):
    d = json.loads(path.read_bytes())
    assert (d["code_type"], d["n"], d["k"], d["distance"]["d"]) == ("CSS", 24, 12, 4)
    x, z = map(d["checks"].get, ("X", "Z"))
    assert all(len(set(a) & set(b)) % 2 == 0 for a in x for b in z)

    def analyze(rows):
        span = {0}
        for row in rows:
            bitset = sum(1 << i for i in row)
            span |= {v ^ bitset for v in span}
        assert len(span) == 64 and min(v.bit_count() for v in span if v) > 4
        cols = [sum(1 << j for j, r in enumerate(rows) if i in r) for i in range(24)]
        assert len(set(cols)) == 24 and 0 not in cols
        assert all(a ^ b ^ c for a, b, c in combinations(cols, 3))
        return {
            q
            for q in combinations(range(24), 4)
            if not (cols[q[0]] ^ cols[q[1]] ^ cols[q[2]] ^ cols[q[3]])
        }

    a, b = analyze(x), analyze(z)
    return len(a), len(b), len(a & b), len(a) + len(b) + len(a & b)


def main():
    if not __debug__:
        raise RuntimeError("Keep assertions enabled.")
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("entries", type=Path, nargs=2)
    paths = ap.parse_args().entries + [
        Path(__file__).resolve().parents[1] / "evidence/submission.json"
    ]
    for path, expected in zip(
        paths, [(378, 378, 42, 798), (366, 366, 39, 771), (366, 366, 0, 732)]
    ):
        vals = profile(path)
        assert vals == expected
        print(path.name, "Qx Qz I L4", *vals)


if __name__ == "__main__":
    main()
