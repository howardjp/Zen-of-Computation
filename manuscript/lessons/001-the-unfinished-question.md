# The Unfinished Question

## Koan

The teacher asked a novice to find the shortest road to the market. The novice measured four roads and returned with the name of the shortest.

The next morning, the teacher loaded a cart with rice and followed the novice. After a hundred paces, they reached a flight of stone steps.

“The market is just beyond those trees,” the novice said.

The teacher looked at the cart.

“You asked for the shortest road,” the novice said.

“Yes,” said the teacher. “I had not finished asking.”

They carried the rice home.

## Commentary

The novice measured the roads correctly. The arithmetic may have been impeccable. There was still a cart full of rice at the bottom of the steps, which is a fairly persuasive objection to the answer.

We have a problem before we have a program. “Find the shortest road” leaves out who is traveling, what they are carrying, and which roads they can use. Even “shortest” needs a meaning. We might measure distance, walking time, or the amount of work required to move a loaded cart. Those quantities need not identify the same road.

For this lesson, we will measure distance. We will also assume someone has already identified the possible roads and measured them. Our job is to choose among those candidates. Discovering every possible route through a town is a different computational problem, and we have not agreed to solve that one yet.

The statement describing what we require is a *specification*. It gives us a way to decide whether an answer is acceptable. A useful specification identifies the information supplied to the computation and the conditions the result must satisfy. It can also state what the caller must establish before asking for a result. Software construction calls these requirements *preconditions* and the promised properties of the result *postconditions*.[^zc001-specs]

Here, the caller is whoever supplies our list of roads. The caller must tell us which roads can accommodate the cart. That information cannot be recovered from the distances alone. If the caller marks the stone steps as usable, our selection procedure can satisfy its specification and still send the rice to the wrong place. The model has to describe the situation well enough for the answer to be useful.

## Demonstration

Suppose the monastery keeps this small table. Distances are whole numbers of meters, and “usable” means the loaded cart can travel the road under the conditions being considered.

| Road | Distance in meters | Usable by the cart |
|---|---:|---|
| river | 800 | Yes |
| hill | 500 | No |
| garden | 800 | Yes |
| market | 1,200 | Yes |

The shortest road is `hill`. The shortest usable roads are `river` and `garden`. We have removed one ambiguity and immediately encountered another. Two answers now satisfy the distance requirement.

That need not be a defect. We could specify that either shortest usable road is an acceptable result. A caller prepared to accept either would have no reason to complain. For this example, however, we want the same answer when someone rearranges the rows of the table. We will therefore break ties by choosing the name that comes first alphabetically. This is an arbitrary rule, but it is a declared rule, and for these lowercase names it gives us `garden`.

We also need to describe the case in which no road is usable. Returning the shortest unusable road would quietly abandon the cart requirement. We will return a special value, `None`, meaning that the supplied candidates contain no acceptable choice. That result is different from a road with a distance of zero. It is also different from a claim that no route exists anywhere in the world.

We can now write the specification in ordinary language:

- **Input:** a finite list of road records, each containing a unique, nonempty name written with lowercase English letters, a nonnegative integer distance in meters, and a true-or-false usability value.
- **Result:** the name of a usable road with the smallest distance. If several usable roads share that distance, return the alphabetically first name. If there are no usable roads, return `None`.
- **Preservation:** leave the supplied records unchanged.

The input requirements are our preconditions. The result and preservation requirements are our postconditions. An empty list satisfies the input requirements and must produce `None`. A negative distance does not satisfy them; handling a malformed record would require an additional agreement about validation and errors.

The table is one *instance* of the problem. The problem itself includes every list satisfying these preconditions, including lists we have never seen. A procedure that simply returns `garden` succeeds on this instance and fails on many others. Correctness has to be about the stated problem, even when a few examples are all we initially have in front of us.

This also explains why the specification does not dictate a particular implementation. We could inspect the records one at a time, sort the usable records, or ask another component to make the selection. Those choices affect how we do the work. The specification describes the result that work must produce.

## Practice

The following Python program makes the choice. Read a record such as `("river", 800, True)` as a bundle containing its three facts. `True` and `False` represent the two possible usability values.

```python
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
```

The program first collects usable candidates as pairs containing distance followed by name. Python compares these pairs in order: first the distances, then the names when the distances are equal. `min` selects the smallest pair, and `[1]` selects its name.[^zc001-python] The program therefore prints `garden`.

Each `assert` checks a proposition and stops the program if that proposition is false. The checks cover a tie, a reordered input, an empty list, an unusable road, a zero-distance road, and preservation of the original records. They provide evidence about those cases. They do not, by themselves, establish that every permitted input is handled correctly.

The function also trusts the preconditions. It does not verify that every distance is a nonnegative integer or that names are unique. A program receiving records from an untrusted or unreliable source would need to enforce those requirements somewhere. We should be able to point to where that happens, rather than merely hope the records are sensible.

## Meditation

1. Change the requirement so that *any* shortest usable road is acceptable. Which existing checks demand more than the new specification promises?
2. Add a usable road named `abbey` with a distance of 800 meters. Predict the result, then run the program. Explain which part of the specification determines the answer.
3. The teacher now wants the fastest journey. Identify what new information is needed and which parts of the old specification can remain.
4. Suppose a bridge closes after the table is prepared. Describe a condition under which the computed answer remains correct for the table but unsuitable for the journey. State what the system would need to do about that difference.

## Further Reading

[^zc001-specs]: MIT, [Reading 4, Specifications](https://web.mit.edu/6.102/www/sp25/classes/04-specifications/), *6.102 Software Construction*. This develops the relationship between a caller's obligations, a function's promises, and tests.

[^zc001-python]: Python documentation, [the `min` function](https://docs.python.org/3/library/functions.html#min) and [sequence comparisons](https://docs.python.org/3/library/stdtypes.html#typesseq-common). These describe the language behavior used in the example.
