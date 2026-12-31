from mixed import run, restart


def rank(o):
    return -o["b2"], o["l4"], o["stream"], o["sample"], o["word"]


def shortlist(records):
    good = [a for a in records if a["l3"] == 682]
    seen = set()
    result = []
    for a in sorted(good, key=rank) + sorted(good, key=lambda o: o["l4"]):
        key = (a["stream"], a["sample"], a["b2"] if len(result) < 10 else 0)
        if key in seen:
            continue
        seen.add(key)
        result.append(a)
        if len(result) == 16:
            break
    return result


def improve(records):
    starts = shortlist(records)
    stage = run(starts, 682, 22, 5)
    print("round one", [(a["b2"], a["l4"]) for a in stage[:5]], flush=True)
    stage2 = run(restart(starts, stage, 5), 682, 200, 38)
    print("round two", [(a["b2"], a["l4"]) for a in stage2[:5]], flush=True)
    return stage + stage2
