# 20. Parallel workers

**Threads, multiprocessing and bounded concurrency**

Does output order depend on which worker finishes first?

## Run from the repository root

Activate the [course environment](../README.md#setup) first. Run `python3 20_workers/example.py`. The expected output is `[2, 1]`.

```console
$ python3 20_workers/lab.py threads
[3, 1, 2]
```

Threads share memory and can overlap blocking I/O. Separate processes can parallelize Python computation but pay startup and serialization costs. The main guard keeps child imports from launching more workers. Executor.map yields input order.

Change the input with `python3 20_workers/lab.py processes` and compare the result.

```text
[3, 1, 2]
```

## Build

Edit [work.py](work.py) and keep this interface.

```python
def process(items, worker, limit: int) -> list: ...
```

Use a ThreadPoolExecutor with at most limit workers. Apply worker once per item. Return results in input order, propagate errors and reject nonpositive limits.

1. Run two workers with a barrier so serial execution cannot pass.
2. Read [the checks](check.py) and implement the smallest passing case.
3. Run both commands below. Explain the first failing input before fixing it.

```sh
python3 20_workers/check.py -v Challenge.test_example
python3 20_workers/check.py -v
```

<details>
<summary>Debugging hint</summary>

Use a context manager for shutdown. Consume the result iterator so worker exceptions surface.

</details>

## Production review

Compare the two modes on tiny jobs. When would the process startup cost dominate the work?

[Walkthrough](../docs/workers.rst) · [Reference](https://docs.python.org/3/library/concurrent.futures.html) · [Record progress](../PROGRESS.md)
