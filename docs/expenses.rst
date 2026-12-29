1. Expense tracker
==================

Find out where your money went. Each tuple holds a category and an amount in whole rupees.

Lesson
------

From the repository root with the :doc:`environment activated <index>`, predict
the value and type before running this file.

.. literalinclude:: ../01_expenses/example.py
   :language: python
   :caption: 01_expenses/example.py

.. code-block:: console

   $ python3 01_expenses/example.py
   240

Unpack a receipt
^^^^^^^^^^^^^^^^

The loop assigns each pair to two names. The generator inside ``sum`` yields only amounts, so the total loses the category information. For your summary, keep both fields available as you process each row.

.. doctest::

   >>> category, amount = ("food", 120)
   >>> spent = {"bus": 40}
   >>> spent.get(category, 0)
   0
   >>> spent
   {'bus': 40}

A missing key can have a default value without changing the dictionary. Trace the food balance after each receipt. It should go from 120 to 120 to 200.

Balance vs. category totals
^^^^^^^^^^^^^^^^^^^^^^^^^^^

**Predict** — Which receipt first brings spending above 200?

.. code-block:: console

   $ python3 01_expenses/lab.py 120 40 80 -10
   Receipt 1: +120 | spent 120
   Receipt 2: +40 | spent 160
   Receipt 3: +80 | spent 240
   Receipt 4: -10 | spent 230

The sign in the format specifier +d makes a refund visible. enumerate starts at one for human-readable receipts. The running balance remembers one number. Your exercise needs a separate balance for each category.

.. literalinclude:: ../01_expenses/lab.py
   :language: python
   :caption: 01_expenses/lab.py
   :linenos:

Change one input
^^^^^^^^^^^^^^^^

.. code-block:: shell

   python3 01_expenses/lab.py 40 -40 15

The second receipt resets spending to zero. The final balance is 15.

`Read the supporting reference <https://docs.python.org/3/library/functions.html#enumerate>`_

Project
-------

Edit ``01_expenses/work.py``. Return one total per category. Include refunds as negative amounts. Empty input gives an empty dictionary.

.. code-block:: python

   def totals(rows: list[tuple[str, int]]) -> dict[str, int]: ...

1. Start with no rows and decide which empty container to return.
2. Trace food 120, bus 40, food 80 on paper. After each row, write down only the key that changed.
3. Apply a refund to one category and confirm that the other balance stays unchanged.

Test
----

Run the first case, then the full suite. The starter is unfinished. Look for ``OK`` after both runs.

.. code-block:: shell

   python3 01_expenses/check.py -v Challenge.test_example
   python3 01_expenses/check.py -v

A refund of 10 after a bus fare of 40 should leave 30. What should you return for no receipts?

.. hint::

   Assigning a new value for every row loses earlier purchases. How could ``dict.get`` help on the first visit?

Debug a failing check
^^^^^^^^^^^^^^^^^^^^^

If food ends at 80, the last receipt replaced the first. Inspect the balance just before storing the second food amount.

**Explain before moving on** — Why does adding the values in your result reproduce the overall balance?

Try one more change
^^^^^^^^^^^^^^^^^^^

Print a summary sorted by highest spend. Explain why the three rows produce just two keys.

`Official reference <https://docs.python.org/3/tutorial/datastructures.html#dictionaries>`_
