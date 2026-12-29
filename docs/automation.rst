7. Automation tool
==================

Run independent jobs concurrently and collect their reports.

Lesson
------

From the repository root with the :doc:`environment activated <index>`, predict
the value and type before running this file.

.. literalinclude:: ../07_automation/example.py
   :language: python
   :caption: 07_automation/example.py

.. code-block:: console

   $ python3 07_automation/example.py
   BACKUP

Schedule work on an event loop
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Calling an async function produces a coroutine. Awaiting it lets Python run it. When a coroutine reaches a suspension point, the event loop can give another ready job a turn.

.. doctest::

   >>> import asyncio
   >>> async def label(name):
   ...     await asyncio.sleep(0)
   ...     return name.upper()
   >>> asyncio.run(label("sync"))
   'SYNC'

The exercise supplies the worker. Calling it once per input creates the jobs. Consider how unpacking a list with ``*`` passes each item as a separate argument to ``asyncio.gather``.

Watch a coroutine yield control
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

**Predict** — Which message appears between waiting and running?

.. code-block:: console

   $ python3 07_automation/lab.py backup
   backup: waiting
   Controller: ready
   backup: running
   Result: BACKUP

create_task schedules a worker. The controller yields once so the worker can reach the event. Setting the event lets the worker resume. Awaiting the task collects its result. An event coordinates the two coroutines without guessing how many milliseconds a job takes.

.. literalinclude:: ../07_automation/lab.py
   :language: python
   :caption: 07_automation/lab.py
   :linenos:

Change one input
^^^^^^^^^^^^^^^^

.. code-block:: shell

   python3 07_automation/lab.py sync

The order is unchanged. The final result is SYNC.

`Read the supporting reference <https://docs.python.org/3/library/asyncio-sync.html#asyncio.Event>`_

Project
-------

Edit ``07_automation/work.py``. Await the supplied async worker once per name concurrently. Return results in input order, including duplicates. An empty batch returns an empty list.

.. code-block:: python

   async def run_jobs(names, worker) -> list[str]: ...

1. Run an empty batch. Decide what shape the result must have even when there is no work.
2. Prepare one worker call for each name, including duplicates. Start the jobs together before collecting the results.
3. Compare input order with completion order. Use the supplied check to catch accidentally serial execution.

Test
----

Run the first case, then the full suite. The starter is unfinished. Look for ``OK`` after both runs.

.. code-block:: shell

   python3 07_automation/check.py -v Challenge.test_example
   python3 07_automation/check.py -v

Run two jobs named sync and one named save. Keep both sync results. Explain why awaiting each worker inside a loop can give correct output but fail the concurrency check.

.. hint::

   Awaiting each job inside a loop serializes the work. Explore ``asyncio.gather`` with unpacking.

Debug a failing check
^^^^^^^^^^^^^^^^^^^^^

If the outputs look right but the concurrency assertion fails, find the first await inside your loop. Did the second job get a chance to start?

**Explain before moving on** — If the second job finishes first, why might the caller still want the first result at index zero?

Try one more change
^^^^^^^^^^^^^^^^^^^

Add logging for job failures. Package a CLI with a ``pyproject.toml`` console script and test it in a virtual environment. Explain how to handle a failed job without losing the other results. See packaging guidance at https://packaging.python.org/en/latest/guides/writing-pyproject-toml/.

`Official reference <https://docs.python.org/3/library/asyncio-task.html>`_
