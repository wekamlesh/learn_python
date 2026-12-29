# 24. Release gate

**CI, versioned builds and rollback**

Should a failing smoke check block a release?

## Lesson

Run from the repository root. Predict the value and type before running the example.

Activate the [course environment](../README.md#setup) first.

```sh
python3 24_release/example.py
```

The expected output is `False`.

### Trace the lab

```console
$ python3 24_release/lab.py pass,pass,fail
1 pass
2 pass
3 fail
stop
```

The else suite on a for loop runs only when no break occurred. A delivery pipeline needs explicit required checks. Missing evidence should block promotion. Keep an earlier known-good build available and practice switching back.

### Change one input

Run `python3 24_release/lab.py pass,pass,pass` and compare the result.

```text
1 pass
2 pass
3 pass
ready
```

## Project

Edit [work.py](work.py) and keep this interface.

```python
def promote(checks: dict[str, bool]) -> bool: ...
```

Require all three keys build, tests and smoke to be exactly True. Ignore unrelated keys. Empty or incomplete reports must return False.

1. Remove one required result from an otherwise passing report.
2. Read [the checks](check.py) and implement the smallest passing case.

## Test

Run the first case, then the full suite. The starter is unfinished. Look for `OK` after both runs.

```sh
python3 24_release/check.py -v Challenge.test_example
python3 24_release/check.py -v
```

Explain the first failing input before fixing it.

<details>
<summary>Debugging hint</summary>

An empty collection passes all(). Iterate over the required names instead of only the results you received.

</details>

### Production review

Review the CI workflow. Rehearse a failing smoke check. What would prevent a rollback after a destructive schema change?

Run `python3 scripts/verify.py` to investigate further.

[Walkthrough](../docs/release.rst) · [Reference](https://docs.github.com/en/actions/automating-builds-and-tests/building-and-testing-python) · [Record progress](../PROGRESS.md)
