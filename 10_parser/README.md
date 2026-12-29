# 10. Request log parser

**Strings, regular expressions and input validation**

Does a prefix match validate the whole record?

## Lesson

Run from the repository root. Predict the value and type before running the example.

Activate the [course environment](../README.md#setup) first.

```sh
python3 10_parser/example.py
```

The expected output is `True`.

### Trace the lab

```console
$ python3 10_parser/lab.py "GET 204"
('GET', '204')
```

A full match rejects unexpected trailing fields. Character classes define the accepted alphabet. Parsing the shape alone does not validate a numeric range.

### Change one input

Run `python3 10_parser/lab.py "GET 204 extra"` and compare the result.

```text
invalid
```

## Project

Edit [work.py](work.py) and keep this interface.

```python
def status(line: str) -> int: ...
```

Accept an uppercase ASCII method, one space and a three-digit ASCII status from 100 through 599. Raise ValueError otherwise.

1. Start with GET 200 and then add a trailing space.
2. Read [the checks](check.py) and implement the smallest passing case.

## Test

Run the first case, then the full suite. The starter is unfinished. Look for `OK` after both runs.

```sh
python3 10_parser/check.py -v Challenge.test_example
python3 10_parser/check.py -v
```

Explain the first failing input before fixing it.

<details>
<summary>Debugging hint</summary>

Check the shape before converting the status. A string with leading signs can still be accepted by int.

</details>

### Production review

How would you count bad records without logging raw lines containing personal data?

[Walkthrough](../docs/parser.rst) · [Reference](https://docs.python.org/3/library/re.html#re.fullmatch) · [Record progress](../PROGRESS.md)
