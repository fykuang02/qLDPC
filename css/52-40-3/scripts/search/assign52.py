from extend import assign
from patches import patches


def configs():
    R = patches()
    for k in range(8):
        s = -1
        P = R[k][-1]
        L = [assign(P, s, i, 22000, 19) for i in (0, 1, 2)]
        print(k, s, [bool(v) for v in L], flush=True)
        if all(L):
            yield (P, L, k, s)
