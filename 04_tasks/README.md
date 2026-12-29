# 4. Task manager

Track unfinished work in a small SQLite database.

## Lesson

Predict the value and type before running the example.

A dataclass generates an initializer from annotated fields. SQLite returns rows as tuples that you can unpack into the class.

Run from the repository root.

```sh
python3 04_tasks/example.py
```

Expected output from [example.py](example.py) is `False`.

### Lab · Change one record at a time

**Predict** — After finishing task 1, how many records remain in the table?

```console
$ python3 04_tasks/lab.py 1
Updated: 1
1 Read done
2 Build pending
```

[Inspect lab.py](lab.py) · [Open the local walkthrough](http://127.0.0.1:8080/tasks.html)

The UPDATE changes a flag and leaves both titles intact. The question mark binds the supplied ID as data. A one-item tuple needs its trailing comma. Each process owns a fresh in-memory database, so rerunning this lab starts over.

### Change one input

```sh
python3 04_tasks/lab.py 99
```

No ID matches. Updated is zero and both tasks remain pending.

[Supporting reference](https://docs.python.org/3/library/sqlite3.html#how-to-use-placeholders-to-bind-values-in-sql-queries)

## Project

Edit [work.py](work.py). Query the provided `tasks(id INTEGER PRIMARY KEY, title TEXT, done INTEGER)` table. Return titles with `done = 0` ordered by ascending ID. Leave the connection open.

1. Read the fixture in check.py. Identify the column that records completion and the one that determines order.
2. Request only the columns needed to produce a list of titles. Inspect one returned row before converting it.
3. Check the result after finishing the first task. Keep the supplied connection usable by its caller.

## Test

The first [test](check.py) expects the following result using the setup in check.py.

```python
>>> pending(self.db)
["Read", "Build"]
```

Run the first case, then the full suite. The starter is unfinished. Look for `OK` after both runs.

```sh
python3 04_tasks/check.py -v Challenge.test_example
python3 04_tasks/check.py -v
```

<details>
<summary>Hint if you get stuck</summary>

A one-column row is still a tuple. Inspect the first row before returning the list.

</details>

### Debug a failure

If the result looks like a list of one-item tuples, inspect row[0]. If the order changes between datasets, check your SQL ordering.

**Explain** — Which function should close a database connection supplied by another caller?

### Improve and explain

Build a `TaskStore` class with typed add and finish methods. Bind values with SQL placeholders. Reopen a file-backed database to verify persistence and explain when changes are committed.

[Official reference](https://docs.python.org/3/library/sqlite3.html) · [Record progress](../PROGRESS.md)
