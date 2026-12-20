def quadratic_cost(n):
    return n * n


def linear_cost(n, setup=0):
    return setup + 100 * n


assert all(quadratic_cost(n) < linear_cost(n) for n in range(1, 100))
assert quadratic_cost(100) == linear_cost(100)
assert quadratic_cost(101) > linear_cost(101)
assert quadratic_cost(161) < linear_cost(161, setup=10_000)
assert quadratic_cost(162) > linear_cost(162, setup=10_000)

for n in (1, 10, 50, 100, 200, 1000):
    a = quadratic_cost(n)
    b = linear_cost(n)
    winner = "equal" if a == b else ("A" if a < b else "B")
    print(f"{n:>4} items: A={a:>9,} B={b:>9,} lower={winner}")
