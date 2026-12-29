# 18. Bounded retries

**Timeouts, backoff and fault handling**

What is the total delay before attempt four?

## Lesson

Run from the repository root. Predict the value and type before running the example.

Activate the [course environment](../README.md#setup) first.

```sh
python3 18_retries/example.py
```

The expected output is `[1, 2, 4]`.

### Trace the lab

```console
$ python3 18_retries/lab.py 4
delays [1, 2, 4]
total 7
```

A retry budget includes the first attempt. Wait only between attempts. A timeout can happen after the remote system completed a write. Retrying such writes requires a stable request ID or another way to detect duplicates.

### Change one input

Run `python3 18_retries/lab.py 1` and compare the result.

```text
delays []
total 0
```

## Project

Edit [work.py](work.py) and keep this interface.

```python
def retry(fetch, sleep, attempts: int): ...
```

Call fetch up to attempts times. Retry only TimeoutError. Call sleep with delays 1, 2, 4 and then at most 8 seconds. Return the first success or re-raise the final error. Reject attempts below one.

1. Script two timeouts followed by success using a mock.
2. Read [the checks](check.py) and implement the smallest passing case.

## Test

Run the first case, then the full suite. The starter is unfinished. Look for `OK` after both runs.

```sh
python3 18_retries/check.py -v Challenge.test_example
python3 18_retries/check.py -v
```

Explain the first failing input before fixing it.

<details>
<summary>Debugging hint</summary>

Inject sleep so tests can inspect delays without waiting. Never delay after the final failure.

</details>

### Production review

Add a total deadline and jitter for many clients. Which failures need immediate attention instead of a retry?

[Walkthrough](../docs/retries.rst) · [Reference](https://docs.python.org/3/library/exceptions.html#TimeoutError) · [Record progress](../PROGRESS.md)
