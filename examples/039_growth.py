from math import isqrt


def largest_inputs(budget):
    assert isinstance(budget, int) and budget >= 1
    return budget, isqrt(budget), budget.bit_length() - 1


old_budget = 2**20
new_budget = old_budget * 1024
old_sizes = largest_inputs(old_budget)
new_sizes = largest_inputs(new_budget)

assert old_sizes == (1_048_576, 1024, 20)
assert new_sizes == (1_073_741_824, 32_768, 30)

for budget in (1, 2, 3, 1000, old_budget, new_budget):
    linear, quadratic, exponential = largest_inputs(budget)
    assert linear <= budget < linear + 1
    assert quadratic**2 <= budget < (quadratic + 1)**2
    assert 2**exponential <= budget < 2 ** (exponential + 1)

for label, old_n, new_n in zip(
    ("linear", "quadratic", "exponential"), old_sizes, new_sizes
):
    print(f"{label:12} {old_n:>13,} -> {new_n:>13,}")
