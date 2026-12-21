# The Gift of a Faster Machine

## Koan

> A merchant gave the monastery a machine that could perform a thousand and twenty-four operations in the time the old machine performed one.
>
> The novice responsible for the annual exhibition was delighted. His program considered every possible selection of books, deciding for each book whether to include it. The old machine could finish the selections for twenty books before the exhibition opened.
>
> He ordered another thousand books.
>
> The teacher added ten books to the original twenty and returned the rest.
>
> The novice protested that the merchant had promised a thousandfold improvement.
>
> “He delivered it,” said the teacher.

## Commentary

A faster computer can finish the same work sooner. The more interesting question is how much additional work becomes possible before the same deadline. To answer that, we need to know how the amount of work changes when the input grows. A machine that is a thousand times faster does not necessarily permit an input a thousand times larger.

Let $n$ describe the size of an input and let $W(n)$ count the operations needed by a particular procedure. We will give the procedure a budget of $B$ operations. It finishes within the budget when $W(n) \leq B$. This is an intentionally simple cost model. We are assuming that the counted operations have the same cost, that there is enough memory, and that the faster machine accelerates all of them equally. A real machine needs a more careful model, but these assumptions let us see what the growth rate itself does.[^039-analysis]

For a procedure with $W(n)=n$, a budget a thousand times larger buys an input a thousand times larger. If the procedure performs $n^2$ operations, multiplying the input by a thousand multiplies the work by a million. The additional machine speed has already been spent.

The novice's program has a more expensive habit. Every book introduces two possibilities, included or excluded, and the program considers every combination. One book gives two selections; two books give four; three books give eight. With $n$ books there are $2^n$ selections, including the empty selection. Each additional book doubles that count. This is a statement about the procedure we have described. It does not establish that every possible procedure for choosing an exhibition must examine all those selections.

We will be generous and allow one operation to inspect a complete selection. In an actual program, checking a selection might itself require several operations or depend on the number of books. Accounting for that additional work can only make this particular budget less generous. It does not rescue the novice's purchase.

## Demonstration

Suppose the old machine can perform $2^{20}=1,048,576$ operations before the deadline. The new machine performs $1,024=2^{10}$ times as many, so its budget is $2^{30}=1,073,741,824$ operations. We can solve the budget inequality for each of three illustrative procedures.

| Work required | Largest old input | Largest new input | Change in input size |
| --- | ---: | ---: | --- |
| $n$ | 1,048,576 | 1,073,741,824 | Multiplied by 1,024 |
| $n^2$ | 1,024 | 32,768 | Multiplied by 32 |
| $2^n$ | 20 | 30 | Increased by 10 |

The entries follow from taking an inverse. For linear work, the largest integer input is simply $B$. For quadratic work it is $\lfloor\sqrt{B}\rfloor$, where the brackets mean that we round down to an integer. For exponential work it is $\lfloor\log_2 B\rfloor$. We are asking how much input fits inside a given amount of work, so the logarithm appears naturally.

More generally, increasing the budget by a factor of $s$ changes the exponential limit from approximately $\log_2 B$ to

$$
\log_2(sB)=\log_2 B+\log_2 s.
$$

Ignoring the rounding at the boundary, the additional input is $\log_2 s$. A factor of two buys one more binary choice. A factor of a million buys just under twenty. The input can still be worth processing, and the additional speed can still be worth purchasing. We have a way to calculate what the purchase provides.

The same reasoning applies if we extend the deadline instead of replacing the machine. Under our model, a thousand times as much time gives a thousand times as many operations. Adding more identical workers has that effect only if the work can actually be divided among them with sufficiently little coordination cost. That is another assumption to check before spending money.

There is a second calculation we should make before accepting the machine's limit. The monastery may only want to select every book that meets an independent eligibility rule. In that case, it can inspect the books individually. Enumerating every collection would be an elaborate way to answer a much simpler question. If the books interact through shelf capacity, incompatible exhibits, or other constraints, the problem changes again. We need to establish those requirements before judging an algorithm's cost.

## Practice

This program computes the table using exact integer arithmetic. Common Lisp's `isqrt` gives the integer square root, and subtracting one from `integer-length` gives $\lfloor\log_2 B\rfloor$ for a positive integer budget. `expt` raises a number to a power. The program evaluates these formulas without running an exhibition program.[^039-lisp]

```common-lisp
(defun largest-inputs (budget)
  (assert (and (integerp budget) (plusp budget)))
  (list budget (isqrt budget) (1- (integer-length budget))))

(let* ((old-budget (expt 2 20))
       (new-budget (* old-budget 1024))
       (old-sizes (largest-inputs old-budget))
       (new-sizes (largest-inputs new-budget)))
  (assert (equal old-sizes '(1048576 1024 20)))
  (assert (equal new-sizes '(1073741824 32768 30)))

  (dolist (budget (list 1 2 3 1000 old-budget new-budget))
    (destructuring-bind (linear quadratic exponential)
        (largest-inputs budget)
      (assert (and (<= linear budget) (< budget (1+ linear))))
      (assert (and (<= (expt quadratic 2) budget)
                   (< budget (expt (1+ quadratic) 2))))
      (assert (and (<= (expt 2 exponential) budget)
                   (< budget (expt 2 (1+ exponential)))))))

  (loop for label in '("linear" "quadratic" "exponential")
        for old-n in old-sizes
        for new-n in new-sizes
        do (format t "~12A ~13:D -> ~13:D~%" label old-n new-n)))
```

### Reading the Result

The boundary assertions check both sides of each answer. The reported input fits; the next integer does not. That matters because a decimal approximation to a logarithm or square root could put us on the wrong side of the deadline.

Change the speedup and predict the new limits before running the program. Then change the old budget. A larger budget can alter the size of the answer considerably while leaving the relationship between growth and speedup intact. We derived that relationship from the cost functions, so it applies beyond the handful of values printed here.

## Meditation

1. Increase the budget by a factor of eight. Derive the change in the largest input for each of the three cost functions, accounting for integer rounding where necessary.
2. Suppose checking one selection of $n$ books requires $n$ operations, so the work is $n2^n$. Find the largest input under each budget in the table. A short search over candidate input sizes is sufficient.
3. The novice actually needs every book published before a specified year. Describe a procedure that avoids enumerating collections, and state the assumptions under which its work is proportional to the number of books.
4. List two reasons that a real machine advertised as 1,024 times faster might fail to deliver 1,024 times the useful operations for this workload. Identify which assumption of our model each reason changes.

## Further Reading

[^039-analysis]: Robert Sedgewick and Kevin Wayne, [“Analysis of Algorithms,” *Algorithms, Fourth Edition*](https://algs4.cs.princeton.edu/14analysis/). The authors develop cost models, growth rates, and the relationship between analytical predictions and measurements. The budgets and exhibition example above are constructed for this lesson.

[^039-lisp]: LispWorks, [“SQRT, ISQRT,” *Common Lisp HyperSpec*](https://www.lispworks.com/documentation/HyperSpec/Body/f_sqrt_.htm) and [“INTEGER-LENGTH”](https://www.lispworks.com/documentation/HyperSpec/Body/f_intege.htm). These specify the exact integer operations used in the calculation.

## Python Companion

The Python version uses the same exact integer calculations and checks the same boundaries. Here `isqrt` gives the integer square root, while `bit_length() - 1` gives $\lfloor\log_2 B\rfloor$ for a positive integer budget.

```python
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
```
