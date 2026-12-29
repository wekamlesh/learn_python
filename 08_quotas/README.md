# 8. Quota calculator

**Types, comparisons and control flow**

How many full pages fit into 23 records?

## Run from the repository root

Activate the [course environment](../README.md#setup) first. Run `python3 08_quotas/example.py`. The expected output is `(2, 3)`.

```console
$ python3 08_quotas/lab.py 23
full=2 remainder=3
```

Zero records need no pages. A partially filled page costs one more request. Integer division keeps large counts exact.

Change the input with `python3 08_quotas/lab.py 0` and compare the result.

```text
full=0 remainder=0
```

## Build

Edit [work.py](work.py) and keep this interface.

```python
def page_count(count: int, size: int = 10) -> int: ...
```

Return the number of pages required. Reject negative counts or nonpositive sizes with ValueError.

1. Trace a count of 21 with a size of 10.
2. Read [the checks](check.py) and implement the smallest passing case.
3. Run both commands below. Explain the first failing input before fixing it.

```sh
python3 08_quotas/check.py -v Challenge.test_example
python3 08_quotas/check.py -v
```

<details>
<summary>Debugging hint</summary>

A remainder is an integer. Test whether it is nonzero before adding another page.

</details>

## Production review

A client pays per request. How would you keep one extra request from running on exact multiples?

[Walkthrough](../docs/quotas.rst) · [Reference](https://docs.python.org/3/library/functions.html#divmod) · [Record progress](../PROGRESS.md)
