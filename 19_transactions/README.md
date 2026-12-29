# 19. Atomic transfers

**Transactions, constraints and rollback**

Will a failed second insert leave the first row behind?

## Lesson

Run from the repository root. Predict the value and type before running the example.

Activate the [course environment](../README.md#setup) first.

```sh
python3 19_transactions/example.py
```

The expected output is `False`.

### Trace the lab

```console
$ python3 19_transactions/lab.py 1
rolled back
0
```

The connection context commits on normal exit and rolls back if an exception escapes. It does not close the connection. An integrity constraint prevents two jobs with the same ID.

### Change one input

Run `python3 19_transactions/lab.py 2` and compare the result.

```text
2
```

## Project

Edit [work.py](work.py) and keep this interface.

```python
def transfer(db, amount: int) -> None: ...
```

Use a clean SQLite connection with accounts(id INTEGER PRIMARY KEY, balance INTEGER). Move a positive integer from ID 1 to ID 2 in one transaction. Raise ValueError for insufficient funds, missing accounts or invalid amount. Leave balances unchanged on any error.

1. Remove the receiving account and compare balances before and after.
2. Read [the checks](check.py) and implement the smallest passing case.

## Test

Run the first case, then the full suite. The starter is unfinished. Look for `OK` after both runs.

```sh
python3 19_transactions/check.py -v Challenge.test_example
python3 19_transactions/check.py -v
```

Explain the first failing input before fixing it.

<details>
<summary>Debugging hint</summary>

Use a guarded debit and check the affected row count. Let failures escape the transaction block.

</details>

### Production review

How would you prevent two clients from applying the same transfer after a timeout? Add a unique request ID in the same transaction.

[Walkthrough](../docs/transactions.rst) · [Reference](https://docs.python.org/3/library/sqlite3.html#how-to-use-the-connection-context-manager) · [Record progress](../PROGRESS.md)
