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
