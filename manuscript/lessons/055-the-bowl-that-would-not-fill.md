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

Common Lisp lets us write an exact tenth as `1/10`. It also lets us ask for a floating-point approximation. In `0.1d0`, the `d` selects the `double-float` format; writing `0.1` alone would use the reader's default float format.[^zc055-lisp-floats] The examples here assume binary64 double floats with the usual rounding to nearest. Under those conditions, `0.1d0` stores the exact rational value

$$
\frac{3602879701896397}{36028797018963968}.
$$

That number is slightly greater than one tenth. A short printed value such as `0.1d0` can identify the stored number without showing every digit of its exact decimal expansion. Common Lisp's `rational` function exposes the exact rational value of the stored float, including the approximation already made.[^zc055-lisp-rational]

Representing an input is only the first opportunity for rounding. An arithmetic result may also lie between representable values and have to be rounded before it is stored. The accumulated result therefore depends on the operations performed as well as the initial representations. Goldberg's account of floating-point arithmetic develops these distinctions in detail.[^zc055-goldberg]

## Demonstration

On the assumed platform, adding the stored binary approximations to 0.1 and 0.2 gives the value printed as `0.30000000000000004d0`. The literal `0.3d0` corresponds to a nearby stored value, and the equality comparison is false. Both numbers are very close to three tenths, but they are different machine values.

The novice's sequence of ten additions produces `0.9999999999999999d0`. An eleventh addition takes the total above one. A loop waiting for this accumulated value to become exactly one has specified the wrong stopping condition for the chosen representation. If the task is to record exactly ten ladles, we can count ten integer events and calculate a volume from that count. The count and the volume describe different objects, and the program benefits from preserving that distinction.

Sometimes we really do need to compare an approximate result with an expected number. We can make that comparison using an absolute tolerance and a relative tolerance. For finite values $a$ and $b$, one useful rule is

$$
|a-b| \leq \max\left(\tau_r\max(|a|,|b|),\tau_a\right),
$$

where $\tau_r$ is the relative tolerance and $\tau_a$ is the absolute tolerance. A relative tolerance scales with the magnitudes being compared. An absolute tolerance supplies a limit in the same units as the values, which is particularly useful near zero. This is the rule used by Python's `math.isclose`; we will write it directly in Common Lisp.[^zc055-isclose]

The tolerances still need a reason. Suppose a measuring device reports volumes to the nearest milliliter. A comparison expressed in liters must account for that scale, along with the uncertainty of the measurement and the purpose of the comparison. Changing the unit to milliliters changes the numerical absolute tolerance. It does not change the physical amount of disagreement we are prepared to accept.

An arbitrary small constant cannot make that decision for every calculation. A tolerance large enough to hide a mistake is not evidence that the calculation works. The design discussion for `isclose` explicitly treats the choice of a suitable tolerance, especially near zero, as dependent on the application.[^zc055-pep]

There are also cases where a different representation fits the question. Common Lisp's ratio `1/10` records the numerator and denominator directly. The expression `(+ 1/10 2/10)` produces exactly `3/10`. Ten additions of this exact tenth produce one, so the novice's original equality check succeeds when the quantities really are exact rational numbers. Rational arithmetic can retain exact answers to additions and multiplications, although the integers involved can grow.[^zc055-lisp-ratios]

Converting an approximation into an exact representation does not undo the approximation. `(rational 0.1d0)` produces the large ratio above, not `1/10`. The related function `rationalize` chooses a rational approximation consistent with the float's precision and returns `1/10` here. That operation makes an assumption about what the number means; it cannot tell us what a measuring device or a caller intended.[^zc055-lisp-rational] Choosing the representation is part of choosing the calculation.

## Practice

This Common Lisp program inspects the stored tenth, repeats the novice's additions, and compares exact and approximate representations. It checks the float's radix and precision before asserting the expected results. `close-enough-p` implements our comparison rule for the finite values and nonnegative tolerances used here. Its last two arguments are the relative tolerance and the absolute tolerance, in that order.

```common-lisp
(defun close-enough-p (a b relative-tolerance absolute-tolerance)
  (<= (abs (- a b))
      (max (* relative-tolerance (max (abs a) (abs b)))
           absolute-tolerance)))

(assert (= (float-radix 0.1d0) 2))
(assert (= (float-digits 0.1d0) 53))

(let ((stored-tenth (rational 0.1d0))
      (total 0.0d0)
      (exact-total 0))
  (assert (= stored-tenth (/ 3602879701896397 (expt 2 55))))
  (assert (/= stored-tenth 1/10))
  (assert (= (rationalize 0.1d0) 1/10))
  (dotimes (i 10)
    (setf total (+ total 0.1d0)
          exact-total (+ exact-total 1/10)))
  (assert (= exact-total 1))
  (assert (/= total 1.0d0))
  (assert (/= (+ 0.1d0 0.2d0) 0.3d0))
  ;; An illustrative tolerance for these small, unit-scale examples.
  (assert (close-enough-p total 1.0d0 0.0d0 1.0d-15))
  (assert (close-enough-p (+ 0.1d0 0.2d0) 0.3d0 0.0d0 1.0d-15))
  (assert (not (close-enough-p 1.0d-12 0.0d0 1.0d-9 0.0d0)))
  (assert (close-enough-p 1.0d-12 0.0d0 0.0d0 2.0d-12))
  (assert (= (+ 1/10 2/10) 3/10))
  (format t "Stored tenth: ~A~%" stored-tenth)
  (format t "Ten additions: ~S~%" total)
  (format t "Rational sum: ~A~%" (+ 1/10 2/10)))
```

`dotimes` performs the ten additions. The `d` in a floating-point literal selects a double float, so `1.0d-15` means $10^{-15}$ in that format. By contrast, `1/10` and `3/10` are exact ratios, and their addition needs no tolerance.

### Reading the Result

The absolute tolerance of $10^{-15}$ in the first two comparisons is an explicit allowance for these particular short computations near one. It is not a general setting for numerical work. The comparison near zero shows why relative tolerance alone cannot accept a nonzero residual when the relative tolerance is less than one.

Notice also that changing how we print `total` would not change the stored number. Formatting it to one decimal place can produce the text `1.0`, while the original equality comparison remains false. Presentation and arithmetic are separate decisions.

## Meditation

1. Replace the tenth with one eighth and perform eight additions. Predict the result before running it, using the denominator of the fraction to explain your prediction.
2. A measurement changes from meters to millimeters. Explain how an absolute tolerance should change and whether its relative tolerance should change.
3. Compare `1/10`, `(rational 0.1d0)`, and `(rationalize 0.1d0)`. Explain which value preserves the stored float exactly and which conversion assumes the float is only an approximation. In Python, compare `Fraction("0.1")`, `Fraction(1, 10)`, and `Fraction(0.1)`.
4. Design a stopping rule for a process that must perform exactly ten actions. Then design one for a numerical procedure that stops when a residual is sufficiently small. State the additional information needed for the second rule.

## Further Reading

[^zc055-lisp-floats]: Common Lisp HyperSpec, [Syntax of a Float](https://www.lispworks.com/documentation/HyperSpec/Body/02_cbb.htm), for explicit float formats and the meaning of the `d` exponent marker. The language permits implementation-dependent floating-point formats; the example checks the radix and precision it uses.

[^zc055-lisp-rational]: Common Lisp HyperSpec, [`rational` and `rationalize`](https://www.lispworks.com/documentation/HyperSpec/Body/f_ration.htm), for the distinction between preserving a float's exact value and finding a rational approximation consistent with its precision.

[^zc055-lisp-ratios]: Common Lisp HyperSpec, [Rational Computations](https://www.lispworks.com/documentation/HyperSpec/Body/12_ac.htm), for exact integer and ratio arithmetic.

[^zc055-python]: Python documentation, [Floating-Point Arithmetic, Issues and Limitations](https://docs.python.org/3/tutorial/floatingpoint.html), for binary representation, displayed values, and the stored value of one tenth.

[^zc055-goldberg]: David Goldberg, [What Every Computer Scientist Should Know About Floating-Point Arithmetic](https://docs.oracle.com/cd/E19957-01/806-3568/ncg_goldberg.html), *ACM Computing Surveys*, 1991, reprinted in Oracle's *Numerical Computation Guide*.

[^zc055-isclose]: Python documentation, [`math.isclose`](https://docs.python.org/3/library/math.html#math.isclose), for the comparison rule and its parameters.

[^zc055-pep]: Christopher Barker, [PEP 485, A Function for Testing Approximate Equality](https://peps.python.org/pep-0485/), for the design reasoning behind relative and absolute tolerances.

[^zc055-decimal]: Python documentation, [`decimal`](https://docs.python.org/3/library/decimal.html), for construction, arithmetic contexts, and rounding.

[^zc055-fractions]: Python documentation, [`fractions`](https://docs.python.org/3/library/fractions.html), for exact rational arithmetic and conversions from other numeric types.

## Python Companion

Python's ordinary `float` commonly uses IEEE 754 binary64. This example checks its radix, precision, and rounding mode before using the same stored tenth and repeated additions as the Common Lisp version.[^zc055-python] `math.isclose` supplies the comparison rule we wrote as `close-enough-p` above.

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

`Fraction(1, 10)` records an exact numerator and denominator, like Common Lisp's `1/10`. Constructing a `Fraction` from a float instead preserves the float's value, including its existing approximation.[^zc055-fractions]

Python also provides decimal arithmetic. `Decimal("0.1")` starts with an exact decimal tenth. The quotation marks matter: constructing `Decimal` from the already rounded float `0.1` preserves that float's value. Decimal arithmetic has its own finite-precision context, so operations such as division by three can still require rounding.[^zc055-decimal] The program uses a precision of 28 decimal digits for its decimal addition.
