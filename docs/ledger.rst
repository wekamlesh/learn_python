11. Invoice ledger
==================

**Decimal arithmetic, dates and time zones**

Will binary floating point preserve tenths exactly?

Lesson
------

Predict the value and type before running the example from the repository root.

.. literalinclude:: ../11_ledger/example.py
   :language: python

.. code-block:: console

   $ python3 11_ledger/example.py
   0.30

Trace the lab
^^^^^^^^^^^^^

.. code-block:: console

   $ python3 11_ledger/lab.py 2.345
   2.34

The tie goes to the nearest even final digit. Parse decimal strings directly. Starting from a float can introduce an approximation before rounding. Document where rounding happens in a payment pipeline.

.. literalinclude:: ../11_ledger/lab.py
   :language: python
   :linenos:

Change one input
^^^^^^^^^^^^^^^^

Predict what changes before running this command.

.. code-block:: console

   $ python3 11_ledger/lab.py 2.355
   2.36

Inspect the behavior
^^^^^^^^^^^^^^^^^^^^

Keep an aware timestamp and convert at the reporting boundary. A single instant can fall on two calendar dates.

.. doctest::

   >>> from datetime import datetime, timezone, timedelta
   >>> issued = datetime(2026, 1, 1, 20, tzinfo=timezone.utc)
   >>> issued.astimezone(timezone(timedelta(hours=5, minutes=30))).isoformat()
   '2026-01-02T01:30:00+05:30'

Project
-------

Edit ``11_ledger/work.py``. Sum finite decimal strings, then round once to cents using ROUND_HALF_EVEN. Return a string with two decimal places. Empty input returns 0.00.

.. code-block:: python

   def invoice(amounts: list[str]) -> str: ...

Try two amounts of 0.005 before testing refunds.
Read the checks in ``11_ledger/check.py`` and implement the smallest passing case.

Test
----

Run the first case, then the full suite. The starter is unfinished. Look for ``OK`` after both runs.

.. code-block:: shell

   python3 11_ledger/check.py -v Challenge.test_example
   python3 11_ledger/check.py -v

.. hint::

   Two half cents add to a full cent. Compare rounding each line with rounding the total.

Production review
^^^^^^^^^^^^^^^^^

Attach a timezone-aware UTC issue time to an invoice. What local date would a customer in another time zone see near midnight?

`Official reference <https://docs.python.org/3/library/decimal.html>`_
