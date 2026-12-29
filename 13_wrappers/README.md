# 13. Call instrumentation

**Functions, closures, decorators and metadata**

What should a decorated function return?

## Lesson

Run from the repository root. Predict the value and type before running the example.

Activate the [course environment](../README.md#setup) first.

```sh
python3 13_wrappers/example.py
```

The expected output is `12`.

### Trace the lab

```console
$ python3 13_wrappers/lab.py hello
calling normalize
HELLO
```

A decorator replaces a callable when the module loads. The inner function remembers the original callable through its closure. Forward both positional and keyword arguments and preserve metadata for diagnostics.

### Change one input

Run `python3 13_wrappers/lab.py python` and compare the result.

```text
calling normalize
PYTHON
```

## Project

Edit [work.py](work.py) and keep this interface.

```python
def count_calls(fn): ...
```

Return a wrapper with a calls attribute starting at zero. Count every attempt, including failures. Preserve the name, arguments, return value and exceptions.

1. Decorate two functions and force one to raise.
2. Read [the checks](check.py) and implement the smallest passing case.

## Test

Run the first case, then the full suite. The starter is unfinished. Look for `OK` after both runs.

```sh
python3 13_wrappers/check.py -v Challenge.test_example
python3 13_wrappers/check.py -v
```

Explain the first failing input before fixing it.

<details>
<summary>Debugging hint</summary>

Update the counter before invoking the original. Each decorated function needs its own state.

</details>

### Production review

Why would separate worker processes report different totals? Design a metric that can be aggregated.

[Walkthrough](../docs/wrappers.rst) · [Reference](https://docs.python.org/3/library/functools.html#functools.wraps) · [Record progress](../PROGRESS.md)
