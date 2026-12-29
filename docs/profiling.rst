21. Performance investigation
=============================

**Profiling, memory and heaps**

Which values survive a top-three query?

Run the example
---------------

.. literalinclude:: ../21_profiling/example.py
   :language: python

.. code-block:: console

   $ python3 21_profiling/example.py
   [7, 3]

Trace the lab
-------------

.. code-block:: console

   $ python3 21_profiling/lab.py 10
   [9, 8, 7]
   allocations observed True

Keeping a small heap can avoid sorting an entire stream. For fixed k the heap stores at most k candidates. Peak tracked Python allocations differ from total process memory. Measure with the same input before changing an algorithm.

.. literalinclude:: ../21_profiling/lab.py
   :language: python
   :linenos:

Change one input
^^^^^^^^^^^^^^^^

Predict what changes before running this command.

.. code-block:: console

   $ python3 21_profiling/lab.py 100000
   [99999, 99998, 99997]
   allocations observed True

Inspect the behavior
--------------------

For a streaming minimum, avoid storing a sorted copy.

.. doctest::

   >>> min(i * i for i in range(3, 50))
   9

Build and check
---------------

Edit ``21_profiling/work.py``. Return the k largest latencies in descending order including duplicates. Accept one-pass inputs. Return an empty list for zero and reject negative k with ValueError. Avoid materializing the input.

.. code-block:: python

   def slowest(values, k: int) -> list: ...

Feed a generator with repeated high values. Work through the example first and then repeat with the full test file.
The untouched starter raises NotImplementedError.

.. code-block:: shell

   python3 21_profiling/check.py -v Challenge.test_example
   python3 21_profiling/check.py -v

.. hint::

   Look at heapq.nlargest and pass the iterator directly. Sorting every value can hide a memory problem on small fixtures.

Production review
-----------------

Run python3 -m cProfile -s cumulative 21_profiling/lab.py 100000. Which calls take the most time, and how would you isolate tracing overhead?

.. code-block:: shell

   python3 -m cProfile -s cumulative 21_profiling/lab.py 100000

`Official reference <https://docs.python.org/3/library/profile.html>`_
