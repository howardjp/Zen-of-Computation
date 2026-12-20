import math
import sys
from decimal import Decimal, localcontext
from fractions import Fraction

assert sys.float_info.radix == 2
assert sys.float_info.mant_dig == 53
assert sys.float_info.rounds == 1

stored_tenth = Fraction.from_float(0.1)
assert stored_tenth == Fraction(3602879701896397, 2**55)
assert stored_tenth != Fraction(1, 10)

total = 0.0
for _ in range(10):
    total += 0.1

assert total != 1.0
assert 0.1 + 0.2 != 0.3
# An illustrative tolerance for these small, unit-scale examples.
assert math.isclose(total, 1.0, rel_tol=0.0, abs_tol=1e-15)
assert math.isclose(0.1 + 0.2, 0.3, rel_tol=0.0, abs_tol=1e-15)
assert not math.isclose(1e-12, 0.0, rel_tol=1e-9, abs_tol=0.0)
assert math.isclose(1e-12, 0.0, rel_tol=0.0, abs_tol=2e-12)

with localcontext() as context:
    context.prec = 28
    decimal_total = Decimal("0.1") + Decimal("0.2")
    assert decimal_total == Decimal("0.3")
    assert Decimal(0.1) != Decimal("0.1")

exact_total = Fraction(1, 10) + Fraction(2, 10)
assert exact_total == Fraction(3, 10)

print("Stored tenth:", stored_tenth)
print("Ten additions:", repr(total))
print("Decimal sum:", decimal_total)
print("Rational sum:", exact_total)
