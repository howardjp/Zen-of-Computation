# The Hidden Loop

## Koan

> The registrar gave a novice a list of numbered parcels and asked him to find whether any number appeared twice.
>
> The novice examined each parcel once. Before recording its number, he searched the numbers already recorded. He returned with a short program and announced that its work was proportional to the number of parcels.
>
> The teacher asked him to process a shipment ten times larger. It took much longer than he expected.
>
> “There is only one loop,” the novice said, pointing to the program.
>
> The teacher pointed to the search.
>
> “Follow it.”

## Commentary

A program can conceal a substantial amount of work inside a small expression. A membership test determines whether a collection contains a value. Its cost depends on the collection and on how that collection performs the search.

Suppose `seen` is a list. A straightforward membership search examines the elements until it finds a match or reaches the end. The first parcel is checked against an empty list. If the parcel numbers are all different, the second is compared with one previous number, the third with two, and so on. The loop in the novice's own code runs once per parcel. The search it calls does additional work on every pass.

We can analyze that additional work without knowing the computer's clock speed. Let $n$ be the number of input parcels. Assume the numbers have a bounded size and that one equality comparison costs one unit. We will count those comparisons explicitly. This model sets aside allocation, loop bookkeeping, and other operations so that we can isolate the repeated search.

This is also why counting the visible loops is an unreliable shortcut. A function call can contain a loop, call another function, query a database, or send a request to another machine. The cost belongs to the computation even when its implementation is elsewhere. An interface tells us what an operation does. We also need to know enough about its implementation or cost contract to account for the work.

## Demonstration

For an input containing only distinct numbers, the total number of equality comparisons is

$$
C(n)=0+1+2+\cdots+(n-1)=\frac{n(n-1)}{2}.
$$

The formula can be seen by pairing the first and last terms, the second and next-to-last terms, and continuing inward. Each pair sums to $n-1$. Equivalently, each pair of distinct positions in the input is compared exactly once, when the later position is processed.

| Distinct input numbers | Equality comparisons |
| ---: | ---: |
| 10 | 45 |
| 100 | 4,950 |
| 1,000 | 499,500 |

Multiplying the input by ten makes the comparison count approach a factor of one hundred as $n$ grows. The leading term is $n^2/2$, so this procedure performs $\Theta(n^2)$ comparisons in this case. The symbol $\Theta$ says the growth is bounded above and below by constant multiples of $n^2$ for sufficiently large inputs. It is a more precise description here than simply saying that the work is at most quadratic.

The input condition matters. If the first two parcel numbers match, a procedure that returns immediately upon finding a duplicate needs only one equality comparison. The same implementation therefore has very different costs on different inputs. All-distinct input forces it to complete every search and establishes its worst-case comparison count. A claim about an average would require us to specify how inputs are distributed.

We can change the data structure while preserving the question. A hash-based set supports membership and insertion through an index computed from the value. Under suitable hashing assumptions, bounded key costs, and controlled table occupancy, membership has expected constant cost; resizing costs can be amortized over a sequence of insertions. That leads to expected linear total work for this duplicate check. The qualifications describe the conditions supporting the claim.[^040-hashing]

Two values can be assigned the same index, so a table must resolve those collisions. Resizing can also make an individual insertion expensive. The usual expected and amortized guarantees account for these effects in different ways. They do not mean that every operation on every possible collection of values takes the same time. We will examine that distinction more closely in the lessons on average-case and amortized analysis.

A hash-based representation also needs a consistent rule for equality and hashing. Positional access and preservation of insertion order are separate requirements, which the membership operation alone does not provide. For our bounded integer parcel numbers, a hash-based set is a suitable candidate. For another application, preserving order or supporting a different notion of equality might change the choice.

## Practice

The following program makes the sequential search visible and counts its equality comparisons. `coerce` copies the input list into a vector so that `aref` can select a recorded number by position. For each position `i`, the inner loop examines the earlier positions from zero through `i - 1`, preserving the order in which the numbers arrived. The copy adds linear work, which we are not counting as equality comparisons.

The second function uses a Common Lisp hash table as a set. Every encountered integer becomes a key. `gethash` returns both the stored value and a flag telling us whether the key was present; we use that flag to detect the duplicate. The table's `eql` test compares our integer keys by value.[^040-lisp]

```common-lisp
(defun duplicate-with-count (numbers)
  (let ((items (coerce numbers 'vector))
        (comparisons 0))
    (dotimes (i (length items) (values nil comparisons))
      (dotimes (j i)
        (incf comparisons)
        (when (eql (aref items i) (aref items j))
          (return-from duplicate-with-count
            (values t comparisons)))))))

(defun duplicate-with-table (numbers)
  (let ((seen (make-hash-table :test #'eql)))
    (dolist (number numbers nil)
      (multiple-value-bind (stored present-p) (gethash number seen)
        (declare (ignore stored))
        (when present-p
          (return-from duplicate-with-table t)))
      (setf (gethash number seen) t))))

(dolist (numbers '(() (7) (4 7 4) (8 8 8) (1 2 3)))
  (assert (eql (duplicate-with-count numbers)
               (duplicate-with-table numbers))))

(assert (equal (multiple-value-list (duplicate-with-count '(4 7 4)))
               '(t 2)))
(assert (equal (multiple-value-list (duplicate-with-count '(8 8 8)))
               '(t 1)))

(dolist (n '(0 1 10 100 1000))
  (let ((numbers (loop for i below n collect i)))
    (multiple-value-bind (duplicate-p comparisons)
        (duplicate-with-count numbers)
      (assert (not duplicate-p))
      (assert (not (duplicate-with-table numbers)))
      (assert (= comparisons (/ (* n (1- n)) 2)))
      (format t "~4D distinct values: ~7:D comparisons~%"
              n comparisons))))
```

### Reading the Result

The counter changes the implementation's running time, so we should not use this instrumented function for a fair timing comparison against the hash-based version. Its purpose is to expose the work being counted. The mathematical sum explains the count for every all-distinct input of size $n$ under the stated model; the executions check that this implementation behaves as the analysis predicts for the selected cases.

The hash-based version returning the same answers on those cases is useful evidence about its behavior, but these tests do not establish its expected running-time guarantee. That guarantee comes from an analysis of the data structure under assumptions about hashing and resizing. Different kinds of claim require different support.

There is another hidden cost to watch for in the attempted repair. If we convert the list of previously seen values into a new set on every pass, we repeatedly pay for building the set. A fast membership operation cannot erase the cost of preparing its data structure. Build an index at a point where later operations can reuse it, and include that construction in the total.

## Meditation

1. Put the first duplicate at the final input position. Compare the count when that value matches the first recorded value with the count when it matches the most recently recorded value.
2. Suppose the list contains strings of length at most $m$, and equality may examine all $m$ characters. State an upper bound that accounts for both $n$ and $m$.
3. Move the construction of a set into a loop that runs $n$ times. Assume each construction processes $n$ values in expected linear time. Derive the total expected construction cost.
4. Describe a duplicate check that sorts a copy of the input and then compares adjacent values. State the ordering assumption it requires and the cost when the chosen sort has a worst-case $O(n\log n)$ guarantee.

## Further Reading

[^040-hashing]: Erik Demaine, Jason Ku, and Justin Solomon, [“Lecture 4: Hashing,” MIT 6.006, Spring 2020](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/ce9e94705b914598ce78a00a70a1f734_MIT6_006S20_lec4.pdf). The notes distinguish comparison-based search, hashing assumptions, expected costs, and amortized resizing.

[^040-python]: Python Software Foundation, [“Set Types,” *Python Documentation*](https://docs.python.org/3/library/stdtypes.html#set-types-set-frozenset). This specifies the operations and element requirements of Python sets; the abstract cost analysis above is separate from that language interface.

[^040-lisp]: LispWorks, [“MAKE-HASH-TABLE,” *Common Lisp HyperSpec*](https://www.lispworks.com/documentation/HyperSpec/Body/f_mk_has.htm) and [“GETHASH”](https://www.lispworks.com/documentation/HyperSpec/Body/f_gethas.htm). The equality test determines which keys are considered the same; the second value returned by `gethash` records whether an entry exists.

## Python Companion

This version records the previous numbers in a Python list and searches them in arrival order. Its second function uses a set. Python requires set elements to be hashable, which our integer parcel numbers are, and sets do not provide positional indexing.[^040-python] The answers and comparison counts match the Common Lisp version.

```python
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
```
