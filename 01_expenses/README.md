# 1. Expense tracker

Find out where your money went. Each tuple holds a category and an amount in whole rupees.

## Lesson

Predict the value and type before running the example.

Tuple unpacking names each field. The generator feeds amounts to `sum` one at a time. Predict what happens if you add another food purchase.

Run from the repository root.

```sh
python3 01_expenses/example.py
```

Expected output from [example.py](example.py) is `240`.

### Lab · Balance vs. category totals

**Predict** — Which receipt first brings spending above 200?

```console
$ python3 01_expenses/lab.py 120 40 80 -10
Receipt 1: +120 | spent 120
Receipt 2: +40 | spent 160
Receipt 3: +80 | spent 240
Receipt 4: -10 | spent 230
```

[Inspect lab.py](lab.py) · [Open the local walkthrough](http://127.0.0.1:8080/expenses.html)

The sign in the format specifier +d makes a refund visible. enumerate starts at one for human-readable receipts. The running balance remembers one number. Your exercise needs a separate balance for each category.

### Change one input

```sh
python3 01_expenses/lab.py 40 -40 15
```

The second receipt resets spending to zero. The final balance is 15.

[Supporting reference](https://docs.python.org/3/library/functions.html#enumerate)

## Project

Edit [work.py](work.py). Return one total per category. Include refunds as negative amounts. Empty input gives an empty dictionary.

1. Start with no rows and decide which empty container to return.
2. Trace food 120, bus 40, food 80 on paper. After each row, write down only the key that changed.
3. Apply a refund to one category and confirm that the other balance stays unchanged.

## Test

The first [test](check.py) expects the following result.

```python
>>> totals([("food", 120), ("bus", 40), ("food", 80)])
{"food": 200, "bus": 40}
```

Run the first case, then the full suite. The starter is unfinished. Look for `OK` after both runs.

```sh
python3 01_expenses/check.py -v Challenge.test_example
python3 01_expenses/check.py -v
```

<details>
<summary>Hint if you get stuck</summary>

Assigning a new value for every row loses earlier purchases. How could `dict.get` help on the first visit?

</details>

### Debug a failure

If food ends at 80, the last receipt replaced the first. Inspect the balance just before storing the second food amount.

**Explain** — Why does adding the values in your result reproduce the overall balance?

### Improve and explain

Print a summary sorted by highest spend. Explain why the three rows produce just two keys.

[Official reference](https://docs.python.org/3/tutorial/datastructures.html#dictionaries) · [Record progress](../PROGRESS.md)
