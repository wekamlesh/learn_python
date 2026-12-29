5. Data dashboard
=================

Turn expense records into a terminal bar chart with pandas.

Lesson
------

From the repository root with the :doc:`environment activated <index>`, predict
the value and type before running this file.

.. literalinclude:: ../05_dashboard/example.py
   :language: python
   :caption: 05_dashboard/example.py

.. code-block:: console

   $ python3 05_dashboard/example.py
   7

Compare counts with sums
^^^^^^^^^^^^^^^^^^^^^^^^

Each row represents a purchase. Counting rows measures frequency, while summing amounts measures spending. Grouping lets you answer both questions using the same labels.

.. doctest::

   >>> import pandas as pd
   >>> purchases = pd.DataFrame({"category": ["bus", "food", "bus"], "amount": [2, 3, 2]})
   >>> purchases.groupby("category").size().to_dict()
   {'bus': 2, 'food': 1}
   >>> print("#" * 4)
   ####

The bus has two purchases but needs four marks. Select the numeric column before aggregating. Build complete lines, then join them to avoid a trailing newline.

Measure frequency and spending
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

**Predict** — If two fares add up to four units, how wide should the bus bar be?

.. code-block:: console

   $ python3 05_dashboard/lab.py 2 2
   bus: 2 rows, 4 units
   tea: 1 rows, 3 units

The lab adds a fixed tea purchase so you can compare a changing group with a constant one. A group size counts rows, even if an amount is zero. Its sum measures the value that should determine the bar width.

.. literalinclude:: ../05_dashboard/lab.py
   :language: python
   :caption: 05_dashboard/lab.py
   :linenos:

Change one input
^^^^^^^^^^^^^^^^

.. code-block:: shell

   python3 05_dashboard/lab.py 0 4 0

The bus group has three rows and still costs four units. The tea group stays at three units.

`Read the supporting reference <https://pandas.pydata.org/docs/reference/api/pandas.core.groupby.SeriesGroupBy.agg.html>`_

Project
-------

Edit ``05_dashboard/work.py``. Group by ``category``, sum nonnegative integer ``amount`` values and sort categories alphabetically. Return one line per category with a space and one # per unit. Omit the final newline.

.. code-block:: python

   def chart(data: pd.DataFrame) -> str: ...

1. Inspect the two columns in the fixture. Group the numeric values by their category labels.
2. Produce one line per category in alphabetical order. Check the number of marks before combining the lines.
3. Check the empty frame and compare the final character with the expected output.

Test
----

Run the first case, then the full suite. The starter is unfinished. Look for ``OK`` after both runs.

.. code-block:: shell

   python3 05_dashboard/check.py -v Challenge.test_example
   python3 05_dashboard/check.py -v

For this data the first line should be ``bus ####`` and the second ``food ###``. With no purchases the chart should be an empty string.

.. hint::

   Iterating a DataFrame yields column labels. Try ``.items()`` on the grouped totals Series.

Debug a failing check
^^^^^^^^^^^^^^^^^^^^^

Use repr on the returned string to expose extra spaces and newlines. A printed chart can look right while returning None.

**Explain before moving on** — How could you keep exact totals visible when a large purchase makes the chart too wide?

Try one more change
^^^^^^^^^^^^^^^^^^^

Load a CSV of your own expenses, scale the bars to fit 40 columns and display exact totals alongside them. Explain how you handle a zero maximum.

`Official reference <https://pandas.pydata.org/docs/user_guide/groupby.html>`_
