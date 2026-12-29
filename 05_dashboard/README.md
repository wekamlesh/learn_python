# 5. Data dashboard

Turn expense records into a terminal bar chart with pandas.

## Lesson

Predict the value and type before running the example.

A DataFrame gives names to columns. Group rows by category before computing a sum for each bar.

Run from the repository root. Activate the [virtual environment](../README.md#setup) first.

```sh
python3 05_dashboard/example.py
```

Expected output from [example.py](example.py) is `7`.

### Lab · Measure frequency and spending

**Predict** — If two fares add up to four units, how wide should the bus bar be?

```console
$ python3 05_dashboard/lab.py 2 2
bus: 2 rows, 4 units
tea: 1 rows, 3 units
```

[Inspect lab.py](lab.py) · [Open the local walkthrough](http://127.0.0.1:8080/dashboard.html)

The lab adds a fixed tea purchase so you can compare a changing group with a constant one. A group size counts rows, even if an amount is zero. Its sum measures the value that should determine the bar width.

### Change one input

```sh
python3 05_dashboard/lab.py 0 4 0
```

The bus group has three rows and still costs four units. The tea group stays at three units.

[Supporting reference](https://pandas.pydata.org/docs/reference/api/pandas.core.groupby.SeriesGroupBy.agg.html)

## Project

Edit [work.py](work.py). Group by `category`, sum nonnegative integer `amount` values and sort categories alphabetically. Return one line per category with a space and one # per unit. Omit the final newline.

1. Inspect the two columns in the fixture. Group the numeric values by their category labels.
2. Produce one line per category in alphabetical order. Check the number of marks before combining the lines.
3. Check the empty frame and compare the final character with the expected output.

## Test

The first [test](check.py) expects the following result using the setup in check.py.

```python
>>> chart(frame(["food", "bus", "bus"], [3, 2, 2]))
"bus ####\nfood ###"
```

Run the first case, then the full suite. The starter is unfinished. Look for `OK` after both runs.

```sh
python3 05_dashboard/check.py -v Challenge.test_example
python3 05_dashboard/check.py -v
```

<details>
<summary>Hint if you get stuck</summary>

Iterating a DataFrame yields column labels. Try `.items()` on the grouped totals Series.

</details>

### Debug a failure

Use repr on the returned string to expose extra spaces and newlines. A printed chart can look right while returning None.

**Explain** — How could you keep exact totals visible when a large purchase makes the chart too wide?

### Improve and explain

Load a CSV of your own expenses, scale the bars to fit 40 columns and display exact totals alongside them. Explain how you handle a zero maximum.

[Official reference](https://pandas.pydata.org/docs/user_guide/groupby.html) · [Record progress](../PROGRESS.md)
