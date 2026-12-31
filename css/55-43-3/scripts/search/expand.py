from mixed import run
from trials import arrange, qualitykey
from layout import table


def expand(pool):
    seeds = [pool[i] for i in (0, 1, 2, 3)]
    found = []
    for v in seeds:
        for b in run([v], 858, 9400, 1800):
            b["mixed"] = v["mixed"] + b["mixed"]
            found.append(b)
    return sorted(found + pool, key=lambda o: (-o["b2"], o["l4"], len(o["mixed"])))


def polish(pool):
    unique = []
    seen = set()
    for v in pool:
        if bytes(v["z"]) in seen:
            continue
        seen.add(bytes(v["z"]))
        unique.append(v)
        if len(unique) == 3:
            break
    found = []
    for v in unique:
        for b in run([v], 858, 11200, 3000):
            b["mixed"] = v["mixed"] + b["mixed"]
            found.append(b)
    return sorted(found + pool, key=lambda o: (-o["b2"], o["l4"], len(o["mixed"])))


def select(result):
    cache = {}
    for i, o in enumerate(result[:32]):
        h = o["shape"]
        if h not in cache:
            cache[h] = table(h)
        a = arrange(o, cache[h], 563000 + 100 * i, 12)
        t = min(a, key=qualitykey)
        print(i, o["stream"], o["sample"], o["b2"], o["l4"], t["losses"], flush=True)
        if t["losses"][0] == t["losses"][2] == 0:
            return o
    raise AssertionError("no bridge-free result")
