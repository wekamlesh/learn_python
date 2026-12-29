# 21. Performance investigation

**Profiling, memory and heaps**

Which values survive a top-three query?

## Run from the repository root

Activate the [course environment](../README.md#setup) first. Run `python3 21_profiling/example.py`. The expected output is `[7, 3]`.

```console
$ python3 21_profiling/lab.py 10
[9, 8, 7]
allocations observed True
```

Keeping a small heap can avoid sorting an entire stream. For fixed k the heap stores at most k candidates. Peak tracked Python allocations differ from total process memory. Measure with the same input before changing an algorithm.

Change the input with `python3 21_profiling/lab.py 100000` and compare the result.

```text
[99999, 99998, 99997]
allocations observed True
```

## Build

Edit [work.py](work.py) and keep this interface.

```python
def slowest(values, k: int) -> list: ...
```

Return the k largest latencies in descending order including duplicates. Accept one-pass inputs. Return an empty list for zero and reject negative k with ValueError. Avoid materializing the input.

1. Feed a generator with repeated high values.
2. Read [the checks](check.py) and implement the smallest passing case.
3. Run both commands below. Explain the first failing input before fixing it.

```sh
python3 21_profiling/check.py -v Challenge.test_example
python3 21_profiling/check.py -v
```

<details>
<summary>Debugging hint</summary>

Look at heapq.nlargest and pass the iterator directly. Sorting every value can hide a memory problem on small fixtures.

</details>

## Production review

Run python3 -m cProfile -s cumulative 21_profiling/lab.py 100000. Which calls take the most time, and how would you isolate tracing overhead?

Run `python3 -m cProfile -s cumulative 21_profiling/lab.py 100000` to investigate further.

[Walkthrough](../docs/profiling.rst) · [Reference](https://docs.python.org/3/library/profile.html) · [Record progress](../PROGRESS.md)
