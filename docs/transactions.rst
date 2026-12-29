19. Atomic transfers
====================

**Transactions, constraints and rollback**

Will a failed second insert leave the first row behind?

Run the example
---------------

.. literalinclude:: ../19_transactions/example.py
   :language: python

.. code-block:: console

   $ python3 19_transactions/example.py
   False

Trace the lab
-------------

.. code-block:: console

   $ python3 19_transactions/lab.py 1
   rolled back
   0

The connection context commits on normal exit and rolls back if an exception escapes. It does not close the connection. An integrity constraint prevents two jobs with the same ID.

.. literalinclude:: ../19_transactions/lab.py
   :language: python
   :linenos:

Change one input
^^^^^^^^^^^^^^^^

Predict what changes before running this command.

.. code-block:: console

   $ python3 19_transactions/lab.py 2
   2

Inspect the behavior
--------------------

The connection context finishes a transaction while leaving the connection usable.

.. doctest::

   >>> import sqlite3
   >>> db = sqlite3.connect(":memory:")
   >>> with db:
   ...     _ = db.execute("CREATE TABLE demo (id INTEGER)")
   >>> db.execute("SELECT count(*) FROM demo").fetchone()
   (0,)
   >>> db.close()

Build and check
---------------

Edit ``19_transactions/work.py``. Use a clean SQLite connection with accounts(id INTEGER PRIMARY KEY, balance INTEGER). Move a positive integer from ID 1 to ID 2 in one transaction. Raise ValueError for insufficient funds, missing accounts or invalid amount. Leave balances unchanged on any error.

.. code-block:: python

   def transfer(db, amount: int) -> None: ...

Remove the receiving account and compare balances before and after. Work through the example first and then repeat with the full test file.
The untouched starter raises NotImplementedError.

.. code-block:: shell

   python3 19_transactions/check.py -v Challenge.test_example
   python3 19_transactions/check.py -v

.. hint::

   Use a guarded debit and check the affected row count. Let failures escape the transaction block.

Production review
-----------------

How would you prevent two clients from applying the same transfer after a timeout? Add a unique request ID in the same transaction.

`Official reference <https://docs.python.org/3/library/sqlite3.html#how-to-use-the-connection-context-manager>`_
