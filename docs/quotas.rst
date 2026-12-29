8. Quota calculator
===================

**Types, comparisons and control flow**

How many full pages fit into 23 records?

Run the example
---------------

.. literalinclude:: ../08_quotas/example.py
   :language: python

.. code-block:: console

   $ python3 08_quotas/example.py
   (2, 3)

Trace the lab
-------------

.. code-block:: console

   $ python3 08_quotas/lab.py 23
   full=2 remainder=3

Zero records need no pages. A partially filled page costs one more request. Integer division keeps large counts exact.

.. literalinclude:: ../08_quotas/lab.py
   :language: python
   :linenos:

Change one input
^^^^^^^^^^^^^^^^

Predict what changes before running this command.

.. code-block:: console

   $ python3 08_quotas/lab.py 0
   full=0 remainder=0

Inspect the behavior
--------------------

Exact division avoids one wasted page.

.. doctest::

   >>> 30 // 10, 30 % 10
   (3, 0)

Build and check
---------------

Edit ``08_quotas/work.py``. Return the number of pages required. Reject negative counts or nonpositive sizes with ValueError.

.. code-block:: python

   def page_count(count: int, size: int = 10) -> int: ...

Trace a count of 21 with a size of 10. Work through the example first and then repeat with the full test file.
The untouched starter raises NotImplementedError.

.. code-block:: shell

   python3 08_quotas/check.py -v Challenge.test_example
   python3 08_quotas/check.py -v

.. hint::

   A remainder is an integer. Test whether it is nonzero before adding another page.

Production review
-----------------

A client pays per request. How would you keep one extra request from running on exact multiples?

`Official reference <https://docs.python.org/3/library/functions.html#divmod>`_
