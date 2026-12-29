20. Parallel workers
====================

**Threads, multiprocessing and bounded concurrency**

Does output order depend on which worker finishes first?

Lesson
------

Predict the value and type before running the example from the repository root.

.. literalinclude:: ../20_workers/example.py
   :language: python

.. code-block:: console

   $ python3 20_workers/example.py
   [2, 1]

Trace the lab
^^^^^^^^^^^^^

.. code-block:: console

   $ python3 20_workers/lab.py threads
   [3, 1, 2]

Threads share memory and can overlap blocking I/O. Separate processes can parallelize Python computation but pay startup and serialization costs. The main guard keeps child imports from launching more workers. Executor.map yields input order.

.. literalinclude:: ../20_workers/lab.py
   :language: python
   :linenos:

Change one input
^^^^^^^^^^^^^^^^

Predict what changes before running this command.

.. code-block:: console

   $ python3 20_workers/lab.py processes
   [3, 1, 2]

Inspect the behavior
^^^^^^^^^^^^^^^^^^^^

A future carries exceptions back to the calling thread.

.. doctest::

   >>> from concurrent.futures import Future
   >>> job = Future()
   >>> job.set_exception(ValueError("bad input"))
   >>> str(job.exception())
   'bad input'

Project
-------

Edit ``20_workers/work.py``. Use a ThreadPoolExecutor with at most limit workers. Apply worker once per item. Return results in input order, propagate errors and reject nonpositive limits.

.. code-block:: python

   def process(items, worker, limit: int) -> list: ...

Run two workers with a barrier so serial execution cannot pass.
Read the checks in ``20_workers/check.py`` and implement the smallest passing case.

Test
----

Run the first case, then the full suite. The starter is unfinished. Look for ``OK`` after both runs.

.. code-block:: shell

   python3 20_workers/check.py -v Challenge.test_example
   python3 20_workers/check.py -v

.. hint::

   Use a context manager for shutdown. Consume the result iterator so worker exceptions surface.

Production review
^^^^^^^^^^^^^^^^^

Compare the two modes on tiny jobs. When would the process startup cost dominate the work?

`Official reference <https://docs.python.org/3/library/concurrent.futures.html>`_
