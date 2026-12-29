# 11. Invoice ledger

**Decimal arithmetic, dates and time zones**

Will binary floating point preserve tenths exactly?

## Lesson

Run from the repository root. Predict the value and type before running the example.

Activate the [course environment](../README.md#setup) first.

```sh
python3 11_ledger/example.py
```

The expected output is `0.30`.

### Trace the lab

```console
$ python3 11_ledger/lab.py 2.345
2.34
```

The tie goes to the nearest even final digit. Parse decimal strings directly. Starting from a float can introduce an approximation before rounding. Document where rounding happens in a payment pipeline.

### Change one input

Run `python3 11_ledger/lab.py 2.355` and compare the result.

```text
2.36
```

## Project

Edit [work.py](work.py) and keep this interface.

```python
def invoice(amounts: list[str]) -> str: ...
```

Sum finite decimal strings, then round once to cents using ROUND_HALF_EVEN. Return a string with two decimal places. Empty input returns 0.00.

1. Try two amounts of 0.005 before testing refunds.
2. Read [the checks](check.py) and implement the smallest passing case.

## Test

Run the first case, then the full suite. The starter is unfinished. Look for `OK` after both runs.

```sh
python3 11_ledger/check.py -v Challenge.test_example
python3 11_ledger/check.py -v
```

Explain the first failing input before fixing it.

<details>
<summary>Debugging hint</summary>

Two half cents add to a full cent. Compare rounding each line with rounding the total.

</details>

### Production review

Attach a timezone-aware UTC issue time to an invoice. What local date would a customer in another time zone see near midnight?

[Walkthrough](../docs/ledger.rst) · [Reference](https://docs.python.org/3/library/decimal.html) · [Record progress](../PROGRESS.md)
