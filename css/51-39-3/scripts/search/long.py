from mixed import run, restart


def more(pool, legal):
    return run(restart(pool, legal, 3), 682, 7500, 750)
