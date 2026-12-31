"""All 11 omitted-label complements with at most three occurrences per bit."""

from itertools import combinations, permutations
from collections import Counter
from math import comb


def counts(S):
    c = Counter(a ^ b for a, b in combinations(S, 2))
    return sum(c[a] for a in S) // 3, sum(v * (v - 1) // 2 for v in c.values()) // 3


def orbit(V):
    return {
        tuple(sorted(sum(1 << p[i] for i in range(6) if v >> i & 1) for v in V))
        for p in permutations(range(6))
    }


def generate():
    # Fix which unit vectors occur. Each choice has the same histogram.
    vals = sorted([v for v in range(63) if v.bit_count() >= 2], key=lambda v: (v.bit_count(), v))

    def extend(V, once, twice, full, start, units):
        n = 11 - len(V)
        if n == 0:
            yield V
            return
        for j in range(start, len(vals)):
            a = vals[j]
            if a.bit_count() * n > units:
                break
            if a & full:
                continue
            yield from extend(
                V + (a,),
                once | a,
                twice | (a & once),
                full | (a & twice),
                j + 1,
                units - a.bit_count(),
            )

    for z in (0, 1):
        for s in range(2, 7):
            start = (0,) * z + tuple(1 << j for j in range(s))
            for V in extend(start, (1 << s) - 1, 0, 0, 0, 18 - s):
                yield V, comb(6, s)


def enumerate_sets():
    hist = Counter()
    best = 999
    good = []
    for V, n in generate():
        t = 365 - sum(a ^ b ^ c == 63 for a, b, c in combinations(V, 3))
        hist[t] += n
        if t < best:
            best = t
            good = []
        if t == best:
            good.append(V)
    print("histogram", sum(hist.values()), sorted(hist.items()), flush=True)
    seen = set()
    out = []
    for V in good:
        if tuple(sorted(V)) in seen:
            continue
        B = orbit(V)
        seen.update(B)
        out.append(B)
        S = set(range(1, 64)) - {63 ^ v for v in V}
        assert len(S) == 52
        t, q = counts(S)
        assert t == best
        sym = sorted(
            {
                (sum((u >> 3 | (u & 7) << 3) == u for u in a), a)
                for a in B
                if all((v >> 3 | (v & 7) << 3) in a for v in a)
            }
        )
        print(
            "class",
            len(B),
            min(B),
            t,
            q,
            "weights",
            sorted(Counter(sum((v & i).bit_count() % 2 for v in S) for i in range(1, 64)).items()),
            "flip",
            len(sym),
            sym[:1],
            sym[-1:] if sym and sym[0][0] != sym[-1][0] else [],
            flush=True,
        )
    assert len(seen) == hist[best]
    return hist, out
