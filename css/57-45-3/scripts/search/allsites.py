from extend import assign
from patches import patches
from lens import dist


def configs():
    R = patches()

    def score(k):
        P = R[k][-1]
        return sum(dist(p, q) > 19 for p in P for q in P), R[k][1], k

    for k in sorted(range(len(R)), key=score):
        P = R[k][-1]
        for s in sorted(range(29), key=lambda i: -sum(dist(P[i], p) > 19 for p in P)):
            L = [assign(P, s, 0, 85000, 19)]
            if L[0]:
                L.extend(assign(P, s, i, 85000, 19) or L[0] for i in (1, 2))
            assert L[0] is not None
            if L[0]:
                print("found", k, s, flush=True)
            if all(L):
                yield (P, L, k, s)
                break


def choices():
    from itertools import islice

    return list(islice(configs(), 3))
