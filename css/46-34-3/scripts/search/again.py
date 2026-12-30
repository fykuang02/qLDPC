from exchange import explore


def again(rows):
    results = []
    seen = set()
    for o in rows:
        if tuple(o["z"]) in seen:
            continue
        seen.add(tuple(o["z"]))
        a, b, c = explore(o, 3000)
        for q in (a, b):
            q["after"] = q.pop("switches")
            q["after_budget"] = q.pop("search_budget")
            q["switches"] = o["switches"]
            q["search_budget"] = o["search_budget"]
            results.append(q)
        print(len(seen), c, a["b2"], a["l4"], len(a["after"]), flush=True)
        if len(seen) == 12:
            break
    return sorted(results, key=lambda o: (-o["b2"], o["l4"]))
