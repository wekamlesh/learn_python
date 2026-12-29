# 15. CSV ingestion

**Context managers, file I/O and exception handling**

How many fields does a quoted comma create?

## Run from the repository root

Activate the [course environment](../README.md#setup) first. Run `python3 15_imports/example.py`. The expected output is `['red,blue', '2']`.

```console
$ python3 15_imports/lab.py '"red,blue",2'
['red,blue', '2']
removed True
```

The outer context owns a temporary folder. The inner one closes a file on success or error. The CSV parser handles quoted fields, while the application validates their meaning.

Change the input with `python3 15_imports/lab.py 'plain,5'` and compare the result.

```text
['plain', '5']
removed True
```

## Build

Edit [work.py](work.py) and keep this interface.

```python
def quantity(text: str) -> int: ...
```

Read CSV text with a header containing qty. Sum nonnegative integer quantities. Raise ValueError for a missing column, blank quantity or negative amount. A header alone totals zero.

1. Read a header with no rows before adding a quoted comma.
2. Read [the checks](check.py) and implement the smallest passing case.
3. Run both commands below. Explain the first failing input before fixing it.

```sh
python3 15_imports/check.py -v Challenge.test_example
python3 15_imports/check.py -v
```

<details>
<summary>Debugging hint</summary>

Use DictReader over a text stream. Validate the header separately because there may be no data rows.

</details>

## Production review

If row 80 fails, should the first 79 updates remain visible? Write down an all-or-nothing import policy.

[Walkthrough](../docs/imports.rst) · [Reference](https://docs.python.org/3/library/csv.html#csv.DictReader) · [Record progress](../PROGRESS.md)
