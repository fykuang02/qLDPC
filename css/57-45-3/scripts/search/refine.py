from mixed import run, restart


def improve(pool, short):
    best = run(restart(pool, short, 3), 960, 15500, 960)
    return sorted(short + best, key=lambda a: (-a["b2"], a["l4"], len(a["mixed"]), a["word"]))
