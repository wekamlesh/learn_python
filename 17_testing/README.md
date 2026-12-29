# 17. Notification tests

**pytest fixtures, mocking and dependency injection**

How can you verify delivery without sending a message?

## Lesson

Run from the repository root. Predict the value and type before running the example.

Activate the [course environment](../README.md#setup) first.

```sh
python3 17_testing/example.py
```

The expected output is `False`.

### Trace the lab

```console
$ python3 17_testing/lab.py ticket-42
queued
1
```

An injected callable keeps the test offline. A mock records interactions and can simulate a failure. A pytest fixture creates fresh state per test so order does not matter.

### Change one input

Run `python3 17_testing/lab.py ticket-7` and compare the result.

```text
queued
1
```

## Project

Edit [work.py](work.py) and keep this interface.

```python
def notify(send, text: str) -> bool: ...
```

Strip surrounding whitespace. Skip blank messages and return False. Otherwise send the trimmed text once and return True. Propagate delivery exceptions.

1. Observe mock calls for a blank message and a trimmed message.
2. Read [the checks](check.py) and implement the smallest passing case.

## Test

Run the first case, then the full suite. The starter is unfinished. Look for `OK` after both runs.

```sh
python3 17_testing/check.py -v Challenge.test_example
python3 17_testing/check.py -v
```

Explain the first failing input before fixing it.

<details>
<summary>Debugging hint</summary>

Check both the result and the mock call count. An assertion on the result alone misses duplicate sends.

</details>

### Production review

Write a parametrized pytest case for whitespace. What requires an integration test with a real transport?

Run `python3 -m pytest -q 17_testing` to investigate further.

[Walkthrough](../docs/testing.rst) · [Reference](https://docs.pytest.org/en/stable/how-to/fixtures.html) · [Record progress](../PROGRESS.md)
