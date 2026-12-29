24. Release gate
================

**CI, versioned builds and rollback**

Should a failing smoke check block a release?

Lesson
------

Predict the value and type before running the example from the repository root.

.. literalinclude:: ../24_release/example.py
   :language: python

.. code-block:: console

   $ python3 24_release/example.py
   False

Trace the lab
^^^^^^^^^^^^^

.. code-block:: console

   $ python3 24_release/lab.py pass,pass,fail
   1 pass
   2 pass
   3 fail
   stop

The else suite on a for loop runs only when no break occurred. A delivery pipeline needs explicit required checks. Missing evidence should block promotion. Keep an earlier known-good build available and practice switching back.

.. literalinclude:: ../24_release/lab.py
   :language: python
   :linenos:

Change one input
^^^^^^^^^^^^^^^^

Predict what changes before running this command.

.. code-block:: console

   $ python3 24_release/lab.py pass,pass,pass
   1 pass
   2 pass
   3 pass
   ready

Inspect the behavior
^^^^^^^^^^^^^^^^^^^^

An empty set of results cannot establish readiness.

.. doctest::

   >>> all([]), any([])
   (True, False)

Project
-------

Edit ``24_release/work.py``. Require all three keys build, tests and smoke to be exactly True. Ignore unrelated keys. Empty or incomplete reports must return False.

.. code-block:: python

   def promote(checks: dict[str, bool]) -> bool: ...

Remove one required result from an otherwise passing report.
Read the checks in ``24_release/check.py`` and implement the smallest passing case.

Test
----

Run the first case, then the full suite. The starter is unfinished. Look for ``OK`` after both runs.

.. code-block:: shell

   python3 24_release/check.py -v Challenge.test_example
   python3 24_release/check.py -v

.. hint::

   An empty collection passes all(). Iterate over the required names instead of only the results you received.

Production review
^^^^^^^^^^^^^^^^^

Review the CI workflow. Rehearse a failing smoke check. What would prevent a rollback after a destructive schema change?

.. code-block:: shell

   python3 scripts/verify.py

`Official reference <https://docs.github.com/en/actions/automating-builds-and-tests/building-and-testing-python>`_
