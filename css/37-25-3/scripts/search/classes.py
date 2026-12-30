from itertools import combinations
from collections import Counter


def rot(v):
    return ((v & 27) << 1) | ((v & 36) >> 2)


def triples():
    return {i for i in range(1, 64) if i.bit_count() == 3}


def enumerate_sets():
    T = triples()
    low = {i for i in range(1, 64) if i.bit_count() < 3}
    hist = Counter()
    chosen = []
    for omitted in combinations(sorted(T), 4):
        if not all(sum((v >> i) & 1 for v in omitted) == 2 for i in range(6)):
            continue
        A = (T - set(omitted)) | low
        n = sum((x ^ y) in A for x, y in combinations(A, 2)) // 3
        hist[n] += 1
        if n == 137 and all(rot(v) in A for v in A):
            reps = sorted(v for v in (A - low) if v < rot(v) and v < rot(rot(v)))
            chosen.append((omitted, reps, sorted(v for v in A if v == rot(v))))
    return hist, chosen
