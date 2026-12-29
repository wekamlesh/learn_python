8. Quota calculator
===================

**Types, comparisons and control flow**

How many full pages fit into 23 records?

Lesson
------

Predict the value and type before running the example from the repository root.

.. literalinclude:: ../08_quotas/example.py
   :language: python

.. code-block:: console

   $ python3 08_quotas/example.py
   (2, 3)

Trace the lab
^^^^^^^^^^^^^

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
^^^^^^^^^^^^^^^^^^^^

Exact division avoids one wasted page.

.. doctest::

   >>> 30 // 10, 30 % 10
   (3, 0)

Project
-------

Edit ``08_quotas/work.py``. Return the number of pages required. Reject negative counts or nonpositive sizes with ValueError.

.. code-block:: python

   def page_count(count: int, size: int = 10) -> int: ...

Trace a count of 21 with a size of 10.
Read the checks in ``08_quotas/check.py`` and implement the smallest passing case.

Test
----

Run the first case, then the full suite. The starter is unfinished. Look for ``OK`` after both runs.

.. code-block:: shell

   python3 08_quotas/check.py -v Challenge.test_example
   python3 08_quotas/check.py -v

.. hint::

   A remainder is an integer. Test whether it is nonzero before adding another page.

Production review
^^^^^^^^^^^^^^^^^

A client pays per request. How would you keep one extra request from running on exact multiples?

`Official reference <https://docs.python.org/3/library/functions.html#divmod>`_
