from join import generate
import numpy as np
from collections import Counter


def pool():
    a = []
    totals = []
    for k in [6, 5, 4, 3, 2]:
        v = generate(12000, 200804 + k, k)
        totals.append(len(v))
        print("Matched", k, len(v), Counter(v[:, 3].tolist()), flush=True)
        a.extend(v[v[:, 3] == 0])
    assert totals == [1608, 1488, 1371, 1406, 1311]
    return np.asarray(a)
