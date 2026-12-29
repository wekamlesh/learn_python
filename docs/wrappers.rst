13. Call instrumentation
========================

**Functions, closures, decorators and metadata**

What should a decorated function return?

Lesson
------

Predict the value and type before running the example from the repository root.

.. literalinclude:: ../13_wrappers/example.py
   :language: python

.. code-block:: console

   $ python3 13_wrappers/example.py
   12

Trace the lab
^^^^^^^^^^^^^

.. code-block:: console

   $ python3 13_wrappers/lab.py hello
   calling normalize
   HELLO

A decorator replaces a callable when the module loads. The inner function remembers the original callable through its closure. Forward both positional and keyword arguments and preserve metadata for diagnostics.

.. literalinclude:: ../13_wrappers/lab.py
   :language: python
   :linenos:

Change one input
^^^^^^^^^^^^^^^^

Predict what changes before running this command.

.. code-block:: console

   $ python3 13_wrappers/lab.py python
   calling normalize
   PYTHON

Inspect the behavior
^^^^^^^^^^^^^^^^^^^^

A default mutable argument survives across calls. Prefer a fresh local container when requests must be isolated.

.. doctest::

   >>> def remember(item, history=[]):
   ...     history.append(item)
   ...     return len(history)
   >>> remember("a"), remember("b")
   (1, 2)

Project
-------

Edit ``13_wrappers/work.py``. Return a wrapper with a calls attribute starting at zero. Count every attempt, including failures. Preserve the name, arguments, return value and exceptions.

.. code-block:: python

   def count_calls(fn): ...

Decorate two functions and force one to raise.
Read the checks in ``13_wrappers/check.py`` and implement the smallest passing case.

Test
----

Run the first case, then the full suite. The starter is unfinished. Look for ``OK`` after both runs.

.. code-block:: shell

   python3 13_wrappers/check.py -v Challenge.test_example
   python3 13_wrappers/check.py -v

.. hint::

   Update the counter before invoking the original. Each decorated function needs its own state.

Production review
^^^^^^^^^^^^^^^^^

Why would separate worker processes report different totals? Design a metric that can be aggregated.

`Official reference <https://docs.python.org/3/library/functools.html#functools.wraps>`_
