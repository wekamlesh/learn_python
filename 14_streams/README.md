# 14. Streaming batches

**Iterators, generators and lazy evaluation**

How many items are consumed by the first slice?

## Lesson

Run from the repository root. Predict the value and type before running the example.

Activate the [course environment](../README.md#setup) first.

```sh
python3 14_streams/example.py
```

The expected output is `[0, 1, 2]`.

### Trace the lab

```console
$ python3 14_streams/lab.py 5
[0, 1]
2
```

Iterators remember their position. Reading a slice advances the same source. A generator suspends at yield and resumes on demand, so a consumer can stop without loading the remaining rows.

### Change one input

Run `python3 14_streams/lab.py 1` and compare the result.

```text
[0]
empty
```

## Project

Edit [work.py](work.py) and keep this interface.

```python
def batches(rows, size: int): ...
```

Yield lists of at most size items from a single-pass iterator. Keep the final partial batch. Raise ValueError for nonpositive sizes. Never consume beyond the requested batch.

1. Ask for just one batch, then inspect the source iterator.
2. Read [the checks](check.py) and implement the smallest passing case.

## Test

Run the first case, then the full suite. The starter is unfinished. Look for `OK` after both runs.

```sh
python3 14_streams/check.py -v Challenge.test_example
python3 14_streams/check.py -v
```

Explain the first failing input before fixing it.

<details>
<summary>Debugging hint</summary>

Repeatedly take a bounded slice. Check for an empty slice before yielding.

</details>

### Production review

How does doubling the batch size change peak memory and the amount of work repeated after a failure?

[Walkthrough](../docs/streams.rst) · [Reference](https://docs.python.org/3/library/itertools.html#itertools.islice) · [Record progress](../PROGRESS.md)
