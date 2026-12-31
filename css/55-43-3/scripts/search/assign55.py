from extend import assign
from patches import patches
from lens import dist


def configs():
    R = patches()

    def score(k):
        P = R[k][-1]
        return sum(dist(p, q) > 19 for p in P for q in P), R[k][1], k

    for k in sorted(range(len(R)), key=score)[:13]:
        P = R[k][-1]
        s = max(range(len(P)), key=lambda i: sum(dist(P[i], q) > 19 for q in P))
        L = [assign(P, s, i, 32000, 19) for i in range(3)]
        print(k, s, score(k), [bool(v) for v in L], flush=True)
        if all(L):
            yield (P, L, k, s)
