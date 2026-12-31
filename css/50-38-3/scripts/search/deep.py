

def top(pool, ranked):
    seeds = {(o["stream"], o["sample"], o["word"]): o for o in pool}
    order = list(dict.fromkeys((o["stream"], o["sample"], o["word"]) for o in ranked))
    return [seeds[k] for k in order[:16]]
