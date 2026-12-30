

def promising(pool, ranked):
    key = lambda o: (o["stream"], o["sample"], o["word"], tuple(tuple(v) for v in o["switches"]))
    src = {key(o): o for o in pool}
    order = list(dict.fromkeys(key(o) for o in ranked))
    return [src[k] for k in order[:8]]
