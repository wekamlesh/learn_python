# 25. Task service capstone

**API validation, persistence and idempotency**

What should a client see after submitting the same request twice?

## Lesson

Run from the repository root. Predict the value and type before running the example.

Activate the [course environment](../README.md#setup) first.

```sh
python3 25_service/example.py
```

The expected output is `Task desk`.

### Trace the lab

```console
$ python3 25_service/lab.py Read
201 1
200 1
409 conflict
```

A unique database key prevents duplicates. A successful first write returns 201. An identical replay returns the original resource with 200. Reusing a key for another title returns 409. A retry must preserve both the key and the payload.

### Change one input

Run `python3 25_service/lab.py Build` and compare the result.

```text
201 1
200 1
409 conflict
```

## Project

Edit [work.py](work.py) and keep this interface.

```python
def classify(previous: str | None, incoming: str) -> int: ...
```

Implement the decision rule used by the service. None means no saved title. Return 201 for new, 200 for identical and 409 for conflicting titles. Compare exactly, including case.

1. Submit a new key, replay it, then change its payload.
2. Read [the checks](check.py) and implement the smallest passing case.

## Test

Run the first case, then the full suite. The starter is unfinished. Look for `OK` after both runs.

```sh
python3 25_service/check.py -v Challenge.test_example
python3 25_service/check.py -v
```

Explain the first failing input before fixing it.

<details>
<summary>Debugging hint</summary>

A missing record and an empty string are different states. Check for None explicitly.

</details>

### Production review

Use your classifier in a separate copy of the service. Repeat the contract tests and rehearse a restart with the same database. What changes when multiple replicas need shared state?

Run `python3 -m pytest -q 25_service` to investigate further.

[Walkthrough](../docs/service.rst) · [Reference](https://fastapi.tiangolo.com/tutorial/testing/) · [Record progress](../PROGRESS.md)
