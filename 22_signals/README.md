# 22. Operational telemetry

**Logging, metrics and redaction**

What fields should be useful after a request fails?

## Lesson

Run from the repository root. Predict the value and type before running the example.

Activate the [course environment](../README.md#setup) first.

```sh
python3 22_signals/example.py
```

The expected output is `WARNING`.

### Trace the lab

```console
$ python3 22_signals/lab.py 503
ERROR {"status": 503}
```

Keep structured fields stable so operators can group events. Request IDs help trace a single failure. Use bounded status classes for metric labels. Raw URLs, access tokens and customer text can leak private information or produce unbounded label counts.

### Change one input

Run `python3 22_signals/lab.py 200` and compare the result.

```text
INFO {"status": 200}
```

## Project

Edit [work.py](work.py) and keep this interface.

```python
def event(request: dict) -> dict: ...
```

Return only the request_id, status and a level of ERROR for status 500 or higher, INFO otherwise. Require both fields and raise KeyError if missing. Leave the input unchanged.

1. Include a token in the input and inspect the returned keys.
2. Read [the checks](check.py) and implement the smallest passing case.

## Test

Run the first case, then the full suite. The starter is unfinished. Look for `OK` after both runs.

```sh
python3 22_signals/check.py -v Challenge.test_example
python3 22_signals/check.py -v
```

Explain the first failing input before fixing it.

<details>
<summary>Debugging hint</summary>

Construct a fresh record from allowed fields. Removing a few known secrets leaves unexpected fields behind.

</details>

### Production review

Measure failures divided by all requests over five minutes. How would you distinguish no traffic from zero failures?

[Walkthrough](../docs/signals.rst) · [Reference](https://docs.python.org/3/library/logging.html) · [Record progress](../PROGRESS.md)
