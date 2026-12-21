# The Dogmatic Novice

## Koan

> A novice replaced the monastery's duplicate-checking program after learning to analyze algorithms.
>
> “The old method is quadratic,” he explained. “The new method has a better rate of growth.”
>
> The registrar gave him the morning's six records. His replacement took longer.
>
> The novice inspected the timing and declared that the experiment must be misleading. He had already proved the new method was better.
>
> The teacher gave him a thousand records, then ten thousand. The replacement began to earn its keep.
>
> “Keep your proof,” said the teacher. “Write down what it proves.”

## Commentary

Asymptotic analysis tells us how a cost grows as the input becomes large. The statement contains a condition: the input becomes large. It does not identify a particular input size at which one implementation overtakes another. When we compare actual candidates for a particular workload, the constant factors and smaller terms still belong to the calculation.

This is easy to lose when the notation becomes familiar. We call one procedure quadratic and another linear, then begin treating those labels as a ranking that applies to every input. The labels classify growth. A finite performance comparison requires more information about the cost functions and the range of input sizes we expect to encounter.[^044-analysis]

We also need to be precise about the notation. A function that is $O(n)$ is also $O(n^2)$, since an eventual linear upper bound is also bounded by a suitable quadratic upper bound. Big-O alone therefore does not assert an exact growth rate. When we say that the two methods below have linear and quadratic growth, we mean $\Theta(n)$ and $\Theta(n^2)$ respectively: bounds above and below by constant multiples of those functions, once $n$ is sufficiently large.

The novice's mistake is understandable. Recognizing a poor growth rate can prevent a spectacular waste of time. But a useful tool becomes less useful if we ask it to answer a different question from the one it was designed to answer. The size of the current job remains part of the problem.

## Demonstration

Consider two proposed cost functions for methods that solve the same required task. For positive integer input size $n$, let

$$
A(n)=n^2,\qquad B(n)=100n.
$$

These are illustrative work counts in a common unit. We are assuming the counted units have equal cost for this comparison. They are not timings taken from two programs, and the formulas alone would not establish that two actual programs produce equivalent results.

The crossover occurs where the costs are equal. For $n>0$, we can divide both sides of $n^2=100n$ by $n$, leaving $n=100$. Below that point, $A$ requires less modeled work. Above it, $B$ requires less.

| Input size | $A(n)=n^2$ | $B(n)=100n$ | Lower modeled cost |
| ---: | ---: | ---: | --- |
| 1 | 1 | 100 | A |
| 10 | 100 | 1,000 | A |
| 50 | 2,500 | 5,000 | A |
| 100 | 10,000 | 10,000 | Equal |
| 200 | 40,000 | 20,000 | B |
| 1,000 | 1,000,000 | 100,000 | B |

At ten items, the quadratic method uses one tenth of the work. At a thousand items, the linear method uses one tenth. Both statements follow from the same pair of functions. We can make the relationship especially clear by taking their ratio:

$$
\frac{A(n)}{B(n)}=\frac{n}{100}.
$$

The ratio grows without bound as $n$ grows. That establishes the eventual advantage of $B$ in this model. It also gives the finite comparison at any positive $n$. There is no need to throw away the constant before doing the calculation.

Now suppose the linear method requires a one-time preparation cost of 10,000 units. For one job, its cost becomes $10,000+100n$. Its growth is still linear, but the crossover has moved. Solving $n^2=10,000+100n$ gives a positive root of approximately $161.8$. For integer inputs, the quadratic method has the lower cost through 161 items and the prepared linear method has the lower cost from 162 onward.

If we can reuse that preparation across many jobs, we should charge it once across those jobs. If the preparation depends on each job's input, we must charge it again. The word “setup” does not settle which treatment is correct. We have to inspect the work and determine when it remains valid.

The practical decision also depends on the workload. A service that routinely handles twenty items may have little use for an advantage beginning at a million. A service that normally handles twenty but occasionally receives a million has a different problem, particularly if that exceptional job blocks everyone else. Averages can conceal an operationally important tail.

## Practice

This program evaluates the cost functions and checks the crossover boundaries. Its output is a table of the stipulated work counts. In `linear-cost`, `&key` gives the preparation cost a name, `setup`, and a default value of zero. Passing `:setup 10000` includes the preparation in that calculation.

```common-lisp
(defun quadratic-cost (n)
  (* n n))

(defun linear-cost (n &key (setup 0))
  (+ setup (* 100 n)))

(assert (loop for n from 1 below 100
              always (< (quadratic-cost n) (linear-cost n))))
(assert (= (quadratic-cost 100) (linear-cost 100)))
(assert (> (quadratic-cost 101) (linear-cost 101)))
(assert (< (quadratic-cost 161) (linear-cost 161 :setup 10000)))
(assert (> (quadratic-cost 162) (linear-cost 162 :setup 10000)))

(dolist (n '(1 10 50 100 200 1000))
  (let* ((a (quadratic-cost n))
         (b (linear-cost n))
         (winner (cond ((= a b) "equal")
                       ((< a b) "A")
                       (t "B"))))
    (format t "~4D items: A=~9:D B=~9:D lower=~A~%"
            n a b winner)))
```

### Reading the Result

For real implementations, we would first check that both methods satisfy the same requirements. We would then measure relevant input sizes and input patterns, report the environment, and include any preparation that the application must actually perform. Timing facilities measure the work placed inside their timed region, so preparation outside that region needs justification. The language runtime, memory management, and competing processes can also affect the result.[^044-lisp-time]

A collection of timings can reveal that an analytical model has left out something important. It cannot establish an eventual growth rate for all larger inputs by itself. Conversely, a valid asymptotic argument cannot supply a clock reading for a machine it has never described. We can use the analysis to choose informative measurements and use those measurements to examine the assumptions of the model.

For some workloads, a practical implementation selects between methods according to input size. Such a choice needs a measured threshold, the cost of making the selection, and a way to revisit the threshold when the implementation or environment changes. The original analysis still helps explain why such a threshold is sensible.

## Meditation

1. Replace the constant 100 with a positive constant $c$. Derive the crossover for $n^2$ and $cn$, and describe the effect of increasing $c$.
2. Derive the positive crossover for $n^2$ and $10,000+100n$. Explain why rounding the root down would give an incorrect first input size at which the linear method is cheaper.
3. Suppose the 10,000-unit preparation can be reused for ten jobs of the same size. Compare total costs and find the first positive integer size at which the prepared method is cheaper overall.
4. A benchmark reports only inputs of size ten. State what that benchmark can establish about these two cost functions, and what evidence would be needed to choose a method for a service handling inputs from ten to one million.

## Further Reading

[^044-analysis]: Robert Sedgewick and Kevin Wayne, [“Analysis of Algorithms,” *Algorithms, Fourth Edition*](https://algs4.cs.princeton.edu/14analysis/). This introduces analytical cost models alongside empirical investigation. The two cost functions and their crossover calculations above are constructed examples.

[^044-timeit]: Python Software Foundation, [“`timeit` — Measure Execution Time of Small Code Snippets,” *Python Documentation*](https://docs.python.org/3/library/timeit.html). See the treatment of setup work, repetition, and the interpretation of timing results.

[^044-lisp-time]: LispWorks, [“TIME,” *Common Lisp HyperSpec*](https://www.lispworks.com/documentation/HyperSpec/Body/m_time.htm). Common Lisp's `time` evaluates a form and reports implementation-defined timing information. The discussion identifies several environmental conditions that affect those measurements.

## Python Companion

The Python version evaluates the same cost functions. Its optional `setup` argument plays the same role as the Common Lisp keyword argument. Both versions check the equal-cost boundary at 100 and the change from 161 to 162 when preparation is included.

```python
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
```

For measuring actual implementations, Python's `timeit` provides facilities for repeated measurements, but its setup phase is excluded from the timed region. That is useful when setup can be reused and misleading when we accidentally exclude work that every job requires.[^044-timeit]
