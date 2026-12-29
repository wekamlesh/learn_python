16. Service configuration
=========================

**Environment variables, validation and secrets**

Is the text false a false value in Python?

Lesson
------

Predict the value and type before running the example from the repository root.

.. literalinclude:: ../16_settings/example.py
   :language: python

.. code-block:: console

   $ python3 16_settings/example.py
   True

Trace the lab
^^^^^^^^^^^^^

.. code-block:: console

   $ python3 16_settings/lab.py false
   truthiness True
   enabled False

Environment variables arrive as strings. Validate configuration once during startup. Pass a mapping to your parser for testing. Keep credentials out of examples, exception messages and configuration dumps.

.. literalinclude:: ../16_settings/lab.py
   :language: python
   :linenos:

Change one input
^^^^^^^^^^^^^^^^

Predict what changes before running this command.

.. code-block:: console

   $ python3 16_settings/lab.py true
   truthiness True
   enabled True

Inspect the behavior
^^^^^^^^^^^^^^^^^^^^

Configuration defaults apply to absent keys. Empty values need their own policy.

.. doctest::

   >>> {"PORT": ""}.get("PORT", "8000")
   ''

Project
-------

Edit ``16_settings/work.py``. Return port and debug flag. Default PORT to 8000 and DEBUG to false. Accept ports 1 to 65535 and case-insensitive true or false. Reject other values with ValueError. Ignore unrelated keys.

.. code-block:: python

   def settings(env: dict[str, str]) -> tuple[int, bool]: ...

Try a missing flag and then a flag containing the word false.
Read the checks in ``16_settings/check.py`` and implement the smallest passing case.

Test
----

Run the first case, then the full suite. The starter is unfinished. Look for ``OK`` after both runs.

.. code-block:: shell

   python3 16_settings/check.py -v Challenge.test_example
   python3 16_settings/check.py -v

.. hint::

   Check membership in the accepted flag values before converting. Do not return the whole environment.

Production review
^^^^^^^^^^^^^^^^^

How would you detect a bad configuration before accepting traffic while keeping credentials private?

`Official reference <https://docs.python.org/3/library/os.html#os.environ>`_
