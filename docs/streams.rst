14. Streaming batches
=====================

**Iterators, generators and lazy evaluation**

How many items are consumed by the first slice?

Lesson
------

Predict the value and type before running the example from the repository root.

.. literalinclude:: ../14_streams/example.py
   :language: python

.. code-block:: console

   $ python3 14_streams/example.py
   [0, 1, 2]

Trace the lab
^^^^^^^^^^^^^

.. code-block:: console

   $ python3 14_streams/lab.py 5
   [0, 1]
   2

Iterators remember their position. Reading a slice advances the same source. A generator suspends at yield and resumes on demand, so a consumer can stop without loading the remaining rows.

.. literalinclude:: ../14_streams/lab.py
   :language: python
   :linenos:

Change one input
^^^^^^^^^^^^^^^^

Predict what changes before running this command.

.. code-block:: console

   $ python3 14_streams/lab.py 1
   [0]
   empty

Inspect the behavior
^^^^^^^^^^^^^^^^^^^^

A second pass over the same iterator starts at its current position.

.. doctest::

   >>> events = iter([7, 8])
   >>> list(events), list(events)
   ([7, 8], [])

Project
-------

Edit ``14_streams/work.py``. Yield lists of at most size items from a single-pass iterator. Keep the final partial batch. Raise ValueError for nonpositive sizes. Never consume beyond the requested batch.

.. code-block:: python

   def batches(rows, size: int): ...

Ask for just one batch, then inspect the source iterator.
Read the checks in ``14_streams/check.py`` and implement the smallest passing case.

Test
----

Run the first case, then the full suite. The starter is unfinished. Look for ``OK`` after both runs.

.. code-block:: shell

   python3 14_streams/check.py -v Challenge.test_example
   python3 14_streams/check.py -v

.. hint::

   Repeatedly take a bounded slice. Check for an empty slice before yielding.

Production review
^^^^^^^^^^^^^^^^^

How does doubling the batch size change peak memory and the amount of work repeated after a failure?

`Official reference <https://docs.python.org/3/library/itertools.html#itertools.islice>`_
