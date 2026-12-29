17. Notification tests
======================

**pytest fixtures, mocking and dependency injection**

How can you verify delivery without sending a message?

Lesson
------

Predict the value and type before running the example from the repository root.

.. literalinclude:: ../17_testing/example.py
   :language: python

.. code-block:: console

   $ python3 17_testing/example.py
   False

Trace the lab
^^^^^^^^^^^^^

.. code-block:: console

   $ python3 17_testing/lab.py ticket-42
   queued
   1

An injected callable keeps the test offline. A mock records interactions and can simulate a failure. A pytest fixture creates fresh state per test so order does not matter.

.. literalinclude:: ../17_testing/lab.py
   :language: python
   :linenos:

Change one input
^^^^^^^^^^^^^^^^

Predict what changes before running this command.

.. code-block:: console

   $ python3 17_testing/lab.py ticket-7
   queued
   1

Inspect the behavior
^^^^^^^^^^^^^^^^^^^^

A mock can enforce the call signature of a real dependency.

.. doctest::

   >>> from unittest.mock import create_autospec
   >>> send = create_autospec(lambda text: None)
   >>> _ = send("hi")
   >>> send.assert_called_once_with("hi")

Project
-------

Edit ``17_testing/work.py``. Strip surrounding whitespace. Skip blank messages and return False. Otherwise send the trimmed text once and return True. Propagate delivery exceptions.

.. code-block:: python

   def notify(send, text: str) -> bool: ...

Observe mock calls for a blank message and a trimmed message.
Read the checks in ``17_testing/check.py`` and implement the smallest passing case.

Test
----

Run the first case, then the full suite. The starter is unfinished. Look for ``OK`` after both runs.

.. code-block:: shell

   python3 17_testing/check.py -v Challenge.test_example
   python3 17_testing/check.py -v

.. hint::

   Check both the result and the mock call count. An assertion on the result alone misses duplicate sends.

Production review
^^^^^^^^^^^^^^^^^

Write a parametrized pytest case for whitespace. What requires an integration test with a real transport?

.. code-block:: shell

   python3 -m pytest -q 17_testing

`Official reference <https://docs.pytest.org/en/stable/how-to/fixtures.html>`_
