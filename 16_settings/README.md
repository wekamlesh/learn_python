# 16. Service configuration

**Environment variables, validation and secrets**

Is the text false a false value in Python?

## Lesson

Run from the repository root. Predict the value and type before running the example.

Activate the [course environment](../README.md#setup) first.

```sh
python3 16_settings/example.py
```

The expected output is `True`.

### Trace the lab

```console
$ python3 16_settings/lab.py false
truthiness True
enabled False
```

Environment variables arrive as strings. Validate configuration once during startup. Pass a mapping to your parser for testing. Keep credentials out of examples, exception messages and configuration dumps.

### Change one input

Run `python3 16_settings/lab.py true` and compare the result.

```text
truthiness True
enabled True
```

## Project

Edit [work.py](work.py) and keep this interface.

```python
def settings(env: dict[str, str]) -> tuple[int, bool]: ...
```

Return port and debug flag. Default PORT to 8000 and DEBUG to false. Accept ports 1 to 65535 and case-insensitive true or false. Reject other values with ValueError. Ignore unrelated keys.

1. Try a missing flag and then a flag containing the word false.
2. Read [the checks](check.py) and implement the smallest passing case.

## Test

Run the first case, then the full suite. The starter is unfinished. Look for `OK` after both runs.

```sh
python3 16_settings/check.py -v Challenge.test_example
python3 16_settings/check.py -v
```

Explain the first failing input before fixing it.

<details>
<summary>Debugging hint</summary>

Check membership in the accepted flag values before converting. Do not return the whole environment.

</details>

### Production review

How would you detect a bad configuration before accepting traffic while keeping credentials private?

[Walkthrough](../docs/settings.rst) · [Reference](https://docs.python.org/3/library/os.html#os.environ) · [Record progress](../PROGRESS.md)
