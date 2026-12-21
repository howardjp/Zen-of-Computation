# The Examination Already Seen

## Koan

The novice prepared an examination for the monastery's new calculating machine. He made four copies of every question and divided the copies into a teaching pile and an examination pile. No sheet appeared in both piles.

The machine answered every question correctly.

The teacher examined the piles. Each question on the examination had three copies in the teaching pile. The novice explained that the sheets were different, which the teacher agreed was true.

The teacher then wrote a new question and placed it before the machine.

The novice asked for another teaching session. The teacher entered a mark in the register.

## Commentary

We usually reserve some data when we train a predictive model. The training data help determine the rule the model will use, while the reserved data allow us to examine how that rule behaves on cases it has not already been taught. This only works if the separation corresponds to the claim we intend to make. Different rows in a table can contain information about the same underlying case.

Suppose the monastery wants to predict whether a new reader will return books late. Its register contains several loans for each reader. If we put some loans from every reader into the training set and the remaining loans into the test set, every test reader is already represented in the training data. A model that recognizes readers may perform well in this arrangement. The result tells us little about its performance on readers whose histories are absent, which was the task we intended to evaluate.

The distinction concerns what is new. A new loan from a familiar reader and a loan from an entirely new reader are different prediction tasks. Either may be useful. The evaluation should reproduce the intended task closely enough that the resulting score has the interpretation we attach to it. Group-based evaluation keeps all the records of a reader together when the claim concerns previously unseen readers.[^096-groups]

Data leakage occurs when information crosses a boundary that the evaluation depends on. A direct example is a feature recorded after the outcome we claim to predict. If a loan record includes its eventual return date, that date cannot help make a prediction at checkout. Leakage can also enter while preparing the data. Learning a transformation from the entire dataset lets the reserved cases influence the fitted process before evaluation begins.[^096-pitfalls]

These problems can survive apparently careful procedures. We can use separate files, give every row a unique identifier, and reproduce the score exactly. All three are useful accomplishments. None establishes that the information available during evaluation matches what will be available in use. Kapoor and Narayanan examine this broader problem in their account of leakage in machine-learning-based science.[^096-leakage]

## Demonstration

We can expose the problem with a model simple enough to inspect completely. Give twelve fictional readers four records each. For this experiment, assign each reader a fixed label: zero for an on-time return and one for a late return. These labels are invented and do not describe real behavior. The only input used by the model is the reader's identifier.

Our model remembers the label associated with each reader in its training data. When it encounters an identifier it has never seen, it predicts zero. This is a lookup rule, so we can account for every prediction without fitting a complicated model.

First, train it on three records from every reader and test it on the fourth. It scores 100 percent because every identifier in the test set is in its lookup table. The test rows are separate records, but their labels have already been revealed by the records from the same readers.

Next, train the same rule on all four records from eight readers. Reserve all the records from the other four readers for testing. None of those identifiers appears in the lookup table. The rule predicts zero for all of them. We have deliberately assigned two zero labels and two one labels to these four readers, so its score is exactly 50 percent.

| Evaluation | Training records | Test records | Test readers previously seen | Accuracy |
| --- | ---: | ---: | ---: | ---: |
| A new record for each familiar reader | 36 | 12 | 12 of 12 | 100% |
| Records belonging to new readers | 32 | 16 | 0 of 4 | 50% |

The arithmetic is straightforward. For a test set containing $m$ records, accuracy is the number of correct predictions divided by $m$. The first test has 12 correct predictions out of 12. The second has eight correct predictions out of 16. The repeated records within each reader do not provide sixteen independent pieces of evidence about sixteen different people.

The 50 percent result is a consequence of this constructed example and its balanced labels. It is not a universal baseline or an estimate of how well a real lending model would perform. The useful result is that we can identify exactly why the two scores differ. The first evaluation permits the model to recognize every reader; the second requires it to predict for readers it cannot recognize.

## Practice

The record's middle value identifies the visit, allowing us to separate rows without pretending that the visits identify separate readers. The Common Lisp version stores the learned labels in a hash table whose `equal` test compares reader names by their string contents. In `(gethash reader learned 0)`, the last argument supplies the prediction for an unknown reader.[^096-lisp]

`accuracy` requires a nonempty test set. It returns an exact ratio: one for the first evaluation and `1/2` for the second. Multiplying by 100 gives the percentages printed at the end.

```common-lisp
(defun accuracy (training testing)
  (assert testing)
  (let ((learned (make-hash-table :test #'equal)))
    (dolist (record training)
      (setf (gethash (first record) learned) (third record)))
    (/ (loop for record in testing
             count (= (gethash (first record) learned 0)
                      (third record)))
       (length testing))))

(defun reader-ids (records)
  (remove-duplicates (mapcar #'first records) :test #'equal))

(let* ((readers '(("alder" 0) ("birch" 1) ("cedar" 0) ("dogwood" 1)
                  ("elm" 1) ("fir" 0) ("ginkgo" 1) ("holly" 0)
                  ("iris" 0) ("juniper" 1) ("kalmia" 0) ("larch" 1)))
       (records (loop for (reader label) in readers
                      append (loop for visit below 4
                                   collect (list reader visit label))))
       (row-train (remove-if-not (lambda (record) (< (second record) 3))
                                 records))
       (row-test (remove-if-not (lambda (record) (= (second record) 3))
                                records))
       (known-readers (mapcar #'first (subseq readers 0 8)))
       (group-train (remove-if-not
                     (lambda (record)
                       (member (first record) known-readers :test #'equal))
                     records))
       (group-test (remove-if
                    (lambda (record)
                      (member (first record) known-readers :test #'equal))
                    records)))
  (assert (null (intersection row-train row-test :test #'equal)))
  (assert (null (set-exclusive-or (reader-ids row-train)
                                   (reader-ids row-test) :test #'equal)))
  (assert (null (intersection (reader-ids group-train)
                               (reader-ids group-test) :test #'equal)))
  (assert (equal (list (length row-train) (length row-test)) '(36 12)))
  (assert (equal (list (length group-train) (length group-test)) '(32 16)))
  (assert (= (accuracy row-train row-test) 1))
  (assert (= (accuracy group-train group-test) 1/2))

  (format t "Separate rows, familiar readers: ~D%~%"
          (* 100 (accuracy row-train row-test)))
  (format t "Entirely new readers: ~D%~%"
          (* 100 (accuracy group-train group-test))))
```

### Reading the Result

The first assertion confirms that no complete record appears in both row-based subsets. The next assertion confirms that every reader does. Both statements are true, and inspecting only the first would miss the reason for the perfect score.

In a less artificial model, removing the reader identifier may not remove all information that identifies a reader. Other repeated characteristics can perform the same role. The grouping should follow the intended prediction task. For a claim about future events, the order in time also matters. A group split answers one particular concern; it does not establish that every other part of the evaluation is sound.[^096-groups]

The same care applies to preprocessing. Fit transformations on the training portion, then apply the fitted transformations to reserved data. During cross-validation, that fitting belongs inside each training fold. A pipeline helps keep these steps together, but its existence does not correct an inappropriate split or a feature that would be unavailable at prediction time.[^096-pitfalls]

## Meditation

1. Change the labels of the four held-out readers so that three are zero and one is one. Predict the group-based accuracy before running the program. Explain why an increased score would not show that the model learned anything new.
2. Suppose the stated task is predicting a future loan for an existing reader. Describe which earlier records may be used and why placing later records in the training set would change the evaluation.
3. A model predicts late returns at checkout using the eventual number of reminder letters sent about that loan. Explain what information would actually be available at checkout and propose a usable replacement, if one exists.
4. Describe a small evaluation that keeps new readers separate, preserves the order of events, and fits any data transformations using training data alone. State the claim this evaluation could support and one claim it still could not support.

## Further Reading

[^096-groups]: The scikit-learn developers, [Cross-validation and grouped data](https://scikit-learn.org/stable/modules/cross_validation.html#cross-validation-iterators-for-grouped-data). The discussion explains why a split by individual records can be unsuitable when records share a subject or other grouping.

[^096-pitfalls]: The scikit-learn developers, [Common pitfalls and recommended practices](https://scikit-learn.org/stable/common_pitfalls.html#data-leakage). The examples distinguish fitting a transformation from applying an already fitted transformation.

[^096-leakage]: Sayash Kapoor and Arvind Narayanan, [Leakage and the reproducibility crisis in machine-learning-based science](https://doi.org/10.1016/j.patter.2023.100804), *Patterns* 4(9), 100804 (2023). The authors also maintain a [project site](https://reproducible.cs.princeton.edu/) with related materials.

[^096-lisp]: LispWorks, [“MAKE-HASH-TABLE,” *Common Lisp HyperSpec*](https://www.lispworks.com/documentation/HyperSpec/Body/f_mk_has.htm) and [“GETHASH”](https://www.lispworks.com/documentation/HyperSpec/Body/f_gethas.htm). These specify the table's key comparison and the default returned for a missing key.

## Python Companion

The Python version uses a dictionary for the same lookup rule. `learned.get(reader, 0)` supplies zero when the reader has not been seen. Python's division returns the accuracy as a floating-point number, giving `1.0` and `0.5` for these two evaluations.

```python
readers = [
    ("alder", 0), ("birch", 1), ("cedar", 0), ("dogwood", 1),
    ("elm", 1), ("fir", 0), ("ginkgo", 1), ("holly", 0),
    ("iris", 0), ("juniper", 1), ("kalmia", 0), ("larch", 1),
]
records = [
    (reader, visit, label)
    for reader, label in readers
    for visit in range(4)
]


def accuracy(training, testing):
    learned = {reader: label for reader, _, label in training}
    correct = sum(
        learned.get(reader, 0) == label for reader, _, label in testing
    )
    return correct / len(testing)


row_train = [record for record in records if record[1] < 3]
row_test = [record for record in records if record[1] == 3]
known_readers = {reader for reader, _ in readers[:8]}
group_train = [record for record in records if record[0] in known_readers]
group_test = [record for record in records if record[0] not in known_readers]

assert set(row_train).isdisjoint(row_test)
assert {r[0] for r in row_train} == {r[0] for r in row_test}
assert {r[0] for r in group_train}.isdisjoint(r[0] for r in group_test)
assert (len(row_train), len(row_test)) == (36, 12)
assert (len(group_train), len(group_test)) == (32, 16)
assert accuracy(row_train, row_test) == 1.0
assert accuracy(group_train, group_test) == 0.5

print(f"Separate rows, familiar readers: {accuracy(row_train, row_test):.0%}")
print(f"Entirely new readers: {accuracy(group_train, group_test):.0%}")
```
