from improve import shortlist, rank
from mixed import run, restart


def extend(records, mixed):
    starts = shortlist(records)
    alt = restart(starts, sorted(mixed, key=rank), 4)
    return run(alt, 682, 1250, 155)
