# 9. Event deduplication

**Sets, comprehensions and algorithm complexity**

Which customer appears more than once?

## Lesson

Run from the repository root. Predict the value and type before running the example.

Activate the [course environment](../README.md#setup) first.

```sh
python3 09_dedupe/example.py
```

The expected output is `2`.

### Trace the lab

```console
$ python3 09_dedupe/lab.py b,a,b,c
received=4 unique=3
```

A set answers membership queries without a linear scan in the usual case. A separate list can preserve arrival order. Keeping all seen IDs consumes memory proportional to the number of unique IDs.

### Change one input

Run `python3 09_dedupe/lab.py a,a,a` and compare the result.

```text
received=3 unique=1
```

## Project

Edit [work.py](work.py) and keep this interface.

```python
def unique(ids: list[str]) -> list[str]: ...
```

Return distinct IDs in first-seen order, case sensitive. Leave the original list untouched.

1. Compare two identical IDs with differently cased IDs.
2. Read [the checks](check.py) and implement the smallest passing case.

## Test

Run the first case, then the full suite. The starter is unfinished. Look for `OK` after both runs.

```sh
python3 09_dedupe/check.py -v Challenge.test_example
python3 09_dedupe/check.py -v
```

Explain the first failing input before fixing it.

<details>
<summary>Debugging hint</summary>

Sorting changes arrival order. Compare your output with the first occurrence of each ID.

</details>

### Production review

What happens to memory if the stream never ends? Design a deduplication window and explain when a replay becomes possible.

[Walkthrough](../docs/dedupe.rst) · [Reference](https://docs.python.org/3/library/stdtypes.html#set-types-set-frozenset) · [Record progress](../PROGRESS.md)
