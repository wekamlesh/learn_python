18. Bounded retries
===================

**Timeouts, backoff and fault handling**

What is the total delay before attempt four?

Lesson
------

Predict the value and type before running the example from the repository root.

.. literalinclude:: ../18_retries/example.py
   :language: python

.. code-block:: console

   $ python3 18_retries/example.py
   [1, 2, 4]

Trace the lab
^^^^^^^^^^^^^

.. code-block:: console

   $ python3 18_retries/lab.py 4
   delays [1, 2, 4]
   total 7

A retry budget includes the first attempt. Wait only between attempts. A timeout can happen after the remote system completed a write. Retrying such writes requires a stable request ID or another way to detect duplicates.

.. literalinclude:: ../18_retries/lab.py
   :language: python
   :linenos:

Change one input
^^^^^^^^^^^^^^^^

Predict what changes before running this command.

.. code-block:: console

   $ python3 18_retries/lab.py 1
   delays []
   total 0

Inspect the behavior
^^^^^^^^^^^^^^^^^^^^

Simulate a timeout followed by a successful read without sleeping.

.. doctest::

   >>> from unittest.mock import Mock
   >>> fetch = Mock(side_effect=[TimeoutError, "ok"])
   >>> try:
   ...     fetch()
   ... except TimeoutError:
   ...     print(fetch())
   ok

Project
-------

Edit ``18_retries/work.py``. Call fetch up to attempts times. Retry only TimeoutError. Call sleep with delays 1, 2, 4 and then at most 8 seconds. Return the first success or re-raise the final error. Reject attempts below one.

.. code-block:: python

   def retry(fetch, sleep, attempts: int): ...

Script two timeouts followed by success using a mock.
Read the checks in ``18_retries/check.py`` and implement the smallest passing case.

Test
----

Run the first case, then the full suite. The starter is unfinished. Look for ``OK`` after both runs.

.. code-block:: shell

   python3 18_retries/check.py -v Challenge.test_example
   python3 18_retries/check.py -v

.. hint::

   Inject sleep so tests can inspect delays without waiting. Never delay after the final failure.

Production review
^^^^^^^^^^^^^^^^^

Add a total deadline and jitter for many clients. Which failures need immediate attention instead of a retry?

`Official reference <https://docs.python.org/3/library/exceptions.html#TimeoutError>`_
