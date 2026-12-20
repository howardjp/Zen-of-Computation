def duplicate_with_count(values):
    seen = []
    comparisons = 0
    for value in values:
        for previous in seen:
            comparisons += 1
            if value == previous:
                return True, comparisons
        seen.append(value)
    return False, comparisons


def duplicate_with_set(values):
    seen = set()
    for value in values:
        if value in seen:
            return True
        seen.add(value)
    return False


cases = [[], [7], [4, 7, 4], [8, 8, 8], [1, 2, 3]]
for values in cases:
    result, comparisons = duplicate_with_count(values)
    assert result == duplicate_with_set(values)

assert duplicate_with_count([4, 7, 4]) == (True, 2)
assert duplicate_with_count([8, 8, 8]) == (True, 1)

for n in (0, 1, 10, 100, 1000):
    values = list(range(n))
    result, comparisons = duplicate_with_count(values)
    assert not result
    assert not duplicate_with_set(values)
    assert comparisons == n * (n - 1) // 2
    print(f"{n:>4} distinct values: {comparisons:>7,} comparisons")
