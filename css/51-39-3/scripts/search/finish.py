from mixed import run, restart


def finish(pool, previous):
    return run(restart(pool, previous, 2), 682, 17000, 1450)
