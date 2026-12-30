"""Check the seven tradeoff witnesses from labels alone. Use --full for the lower bounds."""

import json
from itertools import combinations
from pathlib import Path
from spectra import profile

ROOT = Path(__file__).resolve().parents[1]


def check():
    minimum = {75: 107, 76: 104, 77: 102, 78: 98}
    rows = json.loads((ROOT / "data/tradeoffs.json").read_bytes())
    assert [row["weight"] for row in rows] == list(range(150, 157))
    for doc in rows:
        w = doc["weight"]
        X, Z = doc["x"], doc["z"]
        sets = []
        W = 0
        for side in (X, Z):
            assert len(set(side)) == len(side) == 34 and min(side) > 0 and max(side) < 64
            degree = [sum((a >> i) & 1 for a in side) for i in range(6)]
            assert max(degree) == 13
            W += sum(degree)
            triples = {
                t for t in combinations(range(34), 3) if not (side[t[0]] ^ side[t[1]] ^ side[t[2]])
            }
            assert len(triples) == minimum[sum(degree)]
            sets.append(triples)
        assert W == w and not (sets[0] & sets[1])
        A, L = profile(X, Z)
        assert not any(A[1:7]) and L[:3] == [0, 0, 0]
        assert (
            L[3]
            == doc["l3"]
            == sum(map(len, sets))
            == min(minimum[u] + minimum[w - u] for u in minimum if w - u in minimum)
        )
    sel = json.loads((ROOT / "data/selected.json").read_bytes())
    assert all(sel[key] == rows[-1][key] for key in ("x", "z"))
    print("Verified every tradeoff from 150 to 156 incidences.")


def exhaustive():
    from search.classes import enumerate_sets, deviations

    hist, _ = enumerate_sets()
    assert len(list(deviations())) == 49
    assert [(75 + k, min(h), h[min(h)], sum(h.values())) for k, h in sorted(hist.items())] == [
        (75, 107, 360, 13980),
        (76, 104, 90, 160830),
        (77, 102, 720, 668790),
        (78, 98, 20, 1045505),
    ]


if __name__ == "__main__":
    import sys

    if not __debug__:
        raise RuntimeError("Keep assertions enabled.")
    check()
    if "--full" in sys.argv:
        exhaustive()
