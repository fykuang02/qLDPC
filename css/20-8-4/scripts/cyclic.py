"""Cyclic reference codes on four column orbits of lengths 6, 6, 6 and 2."""


def cyclic(a):
    def rot(v, i):
        return sum(1 << ((j + i) % 6) for j in v)

    def block(v, t=0, n=6):
        return [rot(v, j + t) for j in range(n)]

    u = [0]
    b = [0, 1, 2]
    c = [0, 1, 3]
    d = [0, 2, 4]
    return block(u) + block(b) + block(c) + block(d, 0, 2), block(u) + block(b, a) + block(
        c, 3
    ) + block(d, a + 1, 2)
