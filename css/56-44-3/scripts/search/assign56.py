from extend import assign
from patches import patches
from lens import dist


def configs():
    R = patches()

    def score(k):
        P = R[k][-1]
        return sum(dist(p, q) > 19 for p in P for q in P), R[k][1], k

    for k in sorted(range(len(R)), key=score)[:16]:
        P = R[k][-1]
        s = -1
        L = [assign(P, s, i, 36000, 19) for i in range(3)]
        print(k, s, score(k), [bool(v) for v in L], flush=True)
        if all(L):
            yield (P, L, k, s)
