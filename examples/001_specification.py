def choose_route(routes):
    candidates = []
    for name, distance, usable in routes:
        if usable:
            candidates.append((distance, name))
    if not candidates:
        return None
    return min(candidates)[1]


routes = [
    ("river", 800, True),
    ("hill", 500, False),
    ("garden", 800, True),
    ("market", 1200, True),
]
original = routes.copy()

assert choose_route(routes) == "garden"
assert choose_route(list(reversed(routes))) == "garden"
assert choose_route([]) is None
assert choose_route([("hill", 500, False)]) is None
assert choose_route([("gate", 0, True)]) == "gate"
assert routes == original

print(choose_route(routes))
