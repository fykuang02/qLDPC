from mixed import run, restart


def progress(pool):
    stage = run(pool, 682, 24, 6)
    b = run(restart(pool, stage, 12), 682, 320, 68)
    c = run(restart(pool, b, 4), 682, 2100, 220)
    return sorted(stage + b + c, key=lambda a: (-a["b2"], a["l4"], len(a["mixed"]), a["word"]))
