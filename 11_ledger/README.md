# 11. Invoice ledger

**Decimal arithmetic, dates and time zones**

Will binary floating point preserve tenths exactly?

## Run from the repository root

Activate the [course environment](../README.md#setup) first. Run `python3 11_ledger/example.py`. The expected output is `0.30`.

```console
$ python3 11_ledger/lab.py 2.345
2.34
```

The tie goes to the nearest even final digit. Parse decimal strings directly. Starting from a float can introduce an approximation before rounding. Document where rounding happens in a payment pipeline.

Change the input with `python3 11_ledger/lab.py 2.355` and compare the result.

```text
2.36
```

## Build

Edit [work.py](work.py) and keep this interface.

```python
def invoice(amounts: list[str]) -> str: ...
```

Sum finite decimal strings, then round once to cents using ROUND_HALF_EVEN. Return a string with two decimal places. Empty input returns 0.00.

1. Try two amounts of 0.005 before testing refunds.
2. Read [the checks](check.py) and implement the smallest passing case.
3. Run both commands below. Explain the first failing input before fixing it.

```sh
python3 11_ledger/check.py -v Challenge.test_example
python3 11_ledger/check.py -v
```

<details>
<summary>Debugging hint</summary>

Two half cents add to a full cent. Compare rounding each line with rounding the total.

</details>

## Production review

Attach a timezone-aware UTC issue time to an invoice. What local date would a customer in another time zone see near midnight?

[Walkthrough](../docs/ledger.rst) · [Reference](https://docs.python.org/3/library/decimal.html) · [Record progress](../PROGRESS.md)
