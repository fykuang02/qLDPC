from mixed import run, restart


def progress(pool):
    stage = run(pool, 858, 24, 6)
    b = run(restart(pool, stage, 12), 858, 320, 68)
    c = run(restart(pool, b, 4), 858, 2100, 220)
    d = run(restart(pool, c, 2), 858, 11000, 660)
    return sorted(stage + b + c + d, key=lambda a: (-a["b2"], a["l4"], len(a["mixed"]), a["word"]))
