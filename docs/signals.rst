22. Operational telemetry
=========================

**Logging, metrics and redaction**

What fields should be useful after a request fails?

Lesson
------

Predict the value and type before running the example from the repository root.

.. literalinclude:: ../22_signals/example.py
   :language: python

.. code-block:: console

   $ python3 22_signals/example.py
   WARNING

Trace the lab
^^^^^^^^^^^^^

.. code-block:: console

   $ python3 22_signals/lab.py 503
   ERROR {"status": 503}

Keep structured fields stable so operators can group events. Request IDs help trace a single failure. Use bounded status classes for metric labels. Raw URLs, access tokens and customer text can leak private information or produce unbounded label counts.

.. literalinclude:: ../22_signals/lab.py
   :language: python
   :linenos:

Change one input
^^^^^^^^^^^^^^^^

Predict what changes before running this command.

.. code-block:: console

   $ python3 22_signals/lab.py 200
   INFO {"status": 200}

Inspect the behavior
^^^^^^^^^^^^^^^^^^^^

A metric label can group many individual responses.

.. doctest::

   >>> [code // 100 for code in (200, 201, 408, 503)]
   [2, 2, 4, 5]

Project
-------

Edit ``22_signals/work.py``. Return only the request_id, status and a level of ERROR for status 500 or higher, INFO otherwise. Require both fields and raise KeyError if missing. Leave the input unchanged.

.. code-block:: python

   def event(request: dict) -> dict: ...

Include a token in the input and inspect the returned keys.
Read the checks in ``22_signals/check.py`` and implement the smallest passing case.

Test
----

Run the first case, then the full suite. The starter is unfinished. Look for ``OK`` after both runs.

.. code-block:: shell

   python3 22_signals/check.py -v Challenge.test_example
   python3 22_signals/check.py -v

.. hint::

   Construct a fresh record from allowed fields. Removing a few known secrets leaves unexpected fields behind.

Production review
^^^^^^^^^^^^^^^^^

Measure failures divided by all requests over five minutes. How would you distinguish no traffic from zero failures?

`Official reference <https://docs.python.org/3/library/logging.html>`_
