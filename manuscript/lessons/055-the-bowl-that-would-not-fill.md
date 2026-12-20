# The Bowl That Would Not Fill

## Koan

A novice wrote a program to record the water poured into a bowl. Each ladle held one tenth of the bowl's capacity. After each ladle, the program added one tenth to its total. It would announce that the bowl was full when the total equaled one.

After ten ladles, the program was silent.

The novice added another. Water ran across the table.

“The bowl is full,” the teacher said.

“The number is not,” said the novice.

The teacher brought a cloth and asked to see how the number was stored.

## Commentary

We can agree that ten tenths make one and still write a program that fails this test. The agreement concerns a mathematical relationship. The program has to represent the quantities and perform the additions using the numbers available to it.

A familiar example is one third. Written as a decimal, its digits repeat indefinitely. If we keep only three digits after the decimal point, we have 0.333, and adding that value three times gives 0.999. The multiplication is correct for the approximation we supplied. It is the approximation that differs from one third.

Binary arithmetic has a similar limitation, but different fractions terminate. One half, one quarter, and one eighth have short binary representations. One tenth repeats. A finite binary fraction has a denominator that is a power of two; the denominator of one tenth still contains a factor of five after reduction. More binary digits give a closer approximation, without turning that finite representation into exactly one tenth.

Python's ordinary `float` commonly uses the IEEE 754 binary64 format. The examples here assume that format and the usual rounding behavior. Under those conditions, the literal `0.1` stores the exact rational value

$$
\frac{3602879701896397}{36028797018963968}.
$$

That number is slightly greater than one tenth. Python usually displays it as `0.1` because that short decimal identifies the stored value when read back. The display does not show every digit of its exact decimal expansion.[^zc055-python]

Representing an input is only the first opportunity for rounding. An arithmetic result may also lie between representable values and have to be rounded before it is stored. The accumulated result therefore depends on the operations performed as well as the initial representations. Goldberg's account of floating-point arithmetic develops these distinctions in detail.[^zc055-goldberg]

## Demonstration

On the assumed platform, `0.1 + 0.2` gives `0.30000000000000004`. The literal `0.3` corresponds to a nearby stored value, and the equality comparison is false. Both numbers are very close to three tenths, but they are different machine values.

The novice's sequence of ten additions produces `0.9999999999999999`. An eleventh addition takes the total above one. A loop waiting for this accumulated value to become exactly one has specified the wrong stopping condition for the chosen representation. If the task is to record exactly ten ladles, we can count ten integer events and calculate a volume from that count. The count and the volume describe different objects, and the program benefits from preserving that distinction.

Sometimes we really do need to compare an approximate result with an expected number. Python's `math.isclose` makes that comparison using an absolute tolerance and a relative tolerance. For finite values $a$ and $b$, the comparison is

$$
|a-b| \leq \max\left(\tau_r\max(|a|,|b|),\tau_a\right),
$$

where $\tau_r$ is the relative tolerance and $\tau_a$ is the absolute tolerance. A relative tolerance scales with the magnitudes being compared. An absolute tolerance supplies a limit in the same units as the values, which is particularly useful near zero.[^zc055-isclose]

The tolerances still need a reason. Suppose a measuring device reports volumes to the nearest milliliter. A comparison expressed in liters must account for that scale, along with the uncertainty of the measurement and the purpose of the comparison. Changing the unit to milliliters changes the numerical absolute tolerance. It does not change the physical amount of disagreement we are prepared to accept.

An arbitrary small constant cannot make that decision for every calculation. A tolerance large enough to hide a mistake is not evidence that the calculation works. The design discussion for `isclose` explicitly treats the choice of a suitable tolerance, especially near zero, as dependent on the application.[^zc055-pep]

There are also cases where a different representation fits the question. `Decimal("0.1")` starts with an exact decimal tenth. The quotation marks matter: constructing `Decimal` from the already rounded float `0.1` preserves that float's value. Decimal arithmetic has its own finite-precision context, so operations such as division by three can still require rounding.[^zc055-decimal]

For a calculation involving exact rational quantities, `Fraction(1, 10)` records the numerator and denominator directly. Rational arithmetic can retain exact answers to additions and multiplications, although the integers involved can grow. Constructing `Fraction` from a float again preserves the float's value, including the approximation already made.[^zc055-fractions] Choosing the representation is part of choosing the calculation.

## Practice

This program inspects the stored tenth, repeats the novice's additions, and compares several ways of representing the intended quantities. It checks the relevant platform properties before asserting the binary floating-point results.

```python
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
```

The absolute tolerance of $10^{-15}$ in the first two comparisons is an explicit allowance for these particular short computations near one. It is not a general setting for numerical work. The comparison near zero shows why relative tolerance alone cannot accept a nonzero residual when the relative tolerance is less than one.

Notice also that changing how we print `total` would not change the stored number. Formatting it to one decimal place can produce the text `1.0`, while the original equality comparison remains false. Presentation and arithmetic are separate decisions.

## Meditation

1. Replace the tenth with one eighth and perform eight additions. Predict the result before running it, using the denominator of the fraction to explain your prediction.
2. A measurement changes from meters to millimeters. Explain how an absolute tolerance should change and whether its relative tolerance should change.
3. Compare `Fraction("0.1")`, `Fraction(1, 10)`, and `Fraction(0.1)`. Identify which conversions begin with an exact decimal or rational input and which begin with a binary approximation.
4. Design a stopping rule for a process that must perform exactly ten actions. Then design one for a numerical procedure that stops when a residual is sufficiently small. State the additional information needed for the second rule.

## Further Reading

[^zc055-python]: Python documentation, [Floating-Point Arithmetic, Issues and Limitations](https://docs.python.org/3/tutorial/floatingpoint.html), for binary representation, displayed values, and the stored value of one tenth.

[^zc055-goldberg]: David Goldberg, [What Every Computer Scientist Should Know About Floating-Point Arithmetic](https://docs.oracle.com/cd/E19957-01/806-3568/ncg_goldberg.html), *ACM Computing Surveys*, 1991, reprinted in Oracle's *Numerical Computation Guide*.

[^zc055-isclose]: Python documentation, [`math.isclose`](https://docs.python.org/3/library/math.html#math.isclose), for the comparison rule and its parameters.

[^zc055-pep]: Christopher Barker, [PEP 485, A Function for Testing Approximate Equality](https://peps.python.org/pep-0485/), for the design reasoning behind relative and absolute tolerances.

[^zc055-decimal]: Python documentation, [`decimal`](https://docs.python.org/3/library/decimal.html), for construction, arithmetic contexts, and rounding.

[^zc055-fractions]: Python documentation, [`fractions`](https://docs.python.org/3/library/fractions.html), for exact rational arithmetic and conversions from other numeric types.
