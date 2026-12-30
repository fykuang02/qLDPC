"""Complete support masks to distinct label assignments by augmenting paths."""



def fill(ans, S):
    m = {int(i): t for i, t in ans.items()}
    slots = [i for i in m for k in range(1 if i == 23 else 2)]
    allowed = {i: [u for u in S if u & t == u] for i, t in m.items()}
    matching = {}

    def place(j, seen):
        i = slots[j]
        if i in seen:
            return False
        seen.add(i)
        for u in allowed[i]:
            if u not in matching or place(matching[u], seen):
                matching[u] = j
                return True
        return False

    for j in sorted(range(len(slots)), key=lambda j: len(allowed[slots[j]])):
        seen = set()
        if not place(j, seen):
            return None, seen
    result = {i: [] for i in m}
    for u, j in matching.items():
        result[slots[j]].append(u)
    return result, None
