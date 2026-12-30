

def norm(x, y):
    return x * x + x * y + y * y


def dist(p, q):
    return norm(p[0] - q[0], p[1] - q[1])


def lenses(bound=13):
    p = (0, 0)
    for i in range(8):
        for j in range(i + 1):
            q = (i, j)
            d = norm(i, j)
            if d == 0 or d > 4 * bound:
                continue
            pts = [
                (a, b)
                for a in range(-9, 10)
                for b in range(-9, 10)
                if max(norm(a, b), norm(a - i, b - j)) <= d and (a, b) not in (p, q)
            ]
            close = [v for v in pts if max(dist(v, p), dist(v, q)) <= bound]
            if len(pts) >= 22 and len(close) >= 10:
                yield p, q, d, pts, close


def candidates(p, q, d, pts, bound=13, limit=1500000):
    P = [p, q] + sorted(
        pts, key=lambda a: (min(dist(p, a), dist(q, a)), max(dist(p, a), dist(q, a)), a)
    )
    N = len(P)
    far = [sum(1 << j for j, b in enumerate(P) if dist(a, b) > bound) for a in P]
    close = [sum(1 << j for j, b in enumerate(P) if dist(a, b) <= d) for a in P]
    edges = [[far[i] & far[j] for j in range(N)] for i in range(N)]
    visits = 0
    out = []

    def expand(chosen, L, B, need):
        nonlocal visits
        visits += 1
        if visits > limit:
            raise ValueError((q, visits, len(out)))
        if need == 0:
            out.append([P[i] for i in L])
            return
        while B.bit_count() >= need:
            # Each chosen site permits at most seven distant sites.
            for i in L:
                t = 7 - (chosen & far[i]).bit_count()
                if (B & ~far[i]).bit_count() + t < need:
                    return
                if t == 0:
                    B &= ~far[i]
            t1 = 7 - (chosen & far[0]).bit_count()
            t2 = 7 - (chosen & far[1]).bit_count()
            if (B & ~(far[0] | far[1])).bit_count() + t1 + t2 < need:
                return
            if B.bit_count() < need:
                break
            b = B & -B
            i = b.bit_length() - 1
            B ^= b
            around = far[i] & chosen
            if around.bit_count() > 7:
                continue
            if any((edges[i][j] & chosen).bit_count() > 3 for j in L):
                continue
            if around.bit_count() >= 2:
                w = around
                ok = True
                while w and ok:
                    r = w & -w
                    w ^= r
                    j = r.bit_length() - 1
                    z = w
                    while z:
                        u = z & -z
                        z ^= u
                        if (edges[j][u.bit_length() - 1] & chosen).bit_count() >= 3:
                            ok = False
                            break
                if not ok:
                    continue
            expand(chosen | b, L + [i], B & close[i], need - 1)

    expand(3, [0, 1], (1 << N) - 4, 22)
    return visits, out
