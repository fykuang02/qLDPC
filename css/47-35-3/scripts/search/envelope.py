from lens import lenses, candidates
from lattice import canonical
from cuts import full


def patterns(b):
    found = set()
    for p, q, d, pts, _ in lenses(b):
        _, groups = candidates(p, q, d, pts, b)
        found.update(canonical(P) for P in groups)
    return sorted(found)


def run():
    P = patterns(13)
    print(len(P), flush=True)
    kept, undecided, runs = full(P, 3000)
    print("result", len(runs), len(kept), len(undecided), max(runs), sum(runs), flush=True)
    return P, kept, undecided, runs
