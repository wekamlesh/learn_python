15. CSV ingestion
=================

**Context managers, file I/O and exception handling**

How many fields does a quoted comma create?

Lesson
------

Predict the value and type before running the example from the repository root.

.. literalinclude:: ../15_imports/example.py
   :language: python

.. code-block:: console

   $ python3 15_imports/example.py
   ['red,blue', '2']

Trace the lab
^^^^^^^^^^^^^

.. code-block:: console

   $ python3 15_imports/lab.py '"red,blue",2'
   ['red,blue', '2']
   removed True

The outer context owns a temporary folder. The inner one closes a file on success or error. The CSV parser handles quoted fields, while the application validates their meaning.

.. literalinclude:: ../15_imports/lab.py
   :language: python
   :linenos:

Change one input
^^^^^^^^^^^^^^^^

Predict what changes before running this command.

.. code-block:: console

   $ python3 15_imports/lab.py 'plain,5'
   ['plain', '5']
   removed True

Inspect the behavior
^^^^^^^^^^^^^^^^^^^^

A text buffer lets you practice resource cleanup without disk access.

.. doctest::

   >>> from io import StringIO
   >>> with StringIO("ok") as stream:
   ...     print(stream.read())
   ok
   >>> stream.closed
   True

Project
-------

Edit ``15_imports/work.py``. Read CSV text with a header containing qty. Sum nonnegative integer quantities. Raise ValueError for a missing column, blank quantity or negative amount. A header alone totals zero.

.. code-block:: python

   def quantity(text: str) -> int: ...

Read a header with no rows before adding a quoted comma.
Read the checks in ``15_imports/check.py`` and implement the smallest passing case.

Test
----

Run the first case, then the full suite. The starter is unfinished. Look for ``OK`` after both runs.

.. code-block:: shell

   python3 15_imports/check.py -v Challenge.test_example
   python3 15_imports/check.py -v

.. hint::

   Use DictReader over a text stream. Validate the header separately because there may be no data rows.

Production review
^^^^^^^^^^^^^^^^^

If row 80 fails, should the first 79 updates remain visible? Write down an all-or-nothing import policy.

`Official reference <https://docs.python.org/3/library/csv.html#csv.DictReader>`_
