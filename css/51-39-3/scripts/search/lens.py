

def norm(x, y):
    return x * x + x * y + y * y


def dist(p, q):
    return norm(p[0] - q[0], p[1] - q[1])
