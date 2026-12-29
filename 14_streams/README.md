# 14. Streaming batches

**Iterators, generators and lazy evaluation**

How many items are consumed by the first slice?

## Run from the repository root

Activate the [course environment](../README.md#setup) first. Run `python3 14_streams/example.py`. The expected output is `[0, 1, 2]`.

```console
$ python3 14_streams/lab.py 5
[0, 1]
2
```

Iterators remember their position. Reading a slice advances the same source. A generator suspends at yield and resumes on demand, so a consumer can stop without loading the remaining rows.

Change the input with `python3 14_streams/lab.py 1` and compare the result.

```text
[0]
empty
```

## Build

Edit [work.py](work.py) and keep this interface.

```python
def batches(rows, size: int): ...
```

Yield lists of at most size items from a single-pass iterator. Keep the final partial batch. Raise ValueError for nonpositive sizes. Never consume beyond the requested batch.

1. Ask for just one batch, then inspect the source iterator.
2. Read [the checks](check.py) and implement the smallest passing case.
3. Run both commands below. Explain the first failing input before fixing it.

```sh
python3 14_streams/check.py -v Challenge.test_example
python3 14_streams/check.py -v
```

<details>
<summary>Debugging hint</summary>

Repeatedly take a bounded slice. Check for an empty slice before yielding.

</details>

## Production review

How does doubling the batch size change peak memory and the amount of work repeated after a failure?

[Walkthrough](../docs/streams.rst) · [Reference](https://docs.python.org/3/library/itertools.html#itertools.islice) · [Record progress](../PROGRESS.md)
