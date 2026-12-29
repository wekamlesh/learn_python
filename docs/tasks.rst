4. Task manager
===============

Track unfinished work in a small SQLite database.

Run the example
---------------

From the repository root with the :doc:`environment activated <index>`, predict
the output before running this file.

.. literalinclude:: ../04_tasks/example.py
   :language: python
   :caption: 04_tasks/example.py

.. code-block:: console

   $ python3 04_tasks/example.py
   False

Read a row from SQLite
----------------------

The dataclass gives each task named fields and a default completion state. The database stores the same state as 0 or 1. Inspect the shape of a query result before mapping it to your return type.

.. doctest::

   >>> import sqlite3
   >>> db = sqlite3.connect(":memory:")
   >>> row = db.execute("SELECT ? AS title", ("Read",)).fetchone()
   >>> row
   ('Read',)
   >>> title, = row
   >>> title
   'Read'
   >>> db.close()

The comma makes a one-element tuple. Here you opened the connection yourself. In the exercise, the caller owns the connection and needs to reuse it.

Change one record at a time
---------------------------

**Predict** — After finishing task 1, how many records remain in the table?

.. code-block:: console

   $ python3 04_tasks/lab.py 1
   Updated: 1
   1 Read done
   2 Build pending

The UPDATE changes a flag and leaves both titles intact. The question mark binds the supplied ID as data. A one-item tuple needs its trailing comma. Each process owns a fresh in-memory database, so rerunning this lab starts over.

.. literalinclude:: ../04_tasks/lab.py
   :language: python
   :caption: 04_tasks/lab.py
   :linenos:

Change one input
^^^^^^^^^^^^^^^^

.. code-block:: shell

   python3 04_tasks/lab.py 99

No ID matches. Updated is zero and both tasks remain pending.

`Read the supporting reference <https://docs.python.org/3/library/sqlite3.html#how-to-use-placeholders-to-bind-values-in-sql-queries>`_

Build and check
---------------

1. Read the fixture in check.py. Identify the column that records completion and the one that determines order.
2. Request only the columns needed to produce a list of titles. Inspect one returned row before converting it.
3. Check the result after finishing the first task. Keep the supplied connection usable by its caller.

.. code-block:: python

   def pending(db: sqlite3.Connection) -> list[str]: ...

Edit ``04_tasks/work.py``. Query the provided ``tasks(id INTEGER PRIMARY KEY, title TEXT, done INTEGER)`` table. Return titles with ``done = 0`` ordered by ascending ID. Leave the connection open.

.. code-block:: shell

   python3 04_tasks/check.py

Try IDs 3, 2 and 1 in that insertion order with only ID 2 complete. The returned titles should correspond to IDs 1 and 3, in that order.

.. hint::

   A one-column row is still a tuple. Inspect the first row before returning the list.

Debug a failing check
^^^^^^^^^^^^^^^^^^^^^

If the result looks like a list of one-item tuples, inspect row[0]. If the order changes between datasets, check your SQL ordering.

Run a single test while iterating, then run the full file again.

.. code-block:: shell

   python3 04_tasks/check.py -v Challenge.test_example

**Explain before moving on** — Which function should close a database connection supplied by another caller?

Try one more change
-------------------

Build a ``TaskStore`` class with typed add and finish methods. Bind values with SQL placeholders. Reopen a file-backed database to verify persistence and explain when changes are committed.

`Official reference <https://docs.python.org/3/library/sqlite3.html>`_
